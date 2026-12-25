import sys,os,re;sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from migrate import *
add_tokens('Accordion',{'--accordion-gap':'var(--space-8)','--accordion-radius':'var(--radius-surface-sm)','--accordion-bg':'var(--color-surface-muted)',
 '--accordion-padding-x':'var(--space-18-24)','--accordion-padding-y':'var(--space-14-20)','--accordion-font-size':'var(--text-lead-size)'})
H=['index.html']
html_sub('<div class="qa toggle-host"><button type="button" aria-expanded="false">','<div class="accordion toggle-host"><button type="button" class="accordion-trigger" aria-expanded="false">',H,expect=8)
html_sub('<div class="pn">','<div class="accordion-panel">',H,expect=8)
html_sub('<div class="list">','<div class="list accordion-list">',H)
f='css/pages/home.css'
css_drop(f,'.qa','.qa:hover','.qa>button','.qa>button:focus-visible','.qa .pn','.qa.open .pn','.qa .pn>div','.qa .pn p')
css_strip(f,'.faq .list','display','flex-direction','gap')
j='js/pages/home.js';s=open(j).read()
s=s.replace("  document.querySelectorAll('.qa').forEach(q=>{const b=q.querySelector('button');b.addEventListener('click',()=>{const o=q.classList.toggle('open');b.setAttribute('aria-expanded',String(o))})});\n","")
s=s.replace(" *   faq      .qa accordion\n","")
open(j,'w').write(s)
j='js/site.js';s=open(j).read()
s=s.replace(" *   clocks"," *   accordion   .accordion items open and close from their .accordion-trigger\n *   clocks",1)
s=s.replace("  // location clocks","""  // accordion
  document.querySelectorAll('.accordion').forEach(item => {
    const b = item.querySelector('.accordion-trigger');
    if (!b) return;
    b.addEventListener('click', () => { const o = item.classList.toggle('open'); b.setAttribute('aria-expanded', String(o)); });
  });

  // location clocks""",1)
open(j,'w').write(s)
add_link('accordion',PAGES)
for t in ['tools/functional.py','tools/states.py']:
    s=open(t).read().replace("pg.click('.qa button >> nth=0')","pg.click(':is(.qa,.accordion)>button >> nth=0')").replace("document.querySelector('.qa')","document.querySelector('.qa,.accordion')").replace(".si,.qa,",".si,.qa,.accordion,")
    open(t,'w').write(s)
print('accordion done')
