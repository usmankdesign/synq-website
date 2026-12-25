import sys,os,re;sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from migrate import *
add_tokens('Section head',{'--section-head-gap':'var(--space-36-56)','--section-head-lede-width':'var(--size-380)'})
I=['index.html']
for hid,lay in [('wk-h','between'),('sv-h','split'),('fs-h','center'),('cm-h','center'),('hw-h','split')]:
    html_sub(f'<div class="hd rv"><h2 class="h2" id="{hid}">',f'<div class="hd section-head section-head--{lay} rv"><h2 class="h2" id="{hid}">',I,expect=1)
html_sub('<div class="hd"><h2 id="mw-h">','<div class="hd section-head section-head--between"><h2 id="mw-h">',['case-compound.html'],expect=1)
html_sub('<div class="hd"><p class="eb">Your intro call</p>','<div class="hd section-head section-head--center"><p class="eb">Your intro call</p>',['intro.html'],expect=1)
H='css/pages/home.css'
css_drop(H,'.how .hd','.how .hd .h2','.how .hd .h2 span','.how .hd p','.svc .hd','.svc .hd .h2','.svc .hd .h2 span','.svc .hd p','.svc .hd .h2,.svc .hd p',
 '.cmp .hd','.cmp .hd .h2','.cmp .hd .h2 span','.cmp .hd p','.fs .hd p','.fs .hd .h2','.work .hd p','.how .hd .h2,.how .hd p')
css_strip(H,'.work .hd','display','justify-content','align-items','gap','margin-bottom')
css_strip(H,'.fs .hd','display','flex-direction','align-items','text-align','gap','margin-bottom')
css_drop(H,'.work .hd,.more'); s=open(H).read()
open(H,'w').write(s)
css_strip('css/pages/case-study.css','.mw .hd','display','align-items','justify-content','gap','margin-bottom','flex-direction')
css_strip('css/pages/intro.css','.ex .hd','text-align','margin-bottom'); css_drop('css/pages/intro.css','.ex .eb')
add_link('section-head',PAGES)
print('section head done')
