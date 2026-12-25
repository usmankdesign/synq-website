"""Deterministic full-page screenshots for visual regression.
usage: python3 tools/snap.py <site_dir> <out_dir> [widths]"""
import sys,os
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright
site,out=sys.argv[1],sys.argv[2]
W=[int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '1440,1024,768,390,320').split(',')]
PAGES=['index','intro','contact','work','case-compound']
FREEZE="""
(()=>{const T=new Date('2026-12-24T15:00:00Z').getTime();const D=Date;class FD extends D{constructor(...a){super(...(a.length?a:[T]))}static now(){return T}};window.Date=FD;const R=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>R(()=>cb(1000));performance.now=()=>1000;window.setInterval=()=>0;})();
"""
CSS="*,*::before,*::after{animation-duration:0s!important;animation-delay:0s!important;animation-iteration-count:1!important;transition:none!important;caret-color:transparent!important;scroll-behavior:auto!important}"
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for pgname in PAGES:
        for w in W:
            ctx=b.new_context(viewport={'width':w,'height':900},timezone_id='Asia/Karachi')
            ctx.add_init_script(FREEZE)
            ctx.route('**/*',local_only)
            pg=ctx.new_page();errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto(url(site, f'{pgname}.html'));pg.wait_for_timeout(300)
            pg.add_style_tag(content=CSS)
            pg.evaluate("""()=>{document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'));document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'));document.querySelectorAll('img').forEach(i=>{i.loading='eager'});
              const h=document.getElementById('hdr');if(h){h.style.position='relative';h.classList.remove('hide','sc','is-hidden','is-scrolled')}
              document.querySelectorAll('[style*="transform"]').forEach(e=>{if(e.id==='covimg'||e.id==='ctaimg')e.style.transform='none'})}""")
            pg.evaluate("Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})))")
            pg.wait_for_timeout(250)
            pg.screenshot(path=f'{out}/{pgname}_{w}.png',full_page=True)
            if errs: print('ERR',pgname,w,errs[:2])
            ctx.close()
    b.close()
print('done',out)
