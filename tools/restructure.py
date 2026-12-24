"""Step 3: route rules into a component architecture and remove cross-file duplicates."""
import sys,os,re,glob;sys.path.insert(0,os.path.dirname(__file__));import cssmodel
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
P=lambda f:cssmodel.parse(open(f).read())
def route(sel):
    s=sel.split(',')[0].strip()
    if re.match(r'\.tb\b',s): return 'components/topbar'
    if re.match(r'\.btn\b',s) and not ' ' in s.split(':')[0]: return 'components/button'
    if re.match(r'\.eb(?:[.:+ ]|$)',s) and not s.startswith('.eb+'): return 'components/eyebrow'
    if s.startswith(('.eb+',)): return 'layout'
    if re.match(r'\.(wrap|grid)\b',s) or s=='.cmp,.how,.faq'.split(',')[0]: return 'layout'
    if re.match(r'\.(h2|k)\b',s): return 'components/typography'
    if re.match(r'\.(rv|cv)\b',s): return 'motion'
    if re.match(r'\.(trust|mq)\b',s): return 'components/trust'
    if re.match(r'\.(wl|wc)\b',s): return 'components/project-card'
    return None
OUT={k:[] for k in ['base','layout','motion','components/topbar','components/button','components/eyebrow','components/typography','components/trust','components/project-card']}
seen=set()
def take(items,mq,dest_default,keep):
    """walk items; routed rules go to OUT, others stay in keep list for the file"""
    for it in items:
        if it[0]=='at':
            if it[1].startswith('@keyframes'):
                d=None
                if 'mq' in it[1] or any(k in it[1] for k in ['marquee']): d='components/trust'
                (OUT[d] if d else keep).append(it);continue
            sub=[];take(it[2],it[1],dest_default,sub)
            if sub: keep.append(('at',it[1],sub))
            continue
        key=(mq,it[1],it[2])
        d=route(it[1]) or dest_default
        if dest_default=='__keep__' and d!='__keep__':
            # page files: drop exact duplicates of shared rules; move only page-owned components
            if key in seen: continue
            if not (d=='components/project-card' and CUR.endswith('work.css')) and not (d in('components/button','components/eyebrow') and CUR.endswith('home.css')): d='__keep__'
        if d=='__keep__' and CUR.endswith('case-study.css') and route(it[1])=='components/project-card': continue
        if d and d!='__keep__':
            if key in seen: continue
            seen.add(key)
            if mq:
                tgt=OUT[d]
                if tgt and tgt[-1][0]=='at' and tgt[-1][1]==mq: tgt[-1][2].append(it)
                else: tgt.append(('at',mq,[it]))
            else: OUT[d].append(it)
        else:
            if d=='__keep__' and key in seen: continue
            keep.append(it)
order=['css/base.css','css/components/trust.css','css/components/header.css','css/pages/home.css','css/pages/intro.css','css/pages/contact.css','css/pages/work.css','css/pages/case-study.css','css/components/cta.css','css/components/footer.css']
for f in order:
    CUR=f;items=P(f);keep=[]
    take(items,'', 'base' if f=='css/base.css' else ('components/trust' if f.endswith('trust.css') else '__keep__'),keep)
    if f in('css/base.css','css/components/trust.css'): continue
    open(f,'w').write(cssmodel.text(keep))
os.remove('css/components/trust.css') if False else None
HEAD={'base':'Reset, element defaults, focus and accessibility helpers.','layout':'Page container, 12-column grid and vertical rhythm rules.','motion':'Scroll reveal and reduced-motion handling.',
'components/topbar':'Announcement bar above the header.','components/button':'Button: base + variants ink, wh (white), ol (outline on dark), sm.','components/eyebrow':'Eyebrow label above section headings. Variants: dk (on dark).',
'components/typography':'Shared text styles: .h2 section heading, .k caption.','components/trust':'Client logo marquee strip.','components/project-card':'Project card grid used on Work and case-study pages.'}
for k,v in OUT.items():
    os.makedirs(os.path.dirname('css/'+k+'.css') or 'css',exist_ok=True)
    open('css/'+k+'.css','w').write(f'/* {v} */\n'+cssmodel.text(v and v or []) if False else f'/* {HEAD[k]} */\n'+cssmodel.text(OUT[k]))
print({k:len(v) for k,v in OUT.items()})
