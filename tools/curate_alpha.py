"""Curate the transparency (alpha) primitives onto one fixed scale.

Every --color-<hue>-aNNN primitive is snapped to the nearest step of ALPHA_SCALE,
renamed to match (a140 -> a150), and every reference in css/ is rewritten.
Duplicates collapse into one token. Run prune_tokens.py and format_tokens.py after.
usage: python3 tools/curate_alpha.py [--dry]
"""
import re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

ALPHA_SCALE = [0, .025, .05, .08, .1, .12, .15, .2, .25, .3, .35, .4, .45, .5,
               .55, .6, .65, .7, .75, .8, .85, .9]
RX = re.compile(r'^(\s*)(--color-([a-z]+(?:-\d+)?)-a(\d{3})):rgba\((\d+),(\d+),(\d+),([\d.]+)\);', re.M)

def snap(a):
    return min(ALPHA_SCALE, key=lambda s: (abs(s - a), -s))

def name(hue, a):
    return f'--color-{hue}-a{round(a * 1000):03d}'

tok = open('css/tokens.css').read()
renames, defs = {}, {}
for m in RX.finditer(tok):
    old, hue, r, g, b, a = m.group(2), m.group(3), m.group(5), m.group(6), m.group(7), float(m.group(8))
    s = snap(a)
    new = name(hue, s)
    renames[old] = new
    defs[new] = f'rgba({r},{g},{b},{("%g" % s).lstrip("0") or "0"})'

changed = {o: n for o, n in renames.items() if o != n}
print(f'{len(renames)} alpha tokens -> {len(set(renames.values()))} on the scale; {len(changed)} renamed')
for o, n in sorted(changed.items()):
    print(f'  {o} -> {n}')
if '--dry' in sys.argv:
    sys.exit()

# replace the block of definitions: drop all old alpha defs, insert curated set after the first one's position
first = RX.search(tok).start()
tok_wo = RX.sub('', tok)
tok_wo = re.sub(r'\n{3,}', '\n\n', tok_wo)
block = ''.join(f'\n  {n}:{v};' for n, v in sorted(defs.items()))
# insert after --color-black: line
tok_wo = re.sub(r'(\n\s*--color-black:[^;]+;)', lambda m: m.group(1) + block, tok_wo, count=1)

def rewrite(s):
    for o, n in changed.items():
        s = re.sub(re.escape(o) + r'(?![\w-])', n, s)
    return s

open('css/tokens.css', 'w').write(rewrite(tok_wo))
for f in glob.glob('css/**/*.css', recursive=True) + glob.glob('*.html') + glob.glob('templates/*'):
    if f.endswith('tokens.css'):
        continue
    s = open(f).read()
    t = rewrite(s)
    if t != s:
        open(f, 'w').write(t)
        print('updated', f)
