"""Design system 3.0: replace the inventory of raw primitives with curated scales.

Each family is rebuilt from the values the approved site uses:
  font-size     fluid type ramp, --font-size-1 ... -N (clustered, <=10% apart at 390 and 1440px)
  space         4px grid; fluid pairs snapped to grid steps (--space-16-24 = 16px at 390 -> 24px at 1440)
  size          same grid for small sizes, 4px/10px rounding for large ones
  offset        same grid as space
  radius        2, 4, 8, 12, 14, 16, 18, 24, card (26), pill, round
  line-height   0.6, 0.92, 0.96, 1, 1.1, 1.2, 1.35, 1.45, 1.55
  letter-spacing  -0.06 ... 0em in 0.01em steps
  duration      instant/stagger steps, 100 ... 1600ms UI steps, long loop durations kept
Every reference in css/ is rewritten to the new token. Run prune_tokens.py and format_tokens.py after.
Fluid values interpolate linearly between a 390px and a 1440px viewport and clamp outside it."""
import re, os, glob, collections, math
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
TOK = 'css/tokens.css'
t = open(TOK).read()
D = dict(re.findall(r'(--[a-z0-9-]+):([^;]+);', t))
FILES = [f for f in glob.glob('css/**/*.css', recursive=True)]
CSS = {f: open(f).read() for f in FILES}
use = collections.Counter(re.findall(r'var\((--[a-z0-9-]+)\)', ''.join(CSS.values())))

def split_args(s):
    out, d, cur = [], 0, ''
    for ch in s:
        if ch == '(': d += 1
        if ch == ')': d -= 1
        if ch == ',' and d == 0: out.append(cur); cur = ''
        else: cur += ch
    return out + [cur]
def ev(v, w):
    v = re.sub(r'var\((--[a-z0-9-]+)\)', lambda m: D[m.group(1)], v.strip())
    m = re.match(r'(clamp|min|max)\((.*)\)$', v)
    if m:
        a = [ev(p, w) for p in split_args(m.group(2))]
        return max(a[0], min(a[1], a[2])) if m.group(1) == 'clamp' else (min(a) if m.group(1) == 'min' else max(a))
    v = v.replace('calc(', '(')
    v = re.sub(r'(-?[\d.]+)px', r'(\1)', v)
    v = re.sub(r'(-?[\d.]+)vw', lambda m: f'({float(m.group(1)) * w / 100})', v)
    return float(eval(v))
def evs(v, w):
    try: return ev(v, w)
    except Exception: return None
def q(x, step=.25): return round(x / step) * step
def num(x): return ('%g' % x).replace('.', 'p').replace('-', 'n')
def fluid(a, b):
    if abs(a - b) < 1e-9: return f'{a:g}px'
    s = (b - a) / 1050; i = a - s * 390
    lo, hi = min(a, b), max(a, b)
    return f'clamp({lo:g}px,{i:.2f}px + {s * 100:.3f}vw,{hi:g}px)'

NEW = collections.OrderedDict(); MAP = {}
def family(prefix): return {k: v for k, v in D.items() if k.startswith(prefix + '-') and 'var(' not in v}

# ---------------------------------------------------------------- font sizes
fs = {k: v for k, v in family('--font-size').items() if evs(v, 390) is not None}
pts = sorted([(ev(v, 1440), ev(v, 390), k, max(use[k], 1)) for k, v in fs.items()])
tol = lambda x: max(1.0, x * (.10 if x < 30 else .045))
cl = []
for p in pts:
    for c in cl:
        if all(abs(p[0] - o[0]) <= tol(max(p[0], o[0])) and abs(p[1] - o[1]) <= tol(max(p[1], o[1])) for o in c):
            c.append(p); break
    else: cl.append([p])
steps = []
for c in cl:
    w = sum(o[3] for o in c)
    steps.append((q(sum(o[1] * o[3] for o in c) / w), q(sum(o[0] * o[3] for o in c) / w), c))
steps.sort(key=lambda s: (s[1], s[0]))
for i, (a, b, c) in enumerate(steps, 1):
    rep = max(c, key=lambda o: o[3])[2]
    n = f'--font-size-{i}'; NEW[n] = D[rep]
    for o in c: MAP[o[2]] = n

# ---------------------------------------------------------------- space / offset grid
G = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 28, 32, 36, 40, 44, 48, 56, 64, 72, 80, 88, 96, 104, 112, 120, 128, 144, 160, 192, 224, 256, 320]
def snap(x, grid=G):
    s = -1 if x < 0 else 1
    return s * min(grid, key=lambda g: abs(g - abs(x)))
