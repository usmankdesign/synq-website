"""Step 2 of migration: extract design tokens from the approved CSS and rewrite every
hardcoded value as a token reference. Values resolve to exactly the same computed style.
Writes css/tokens.css and tokens/tokens.json, rewrites css/**/*.css in place."""
import re,os,glob,json,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
FILES=[f for f in glob.glob('css/**/*.css',recursive=True) if not f.endswith('tokens.css')]
SRC={f:open(f).read() for f in FILES}
DECL=re.compile(r'(?<=[{;])(\s*)([a-z-]+)(\s*:\s*)([^;{}]+)')
URL=re.compile(r'url\([^)]*\)')
CLAMP=r'clamp\((?:[^()]|\([^()]*\))*\)'
def num(s): 
    s=('%g'%float(s));return s.replace('.','p').replace('-','n')
# ------------------------------------------------------------------ inventory
inv=collections.defaultdict(collections.Counter)
CAT={'font-size':'fs','line-height':'lh','letter-spacing':'ls','font-weight':'fw','border-radius':'radius','box-shadow':'shadow','z-index':'z','opacity':'opacity'}
SPACE={'padding','margin','gap','row-gap','column-gap','padding-top','padding-bottom','padding-left','padding-right','padding-inline','padding-block','margin-top','margin-bottom','margin-left','margin-right','margin-inline','margin-block','scroll-padding-top','scroll-margin-top'}
SIZE={'width','height','min-width','min-height','max-width','max-height','flex-basis','inline-size','block-size'}
for f,s in SRC.items():
    for m in DECL.finditer(s):
        p,v=m.group(2),m.group(4).replace('!important','').strip()
        if p in CAT and not v.startswith('var('): inv[CAT[p]][v]+=1
        if p in SPACE|{'top','right','bottom','left','inset'}|SIZE:
            for t in re.findall(CLAMP+r'|(?<![\w.(-])-?\d*\.?\d+px',v):
                inv['space' if p in SPACE else 'size' if p in SIZE else 'pos'][t]+=1
        for t in re.findall(r'(?<![\w.])(\d*\.?\d+m?s)\b',v) if p.startswith(('transition','animation')) else []: inv['dur'][t]+=1
        for t in re.findall(r'cubic-bezier\([^)]*\)',v): inv['ease'][t]+=1
        if p in ('font-size','font'):
            for t in re.findall(CLAMP+r'|(?<![\w.(-])\d*\.?\d+px',v): inv['fs'][t]+=1
# ------------------------------------------------------------------ token tables
T=collections.OrderedDict()   # name -> value
def add(n,v): 
    T.setdefault(n,v);return n
# colour primitives
PRIM={'#000':'color-black','#fff':'color-white','#FFEB69':'color-yellow-300','#3A341C':'color-gold-900','#F4F4F4':'color-gray-50',
'#eeeeee':'color-gray-100','#ececec':'color-gray-150','#e9e9e9':'color-gray-200','#e6e6e6':'color-gray-250','#ddd':'color-gray-300',
'#111':'color-gray-950','#0d0d0d':'color-gray-975','#c4321e':'color-red-600'}
for h,n in PRIM.items(): add(n,h)
def colour_token(c):
    c0=c
    if c in PRIM: return PRIM[c]
    lc={k.lower():v for k,v in PRIM.items()}
    if c.lower() in lc: return lc[c.lower()]
    m=re.fullmatch(r'rgba\((\d+),(\d+),(\d+),(\.?\d*\.?\d+)\)',c.replace(' ',''))
    if m:
        r,g,b,a=m.groups();a=float(a);base={(0,0,0):'black',(255,255,255):'white',(255,235,105):'yellow-300'}.get((int(r),int(g),int(b)))
        if base:
            n=f'color-{base}-a{round(a*1000):03d}';return add(n,f'rgba({r},{g},{b},{("%g"%a).lstrip("0") or "0"})')
    return None
# semantic colours (light theme)
SEM={'color-text-primary':'var(--color-black)','color-text-secondary':'var(--color-black-a680)','color-text-tertiary':'var(--color-black-a460)',
'color-text-inverse':'var(--color-white)','color-text-accent-on-dark':'var(--color-yellow-300)','color-text-danger':'var(--color-red-600)',
'color-bg-page':'var(--color-white)','color-surface-muted':'var(--color-gray-50)','color-surface-inverse':'var(--color-black)','color-surface-raised':'var(--color-white)',
'color-border-default':'var(--color-black-a120)','color-border-strong':'var(--color-black)','color-border-inverse':'var(--color-white)',
'color-accent':'var(--color-yellow-300)','color-accent-strong':'var(--color-gold-900)','color-focus-ring':'var(--color-black)'}
colour_token('rgba(0,0,0,.68)');colour_token('rgba(0,0,0,.46)');colour_token('rgba(0,0,0,.12)')
def semantic_colour(prop,c):
    pt=colour_token(c)
    if not pt: return None
    if prop=='color':
        return {'color-black':'color-text-primary','color-white':'color-text-inverse','color-black-a680':'color-text-secondary','color-black-a460':'color-text-tertiary','color-red-600':'color-text-danger'}.get(pt,pt)
    if prop in('background','background-color'):
        return {'color-white':'color-surface-raised','color-black':'color-surface-inverse','color-gray-50':'color-surface-muted'}.get(pt,pt)
    if prop.startswith(('border','outline')):
        return {'color-black-a120':'color-border-default','color-black':'color-border-strong','color-white':'color-border-inverse'}.get(pt,pt)
    return pt
