import sys,os,re;sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from migrate import *
html_sub('<a class="rd" ','<a class="rd link" ',['index.html'],expect=4)
html_sub('<a class="fmore" ','<a class="fmore link" ',['index.html'])
html_sub(r'(class="rh"><p>[^<]*</p>)<a href=',r'\1<a class="link" href=',['index.html'],regex=True,expect=1)
html_sub(r'(class="em">Or email )<a href=',r'\1<a class="link" href=',regex=True)
html_sub(r'(class="alt">[^<]*)<a href=',r'\1<a class="link-inline" href=',['intro.html'],regex=True,expect=1)
html_sub(r'(class="nt">[^<]*)<a href=',r'\1<a class="link-inline" href=',['contact.html'],regex=True)
html_sub('<a class="me" ','<a class="me link-inline" ')
H='css/pages/home.css'
css_drop(H,'.case .rd,.rvw .rh a,.ask .em a,.fmore,.see,.alt a,.fm .nt a,.mnav .me','.case .rd:hover,.rvw .rh a:hover,.ask .em a:hover,.fmore:hover,.see:hover,.alt a:hover,.fm .nt a:hover,.mnav .me:hover','.case .rd:hover','.ask .em a:hover','.fmore:hover')
for f in glob.glob('css/**/*.css',recursive=True):
    if 'components/link.css' in f or 'tokens' in f: continue
    css_drop(f,'.case .rd,.rvw .rh a,.ask .em a,.fmore,.see,.alt a,.fm .nt a,.mnav .me','.case .rd:hover,.rvw .rh a:hover,.ask .em a:hover,.fmore:hover,.see:hover,.alt a:hover,.fm .nt a:hover,.mnav .me:hover','.case .rd:hover','.ask .em a:hover','.fmore:hover')
    for sel in ['.case .rd','.rvw .rh a','.ask .em a','.fmore']: css_strip(f,sel,'color','text-decoration','background','padding-bottom','transition')
    for sel in ['.alt a','.fm .nt a','.mnav .me']: css_strip(f,sel,'color','text-underline-offset')
add_link('link',PAGES)
print('link done')