def grid_family(prefix, exact_over=None):
    for k, v in family(prefix).items():
        a, b = evs(v, 390), evs(v, 1440)
        if a is None or b is None: continue
        sa, sb = snap(a), snap(b)
        if exact_over is not None and max(abs(sa - a), abs(sb - b)) > exact_over: sa, sb = q(a, 1), q(b, 1)
        name = f'{prefix}-{num(sa)}' if sa == sb else f'{prefix}-{num(sa)}-{num(sb)}'
        CAND.setdefault(name, []).append((use[k], k, sa, sb)); MAP[k] = name
CAND = {}
def reshape(v, lo, hi):
    m = re.match(r'clamp\((.*)\)$', v.strip())
    if not m or lo == hi: return f'{lo:g}px' if lo == hi else fluid(lo, hi)
    a = split_args(m.group(1))
    return f'clamp({min(lo,hi):g}px,{a[1].strip()},{max(lo,hi):g}px)'
def settle():
    for name, c in CAND.items():
        u, k, sa, sb = max(c)
        NEW[name] = reshape(D[k], sa, sb)
    CAND.clear()
grid_family('--space')
grid_family('--offset', exact_over=2)
settle()

# ---------------------------------------------------------------- sizes
SG = [1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 36, 40, 44, 48, 52, 56, 60, 64]
def snap_size(x):
    if abs(x) <= 64: return min(SG, key=lambda g: abs(g - abs(x))) * (1 if x >= 0 else -1)
    if abs(x) <= 200: return round(x / 4) * 4
    return round(x / 10) * 10
for k, v in family('--size').items():
    a, b = evs(v, 390), evs(v, 1440)
    if a is None or b is None or not re.fullmatch(r'[-\d.]+px|clamp\([^;]*\)|calc\([^;]*\)', v.strip()): continue
    if 'clamp' not in v and abs(a - b) > 1e-6: continue          # vw/% expressions stay as they are
    sa, sb = snap_size(a), snap_size(b)
    name = f'--size-{num(sa)}' if sa == sb else f'--size-{num(sa)}-{num(sb)}'
    CAND.setdefault(name, []).append((use[k], k, sa, sb)); MAP[k] = name
settle()

# ---------------------------------------------------------------- radius
RAD = {'2': 2, '5': 4, '7': 8, '8': 8, '9': 8, '10': 12, '11': 12, '12': 12, '13': 12, '14': 14, '16': 16, '18': 18, '20': 18, '24': 24}
for r, nv in RAD.items():
    if f'--radius-{r}' in D: NEW[f'--radius-{nv}'] = f'{nv}px'; MAP[f'--radius-{r}'] = f'--radius-{nv}'

# ---------------------------------------------------------------- line height
LH = [(.6, '0p6'), (.92, '0p92'), (.96, '0p96'), (1, '1'), (1.1, '1p1'), (1.2, '1p2'), (1.35, '1p35'), (1.45, '1p45'), (1.55, '1p55')]
for k, v in family('--line-height').items():
    x = float(v); val, nm = min(LH, key=lambda p: abs(p[0] - x))
    NEW[f'--line-height-{nm}'] = ('%g' % val); MAP[k] = f'--line-height-{nm}'

# ---------------------------------------------------------------- letter spacing
for k, v in family('--letter-spacing').items():
    x = float(v.replace('em', '')); r = round(x * 100) / 100
    nm = f'--letter-spacing-{num(r)}'; NEW[nm] = ('%gem' % r) if r else '0'; MAP[k] = nm

# ---------------------------------------------------------------- duration
UI = [100, 200, 300, 400, 500, 600, 800, 1000, 1200, 1400, 1600]
for k, v in family('--duration').items():
    ms = float(v[:-2]) if v.endswith('ms') else float(v[:-1]) * 1000
    if ms < 100 or ms > 2000: nv = int(round(ms))                       # staggers and loop durations: exact
    else: nv = min(UI, key=lambda u: abs(u - ms))
    nm = f'--duration-{nv}'; NEW[nm] = f'{nv}ms'; MAP[k] = nm

# ---------------------------------------------------------------- rewrite
def rw(s):
    return re.sub(r'var\((--[a-z0-9-]+)\)', lambda m: f'var({MAP.get(m.group(1), m.group(1))})', s)
for f, s in CSS.items():
    if f == TOK: continue
    open(f, 'w').write(rw(s))
# tokens: drop old family definitions, rewrite references, add new definitions
body = rw(re.sub(r'\n\s*(--[a-z0-9-]+):[^;]*;', lambda m: '' if m.group(1) in MAP else m.group(0), t))
add = ''.join(f'\n  {k}:{v};' for k, v in NEW.items())
body = body.replace('  color-scheme:light;', '  color-scheme:light;' + add, 1)
open(TOK, 'w').write(body)
fam = collections.Counter(re.match(r'--([a-z]+(?:-[a-z]+)?)', k).group(1) for k in NEW)
print('mapped', len(MAP), 'tokens onto', len(NEW), 'scale steps:', dict(fam))