LEGACY={'--ink':'color-text-primary','--ink-2':'color-text-secondary','--ink-3':'color-text-tertiary','--rule':'color-border-default','--paper':'color-bg-page','--mist':'color-surface-muted','--yellow':'color-accent','--gold':'color-accent-strong',
'--font':'font-family-sans','--gut':'layout-gutter','--max':'layout-max-width','--r':'radius-card','--ease':'ease-standard','--ov':'hero-proof-overlap'}
def legacy(prop,name):
    if name=='--ink':
        if prop in('background','background-color'):return 'color-surface-inverse'
        if prop.startswith(('border','outline')):return 'color-border-strong'
        if prop in('color',):return 'color-text-primary'
        return 'color-black'
    if name=='--yellow' and prop=='color': return 'color-text-accent-on-dark'
    return LEGACY.get(name)
# scales from inventory
def scale(cat,prefix,fmt):
    used=collections.Counter()
    out={}
    for v,_ in sorted(inv[cat].items(),key=lambda kv:(-kv[1],kv[0])):
        n=fmt(v)
        if n is None: continue
        base=n;i=1
        while n in used: i+=1;n=f'{base}-v{i}'
        used[n]=1;out[v]=add(n,v)
    return out
def fluid_name(prefix):
    def f(v):
        m=re.match(r'clamp\(\s*(-?[\d.]+)px\s*,.*,\s*(-?[\d.]+)px\s*\)$',v)
        if m: return f'{prefix}-{num(m.group(1))}-{num(m.group(2))}'
        m=re.fullmatch(r'(-?[\d.]+)px',v)
        if m: return f'{prefix}-{num(m.group(1))}'
        return None
    return f
FS=scale('fs','font-size',fluid_name('font-size'))
SP={}
for cat in('space','size','pos'):
    pre={'space':'space','size':'size','pos':'offset'}[cat]
    SP[cat]=scale(cat,pre,fluid_name(pre))
RADIUS=scale('radius','radius',lambda v:'radius-'+{'50%':'round','999px':'pill','inherit':None}.get(v,'') if v in('50%','999px') else (fluid_name('radius')(v) if re.fullmatch(r'[\d.]+px',v) else None))
LH=scale('lh','line-height',lambda v:'line-height-'+num(v) if re.fullmatch(r'\d*\.?\d+',v) else None)
LS=scale('ls','letter-spacing',lambda v:'letter-spacing-'+num(v.replace('em','')) if re.fullmatch(r'-?\d*\.?\d+em',v) else ('letter-spacing-0' if v=='0' else None))
FW=scale('fw','font-weight',lambda v:'font-weight-'+{'300':'light','400':'regular','500':'medium'}[v] if v in('300','400','500') else None)
ZN={'300':'z-skip-link','81':'z-topbar','80':'z-header','79':'z-mobile-nav','90':'z-overlay','70':'z-floating','40':'z-sticky'}
Z={v:add(ZN[v],v) for v in inv['z'] if v in ZN}
OP=scale('opacity','opacity',lambda v:'opacity-'+num(v) if re.fullmatch(r'\d*\.?\d+',v) else None)
DUR=scale('dur','duration',lambda v:'duration-'+str(round(float(v[:-2])) if v.endswith('ms') else round(float(v[:-1])*1000)))
EASE={}
for i,(v,_) in enumerate(inv['ease'].most_common()): EASE[v]=add('ease-standard' if v.replace(' ','')=='cubic-bezier(.16,1,.3,1)' else f'ease-custom-{i}',v)
SH={}
for i,(v,_) in enumerate(sorted(inv['shadow'].items(),key=lambda kv:-kv[1])):
    if v=='none': continue
    SH[v]=add(f'shadow-{i+1}',v)
