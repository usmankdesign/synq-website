import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from migrate import *
add_tokens('Toggle',{'--toggle-size':'var(--size-32)','--toggle-size-lg':'var(--size-44)','--toggle-radius':'var(--radius-chip)','--toggle-radius-lg':'var(--radius-control-sm)',
 '--toggle-icon':'var(--size-12)','--toggle-icon-lg':'var(--size-14)','--toggle-bar':'var(--size-2)'})
H=['index.html']
html_sub('<span class="tgl" aria-hidden="true"><i></i><i></i></span>','<span class="toggle toggle--lg" aria-hidden="true"><i></i><i></i></span>',H,expect=4)
html_sub('<li class="si" ','<li class="si toggle-host" ',H,expect=4)
html_sub('<span class="ic" aria-hidden="true"><svg><use href="#pl"/></svg></span>','<span class="toggle" aria-hidden="true"><i></i><i></i></span>',H)
html_sub('<div class="qa">','<div class="qa toggle-host">',H)
f='css/pages/home.css'
css_drop(f,'.tgl','.tgl i','.tgl i:last-child','.si:hover .tgl','.si.open .tgl,.si.open:hover .tgl','.si.open .tgl i','.qa .ic','.qa:hover .ic','.qa .ic svg','.qa.open .ic,.qa.open:hover .ic')
s=open(f).read()
# (mobile position rule re-added by hand inside the 900px query)
s=s.replace(',.tgl,.tgl i{transition:none}','{transition:none}')
s+='.si .toggle{justify-self:end}\n'
open(f,'w').write(s)
add_link('toggle',PAGES)
print('toggle done')
