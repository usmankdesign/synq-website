"""Rewrite css/tokens.css in canonical grouped order and emit tokens/tokens.json (W3C DTCG format).
css/tokens.css is the source of truth; run this after any token change."""
import re,os,json
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
src=open('css/tokens.css').read()
decl=[(m.group(1),m.group(2).strip()) for m in re.finditer(r'(--[a-z0-9-]+)\s*:\s*((?:[^;"]|"[^"]*")+);',src)]
seen={};[seen.setdefault(k,v) for k,v in decl]
D=seen
LEGACY=['--ink','--ink-2','--ink-3','--rule','--paper','--mist','--yellow','--gold','--font','--gut','--max','--r','--ease','--ov']
def num(n): return [float(x.replace('p','.').replace('n','-')) for x in re.findall(r'n?\d+(?:p\d+)?',n)]
def sk(n): return (re.sub(r'n?\d+(?:p\d+)?','#',n),num(n),n)
G=[('1. PRIMITIVES',None),
 ('Font family','--font-family-'),('Layout','--layout-'),('Colour: neutrals','--color-(black|white|gray)'),('Colour: brand','--color-(yellow|gold)'),('Colour: feedback','--color-red'),
 ('Font size scale (static px and fluid clamp, named min-max)','--font-size-'),('Font weight','--font-weight-'),('Line height','--line-height-'),('Letter spacing (em)','--letter-spacing-'),
 ('Spacing scale (padding, margin, gap)','--space-[n0-9]'),('Sizing scale (width, height)','--size-'),('Offsets (top, right, bottom, left)','--offset-'),
 ('Radius','--radius-'),('Border width','--border-width-'),('Focus and underline offsets','--(focus-ring|underline)-offset'),('Shadows: elevation','--shadow-elevation'),('Shadows: rings and outlines','--shadow-ring'),('Shadows: other','--shadow-[0-9]'),
 ('Z-index','--z-'),('Opacity','--opacity-'),('Duration','--duration-'),('Easing','--ease-'),
 ('2. SEMANTIC',None),('Colour roles','--color-(text|bg|surface|border|accent|focus)'),('Typography roles','--text-'),('Layout rhythm','--space-(section|grid|eyebrow)'),
 ('3. COMPONENT',None),('Button','--button-'),('Card','--card-'),('Topbar','--topbar-'),('Header and nav','--(header|nav)-'),('Footer','--footer-'),('Home hero','--hero-')]
used=set();out=['/* =========================================================================',' * Synq design tokens  ·  source of truth for every design value on the site',' * Layers:  1 primitives (raw scales)  →  2 semantic (intent)  →  3 component',' * Rule: components and pages use semantic/component tokens first; primitives',' * only for one-off tints. Never hardcode a value in a stylesheet.',' * Docs: design-system/foundations/tokens.md   JSON: tokens/tokens.json',' * ========================================================================= */',':root{','  color-scheme:light;']
for title,rx in G:
    if rx is None: out.append(f'\n  /* ======== {title} ======== */');continue
    names=sorted([n for n in D if n not in used and n not in LEGACY and re.match(rx,n)],key=sk)
    if not names: continue
    out.append(f'\n  /* {title} */')
    for n in names: used.add(n);out.append(f'  {n}:{D[n]};')
rest=[n for n in D if n not in used and n not in LEGACY]
assert not rest,rest
pass
for n in LEGACY:
    if n in D: out.append(f'  {n}:{D[n]};')
out.append('}')
open('css/tokens.css','w').write('\n'.join(out)+'\n')
# DTCG JSON
def ttype(n,v):
    if n.startswith('--color'): return 'color'
    if n.startswith(('--font-family',)): return 'fontFamily'
    if n.startswith('--font-weight'): return 'fontWeight'
    if n.startswith(('--duration',)): return 'duration'
    if n.startswith('--ease'): return 'cubicBezier'
    if n.startswith('--shadow'): return 'shadow'
    if n.startswith(('--opacity','--z-','--line-height','--text-body-line-height')): return 'number'
    return 'dimension'
def ref(v): return re.sub(r'var\(--([a-z0-9-]+)\)',lambda m:'{'+m.group(1)+'}',v)
J={'$description':'Synq design tokens, generated from css/tokens.css by tools/format_tokens.py. Values are CSS strings; references use {token-name}.'}
for layer,(a,b) in {'primitive':(1,24),'semantic':(25,28),'component':(29,len(G))}.items():
    J[layer]={}
for n,v in D.items():
    if n in LEGACY: grp='legacy'
    elif re.match(r'--(color-(text|bg|surface|border|accent|focus)|text-|space-(section|grid|eyebrow))',n): grp='semantic'
    elif re.match(r'--(button|card|topbar|header|nav|footer|hero)-',n): grp='component'
    else: grp='primitive'
    J.setdefault(grp,{})[n[2:]]={'$value':ref(v),'$type':ttype(n,v)}
os.makedirs('tokens',exist_ok=True);json.dump(J,open('tokens/tokens.json','w'),indent=2)
print({k:len(v) for k,v in J.items() if isinstance(v,dict)})