# ------------------------------------------------------------------ rewrite
def V(n): return f'var(--{n})'
def rw_value(prop,v):
    imp='!important' if '!important' in v else ''
    core=v.replace('!important','').rstrip()
    masks=[]
    def mask(m): masks.append(m.group(0));return f'\x00{len(masks)-1}\x00'
    core=URL.sub(mask,core)
    # legacy vars
    core=re.sub(r'var\((--[a-z0-9-]+)\)',lambda m:V(legacy(prop,m.group(1))) if legacy(prop,m.group(1)) else m.group(0),core)
    # colours
    gp='gradient' in core or 'shadow' in prop
    core=re.sub(r'#[0-9a-fA-F]{3,8}\b|rgba?\([^()]*\)',lambda m:V((colour_token(m.group(0)) if gp else semantic_colour(prop,m.group(0)))) if colour_token(m.group(0)) else m.group(0),core)
    if prop in('font-size',) and core in FS: core=V(FS[core])
    elif prop=='font':
        core=re.sub(CLAMP+r'|(?<![\w.(-])\d*\.?\d+px',lambda m:V(FS[m.group(0)]) if m.group(0) in FS else m.group(0),core)
        core=re.sub(r'^(300|400|500)\b',lambda m:V(FW[m.group(1)]),core)
    elif prop=='line-height' and core in LH: core=V(LH[core])
    elif prop=='letter-spacing' and core in LS: core=V(LS[core])
    elif prop=='font-weight' and core in FW: core=V(FW[core])
    elif prop=='border-radius' and core in RADIUS: core=V(RADIUS[core])
    elif prop=='z-index' and core in Z: core=V(Z[core])
    elif prop=='opacity' and core in OP: core=V(OP[core])
    elif prop=='box-shadow' and core in SH: core=V(SH[core])
    else:
        cat='space' if prop in SPACE else 'size' if prop in SIZE else 'pos' if prop in ('top','right','bottom','left','inset') else None
        if cat:
            core=re.sub(CLAMP+r'|(?<![\w.(-])-?\d*\.?\d+px',lambda m:V(SP[cat][m.group(0)]) if m.group(0) in SP[cat] else m.group(0),core)
        if prop.startswith(('transition','animation')):
            core=re.sub(r'(?<![\w.-])(\d*\.?\d+m?s)\b',lambda m:V(DUR[m.group(1)]) if m.group(1) in DUR else m.group(0),core)
        core=re.sub(r'cubic-bezier\([^)]*\)',lambda m:V(EASE[m.group(0)]) if m.group(0) in EASE else m.group(0),core)
    core=re.sub('\x00(\\d+)\x00',lambda m:masks[int(m.group(1))],core)
    return core+imp
for f,s in SRC.items():
    s=re.sub(r':root\{--ov:clamp\(64px,8\.9vw,128px\)\}\n?','',s)
    s=re.sub(r':root\{.*?\n\}\n','',s,count=1,flags=re.S)  # legacy :root in base.css -> tokens.css
    s=DECL.sub(lambda m:m.group(1)+m.group(2)+m.group(3)+rw_value(m.group(2),m.group(4)),s)
    open(f,'w').write(s)
# component + semantic layer
add('hero-proof-overlap','clamp(64px,8.9vw,128px)')

GROUPS=[('Colour primitives','color-'),('Font size scale','font-size-'),('Line height','line-height-'),('Letter spacing','letter-spacing-'),('Font weight','font-weight-'),
('Spacing scale','space-'),('Sizing scale','size-'),('Offsets','offset-'),('Radius scale','radius-'),('Shadows','shadow-'),('Z-index','z-'),('Opacity','opacity-'),('Durations','duration-'),('Easing','ease-')]
def keyf(n):
    nums=[float(x.replace('p','.').replace('n','-')) for x in re.findall(r'n?\d+(?:p\d+)?',n)]
    return (re.sub(r'n?\d+(?:p\d+)?','#',n),nums)
out=['/* Synq design tokens. Generated from the approved design by tools/tokenize.py, then curated.',' * Layers: 1 primitives  2 semantic  3 component. Pages and components reference semantic',' * or component tokens first and primitives only for one-off tints. See design-system/foundations. */',':root{','  color-scheme:light;','','  /* ---------- 1. Primitives ---------- */','  --font-family-sans:"Geist",ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;','  --layout-max-width:1560px;','  --layout-gutter:clamp(20px,3vw,48px);','  --radius-card:26px;','  --hero-proof-overlap:clamp(64px,8.9vw,128px);']
used=set()
for title,pre in GROUPS:
    names=sorted([n for n in T if n.startswith(pre) and n not in used],key=keyf)
    if not names: continue
    out.append(f'\n  /* {title} */')
    for n in names: used.add(n);out.append(f'  --{n}:{T[n]};')
out.append('\n  /* ---------- 2. Semantic ---------- */')
for n,v in SEM.items(): out.append(f'  --{n}:{v};')
out.append('\n  /* ---------- Legacy aliases (deprecated: use the semantic names) ---------- */')
for o,n in LEGACY.items(): out.append(f'  {o}:var(--{n});')
out.append('}')
open('css/tokens.css','w').write('\n'.join(out)+'\n')
json.dump({'primitives':T,'semantic':SEM,'legacy':LEGACY},open('/tmp/tokens_raw.json','w'),indent=1)
print(len(T),'primitive tokens')
