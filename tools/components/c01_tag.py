import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from migrate import *
add_tokens('Tag',{'--tag-height':'var(--size-30)','--tag-height-sm':'var(--size-26)','--tag-height-lg':'var(--size-36)',
 '--tag-padding-x':'var(--space-8-12)','--tag-padding-x-sm':'var(--space-10)','--tag-padding-x-lg':'var(--space-14)',
 '--tag-radius':'var(--radius-chip)','--tag-font-size':'var(--text-micro-size)','--tag-bg':'var(--color-surface-raised)',
 '--tag-color':'var(--color-text-secondary)','--tag-gap':'var(--space-6)','--tag-dot-size':'var(--size-6)','--tag-list-gap':'var(--space-6)',
 '--badge-height':'var(--size-22)','--badge-padding-x':'var(--space-8)','--badge-radius':'var(--radius-badge)','--badge-bg':'var(--color-accent)'})
# existing logo chips on case media were called .badge; rename so the component name is free
html_sub('class="badge"><img','class="media-logo"><img')
# badge (top bar "New")
html_sub('<a class="tb" href="#svc-engineering" data-svc="svc-engineering"><span class="tg">','<a class="tb" href="#svc-engineering" data-svc="svc-engineering"><span class="badge">',expect=1)
html_sub('<a class="tb" href="index.html#svc-engineering"><span class="tg">','<a class="tb" href="index.html#svc-engineering"><span class="badge">',expect=4)
css_drop('css/components/topbar.css','.tb .tg')
# home case cards
html_sub('<span class="tg k">','<span class="tag tag--soft">',['index.html'],expect=4)
html_sub('<span class="tg">','<span class="tag">',['index.html'])
css_drop('css/pages/home.css','.tg','.tg.k')
# project cards (work, case study)
html_sub('<span class="tg y">','<span class="tag tag--sm tag--accent">',['work.html','case-compound.html'])
html_sub('<span class="tg">','<span class="tag tag--sm">',['work.html','case-compound.html'])
css_drop('css/components/project-card.css','.wc .mt .tg','.wc .mt .tg.y')
# review cards
html_sub(r'<div class="tgs">((?:<span>[^<]*</span>)+)</div>',lambda m:'<div class="tgs tag-list">'+m.group(1).replace('<span>','<span class="tag tag--muted">')+'</div>',['index.html'],regex=True)
css_drop('css/pages/home.css','.rc .tgs span'); css_strip('css/pages/home.css','.rc .tgs','display','flex-wrap','gap')
# story chips
import re
def chips(m):
    spans=re.findall(r'<span>[^<]*</span>',m.group(1))
    out=[s.replace('<span>','<span class="tag tag--dot%s">'%(' tag--dot-accent' if i==0 else '')) for i,s in enumerate(spans)]
    return '<div class="chips tag-list">'+''.join(out)+'</div>'
html_sub(r'<div class="chips">((?:<span>[^<]*</span>)+)</div>',chips,['index.html'],regex=True)
css_drop('css/pages/home.css','.sty .chips','.sty .chips span','.sty .chips span::before','.sty .chips span:first-child::before')
# case-study chips
html_sub(r'<ul class="chp"([^>]*)>(.*?)</ul>',lambda m:'<ul class="chp tag-list"'+m.group(1)+'>'+m.group(2).replace('<li>','<li class="tag tag--lg tag--muted">')+'</ul>',['case-compound.html'],regex=True,expect=1)
css_drop('css/pages/case-study.css','.chp li'); css_strip('css/pages/case-study.css','.chp','display','flex-wrap','list-style','padding')
# service sub-tags
html_sub(r'(<li class="si"[^>]*>.*?)<ul>((?:<li>[^<]*</li>)+)</ul>',lambda m:m.group(1)+'<ul class="tag-list">'+m.group(2).replace('<li>','<li class="tag tag--pill">')+'</ul>',['index.html'],regex=True)
css_drop('css/pages/home.css','.si li'); css_strip('css/pages/home.css','.si ul','display','flex-wrap','gap','list-style','padding')
for c in ['badge','tag']: add_link(c,PAGES)
print('tag done')
