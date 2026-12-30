"""Hover and keyboard-focus state equivalence between two builds."""
import sys,os
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright
PROPS=['color','background-color','border-color','box-shadow','outline-style','outline-color','outline-offset','transform','opacity','text-decoration-line','background-size','width','filter']
SNAP="""(sel)=>{const out=[];const els=[...document.querySelectorAll(sel)].slice(0,40);return els.length}"""
def collect(site):
    res={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for name in ['index','intro','contact','work','case-compound']:
            c=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce');c.route('**/*',local_only)
            pg=c.new_page();pg.goto(url(site, f'{name}.html'));pg.wait_for_timeout(400)
            pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
            pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'));document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'));document.getElementById('hdr').style.position='relative'")
            n=pg.evaluate("document.querySelectorAll('a,button,.wc,.project-card,.si,.qa,.accordion,.chips label,.choice-group label,input,select,textarea').length")
            for i in range(min(n,140)):
                h=pg.evaluate("""([i,P])=>{const e=[...document.querySelectorAll('a,button,.wc,.project-card,.si,.qa,.accordion,.chips label,.choice-group label,input,select,textarea')][i];const r=e.getBoundingClientRect();if(r.width<2||r.height<2||getComputedStyle(e).visibility=='hidden')return null;e.scrollIntoView({block:'center'});const r2=e.getBoundingClientRect();return [r2.x+r2.width/2,r2.y+r2.height/2]}""",[i,PROPS])
                if not h: continue
                pg.mouse.move(h[0],h[1]);pg.wait_for_timeout(30)
                st=pg.evaluate("""([i,P])=>{const e=[...document.querySelectorAll('a,button,.wc,.project-card,.si,.qa,.accordion,.chips label,.choice-group label,input,select,textarea')][i];const g=x=>{const c=getComputedStyle(x);return P.map(p=>c.getPropertyValue(p)).join('|')};return [e.outerHTML.slice(0,60),[e,...[...e.querySelectorAll('*')].slice(0,6)].map(g).join(' ## ')]}""",[i,PROPS])
                res[f'{name}:hover:{i}']=st
            pg.mouse.move(1,1)
            for t in range(45):
                pg.keyboard.press('Tab')
                st=pg.evaluate("""(P)=>{const e=document.activeElement;if(!e||e===document.body)return null;const c=getComputedStyle(e);return [e.outerHTML.slice(0,60),P.map(p=>c.getPropertyValue(p)).join('|')]}""",PROPS)
                res[f'{name}:focus:{t}']=st
            c.close()
        b.close()
    return res
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor(2) as pool: A,B=pool.map(collect,[os.path.abspath(x) for x in sys.argv[1:3]])   # both sites at the same time
S=lambda v:v[1] if isinstance(v,list) else v
bad=[k for k in A if S(A[k])!=S(B.get(k))]
print('checked',len(A),'states; mismatches',len(bad))
for k in bad[:20]: print(k,'\n  A',A[k],'\n  B',B.get(k))
