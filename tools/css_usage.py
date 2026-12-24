"""Report CSS rules whose selectors match nothing on the pages that load them.
State selectors (hover, focus, JS-toggled classes) are normalised away first so
interactive rules are never reported. usage: python3 tools/css_usage.py [--json out]"""
import re,os,sys,json,glob
sys.path.insert(0,os.path.dirname(__file__));import cssmodel
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
PAGES=['index','intro','contact','work','case-compound']
STATE_CLASSES='in open on sc hide fail ready two done out has go drag intro bad sel av td y sm on k dk full ok'.split()
PSEUDO=r'::?(?:hover|focus-visible|focus-within|focus|active|checked|disabled|placeholder|before|after|marker|selection|-webkit-[a-z-]+|-moz-[a-z-]+|visited|target|first-letter|first-line)'
def static(sel):
    s=re.sub(PSEUDO+r'(?:\([^)]*\))?','',sel)
    s=re.sub(r':not\([^)]*\)','',s)
    s=re.sub(r'\[(?:hidden|aria-[a-z]+(?:="[^"]*")?|data-step="[^"]*"|open)\]','',s)
    for c in STATE_CLASSES: s=re.sub(r'\.'+c+r'(?![\w-])','',s)
    s=re.sub(r'(^|[\s>+~])(?=[\s>+~]|$)',r'\1*',s).strip()
    return s or '*'
def links(p):
    return re.findall(r'<link rel="stylesheet" href="([^"]+)">',open(p+'.html').read())
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for p in PAGES:
        ctx=b.new_context(viewport={'width':1440,'height':900});ctx.route('**/*',lambda r:r.abort() if not r.request.url.startswith('file:') else r.continue_())
        pg=ctx.new_page();pg.goto('file://'+os.path.abspath(p+'.html'));pg.wait_for_timeout(500)
        js=' '.join(re.findall(r'<script[^>]*>(.*?)</script>',open(p+'.html').read(),re.S))
        for f in links(p):
            for mq,sel,body in cssmodel.flat(cssmodel.parse(open(f).read())):
                if mq.startswith('@keyframes'): continue
                parts=[x.strip() for x in re.split(r',(?![^()]*\))',sel)]
                used=False
                for part in parts:
                    st=static(part)
                    try: n=pg.evaluate('s=>document.querySelectorAll(s).length',st)
                    except Exception: n=1
                    if n: used=True;break
                    cls=re.findall(r'\.([\w-]+)',part)
                    if any(re.search(r"['\"`. ]"+re.escape(c)+r"['\"`\s.]",js) for c in cls): used=True;break
                res.setdefault(f,{}).setdefault((mq,sel,body),[]).append(used)
        ctx.close()
    b.close()
dead={f:[k for k,v in d.items() if not any(v)] for f,d in res.items()}
for f,d in dead.items():
    if d: print(f,len(d),'unused of',len(res[f]))
if '--json' in sys.argv: json.dump({f:[list(k) for k in d] for f,d in dead.items()},open(sys.argv[sys.argv.index('--json')+1],'w'),indent=1)
