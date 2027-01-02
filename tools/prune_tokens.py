"""Remove tokens that nothing references (repeats until stable). Keeps semantic,
component, font-family and layout tokens even when unused, as documented API."""
import re,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
KEEP=r'--(color-(gray|yellow|red|black|white)-a?\d+$|color-(peach|rose|lavender|sky|mint|deep|gold|flame)|color-(text|bg|surface|border|accent|focus|icon|ornament|mask)|effect-|measure-|grid-|container-|page-header|text-|space-(section|grid|eyebrow)|button|card|topbar|header|nav-|footer|hero|font-family|layout)'
def corpus(): return ''.join(open(f).read() for f in glob.glob('css/**/*.css',recursive=True)+glob.glob('src/**/*.ts',recursive=True)+glob.glob('src/**/*.astro',recursive=True)+glob.glob('*.html'))
# keep every semantic and component token: they are the documented API, used or not
_ft=open('tools/format_tokens.py').read()
_sem=re.search(r"SEM_RX = r'(.*)'",_ft).group(1)
_comps=re.findall(r"'([a-z-]+)'",re.search(r'COMPONENTS = \[(.*?)\]',_ft,re.S).group(1))
KEEP='(?:'+KEEP+')|(?:'+_sem+')|(?:--('+'|'.join(_comps)+')-)'
removed=[]
while True:
    c=corpus();t=open('css/tokens.css').read()
    dead=[n for n in re.findall(r'^\s*(--[a-z0-9-]+):',t,re.M) if not re.match(KEEP,n) and not re.search(r'var\('+re.escape(n)+r'[,)]',c)]
    if not dead: break
    for n in dead: t=re.sub(r'\n\s*'+re.escape(n)+r':[^;]*;','',t)
    open('css/tokens.css','w').write(t);removed+=dead
print('removed',len(removed),'unused tokens')
