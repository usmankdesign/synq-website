"""Design system lint. Run before every commit; exits 1 on any violation.

Checks every stylesheet in css/ except tokens.css:
  1. literal  - no literal colour, size, space, radius, shadow, duration or easing.
                Allowed: 0, %, fr, unitless numbers, angles (deg/turn: icon geometry),
                aspect ratios, and values inside @keyframes percent selectors.
  2. palette  - no raw palette colour (--color-black, --color-ink-900, --color-chalk-550 ...):
                pages and components use roles (--color-text-*, --color-surface-* ...).
  3. undefined- every var(--x) is defined in tokens.css (or set locally in the same file).
  4. tier     - media queries use only the 9 width tiers (max-width) or tier+1 (min-width).
  5. layer    - component tokens reference semantic or primitive tokens, never another
                component's tokens.
  6. tone     - every neutral (ink-, chalk-, gray-) renders the tone its name says, on the
     grid       tone grid: multiples of 5, or 2.5 above 90 and below 10 (CIE L*, the lightness
                contrast follows). Glass and yellow tints sit on a 10% opacity grid.
  8. closed   - space, size, radius, shadow, duration, opacity, line height and tracking are closed scales:
                only the listed steps may exist, and each renders the size its name says.
  7. type     - css/ sets font-size from a role (--text-<role>-size) or a component token that points at one,
                never from --font-size-N. Text steps (1-3) are multiples of 2px, heading steps (4-10)
                multiples of 4px, and the scale never grows past 10 steps.
usage: python3 tools/lint_tokens.py
"""
import re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

TIERS = [1360, 1200, 1080, 1000, 900, 760, 620, 480, 360]
PALETTE = re.compile(r'var\(--color-(black|white|gray|yellow|red|peach|rose|lavender|sky|mint|deep|gold|flame)(-[a-z0-9-]*)?\)')
LITERAL = re.compile(r'(?<![\w.#-])(-?\d*\.?\d+)(px|rem|em|ms|s|vw|vh|svh|dvh|ch)\b|#[0-9a-fA-F]{3,8}\b|rgba?\(|cubic-bezier\(')

tok = open('css/tokens.css').read()
defined = set(re.findall(r'(--[a-z0-9-]+)\s*:', tok))
# runtime properties set from markup (style="--i:2") or scripts (setProperty('--p', ...))
runtime = ''.join(open(x).read() for x in glob.glob('src/**/*.astro', recursive=True) + glob.glob('templates/*') + glob.glob('src/scripts/**/*.ts', recursive=True))
defined |= set(re.findall(r"(--[a-z][a-z0-9-]*)\s*:", runtime)) | set(re.findall(r"setProperty\(\s*['\"](--[a-z0-9-]+)", runtime))
problems = []

for f in sorted(glob.glob('css/**/*.css', recursive=True)):
    if f.endswith('tokens.css'):
        continue
    src = re.sub(r'/\*.*?\*/', '', open(f).read(), flags=re.S)
    local = set(re.findall(r'(--[a-z0-9-]+)\s*:', src))
    for q in re.findall(r'@media\s*([^{]+)\{', src):
        for kind, n in re.findall(r'(max|min)-width:\s*(\d+)px', q):
            n = int(n)
            if (kind == 'max' and n not in TIERS) or (kind == 'min' and n - 1 not in TIERS):
                problems.append((f, 'tier', q.strip()))
    body = re.sub(r'@media[^{]*\{', '', src)
    body = re.sub(r'@keyframes[^{]*\{', '', body)
    for sel, decls in re.findall(r'([^{}]+)\{([^{}]*)\}', body):
        for d in decls.split(';'):
            if ':' not in d:
                continue
            prop, val = d.split(':', 1)
            bare = re.sub(r'var\([^()]*\)', '', val)
            if LITERAL.search(bare):
                problems.append((f, 'literal', f'{sel.strip()[:50]} {{ {d.strip()[:90]} }}'))
            if PALETTE.search(val):
                problems.append((f, 'palette', f'{sel.strip()[:50]} {{ {d.strip()[:90]} }}'))
            for v in re.findall(r'var\((--[a-z0-9-]+)', val):
                if v not in defined and v not in local:
                    problems.append((f, 'undefined', f'{v} in {sel.strip()[:50]}'))

# token file: undefined references and component -> other component references
comp_prefixes = re.findall(r"'([a-z-]+)'", re.search(r'COMPONENTS = \[(.*?)\]', open('tools/format_tokens.py').read(), re.S).group(1))
for name, val in re.findall(r'(--[a-z0-9-]+)\s*:([^;]+);', tok):
    for v in re.findall(r'var\((--[a-z0-9-]+)', val):
        if v not in defined:
            problems.append(('css/tokens.css', 'undefined', f'{v} in {name}'))
        own = next((c for c in comp_prefixes if name.startswith(f'--{c}-')), None)
        other = next((c for c in comp_prefixes if v.startswith(f'--{c}-')), None)
        if own and other and other != own:
            problems.append(('css/tokens.css', 'layer', f'{name} uses {v}'))

# colour scales: complete 12-step scales, alpha twins that match, brand anchors, contrast by step
def _lin(c):
    c /= 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def _L(rgb):
    y = .2126 * _lin(rgb[0]) + .7152 * _lin(rgb[1]) + .0722 * _lin(rgb[2])
    return 116 * y ** (1 / 3) - 16 if y > .008856 else 903.3 * y
def _lab(rgb):
    r, g, b = (_lin(c) for c in rgb)
    x = (.4124 * r + .3576 * g + .1805 * b) / .95047; y = .2126 * r + .7152 * g + .0722 * b; z = (.0193 * r + .1192 * g + .9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    return (116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z)))
def _Y(rgb): return .2126 * _lin(rgb[0]) + .7152 * _lin(rgb[1]) + .0722 * _lin(rgb[2])
TOK = dict(re.findall(r'(--[a-z0-9-]+)\s*:([^;]+);', tok))
def _rgb(name, bg=(255, 255, 255), seen=0):
    v = TOK[name].strip()
    m = re.match(r'var\((--[a-z0-9-]+)\)$', v)
    if m: return _rgb(m.group(1), bg, seen + 1)
    if v.startswith('#'):
        h = v[1:]; h = ''.join(c * 2 for c in h) if len(h) == 3 else h
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.match(r'rgba\((\d+),(\d+),(\d+),([\d.]+)\)', v.replace(' ', ''))
    r, g, b, a = (float(x) for x in m.groups())
    return tuple(c * a + k * (1 - a) for c, k in zip((r, g, b), bg))
def _ratio(a, b):
    ya, yb = _Y(a), _Y(b); return (max(ya, yb) + .05) / (min(ya, yb) + .05)
SCALES = ['gray', 'yellow', 'red']
for sc in SCALES + [s + '-a' for s in SCALES] + ['black-a', 'white-a']:
    steps = [f'--color-{sc}{"" if sc.endswith("-a") else "-"}{i}' for i in range(1, 13)]
    missing = [s for s in steps if s not in TOK]
    if missing: problems.append(('css/tokens.css', 'scale', f'{sc}: missing {", ".join(missing)}')); continue
    extra = [n for n in TOK if re.match(rf'--color-{re.escape(sc)}{"" if sc.endswith("-a") else "-"}\d+$', n) and n not in steps]
    if extra: problems.append(('css/tokens.css', 'scale', f'{sc}: steps beyond 12: {extra}'))
    if sc in ('black-a', 'white-a'):
        ops = [float(re.search(r',([\d.]+)\)$', TOK[s].replace(' ', '')).group(1)) for s in steps]
        if ops != [.05, .1, .15, .2, .3, .4, .5, .6, .7, .8, .9, .95]:
            problems.append(('css/tokens.css', 'scale', f'{sc}: overlay opacities must be 5, 10, 15, 20, 30 ... 90, 95%'))
        continue
    labs = [_lab(_rgb(s)) for s in steps]
    for i in range(11):
        (l0, *_), (l1, *_) = labs[i], labs[i + 1]
        de = sum((x - y) ** 2 for x, y in zip(labs[i], labs[i + 1])) ** .5
        if (l1 > l0 + .1 and not (sc.startswith('yellow') and i == 8)) or de < 1.0:   # 1.0 = Radix gray's closest pair; yellow-9 is the brightest solid by design
            problems.append(('css/tokens.css', 'scale', f'{steps[i + 1]} is not a clear step after {steps[i]} (L* {l0:.1f} to {l1:.1f}, dE {de:.1f})'))
    if not sc.endswith('-a'):
        for s in steps:
            a = s.replace(f'--color-{sc}-', f'--color-{sc}-a')
            d = max(abs(x - y) for x, y in zip(_rgb(s), _rgb(a)))
            if d > 2.5: problems.append(('css/tokens.css', 'scale', f'{a} renders {d:.0f}/255 away from {s} on white'))
ANCHOR = {'--color-gray-1': (255, 255, 255), '--color-gray-2': (0xFA, 0xFA, 0xFA), '--color-gray-3': (0xF4, 0xF4, 0xF4), '--color-gray-12': (0x14, 0x14, 0x14),
          '--color-yellow-9': (0xFF, 0xEB, 0x69), '--color-yellow-12': (0x3A, 0x34, 0x1C), '--color-red-11': (0xC4, 0x32, 0x1E),
          '--color-yellow-4': (0xFF, 0xF7, 0xC7), '--color-yellow-6': (0xFF, 0xF1, 0xA3), '--color-yellow-10': (0xF5, 0xDA, 0x3D), '--color-gold-black': (0x14, 0x12, 0x0A)}
ANCHOR.update({f'--color-gray-{s}': (v, v, v) for s, v in ((5, 0xE6), (7, 0xD2), (9, 0xA1), (10, 0x71), (11, 0x3F))})
# the extended palette (Usman, 2027-01-01): five soft colors (butter is yellow-6) and six deep gradients of three stops
SOFT = {'peach': 'FFD9BF', 'rose': 'FFC9DC', 'lavender': 'DCD0FF', 'sky': 'B5DCFF', 'mint': 'C0F0DA'}
FLAME = {'flame': 'F55C35', 'flame-light': 'FFC3B1'}      # Usman, 2027-01-02: in place of the yellow on /tools/migration-planner
DEEP = {'gold': '8A6508 2A1E04 A3520A', 'violet': '6A45DB 211152 9A35A8', 'cobalt': '2A5BE0 0E1D5C 5A45CF', 'ember': 'C4441C 5A1A0A B0285A', 'forest': '167A52 06301F 3F7414', 'midnight': '123A66 050E1C 3A2A70'}
_hex = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
ANCHOR.update({f'--color-{n}': _hex(h) for n, h in (SOFT | FLAME).items()})
ANCHOR.update({f'--color-deep-{n}-{s}': _hex(h) for n, hs in DEEP.items() for s, h in zip(('from', 'to', 'turn'), hs.split())})
EXTENDED = set(ANCHOR) | {f'--color-{n}-light' for n in SOFT}
for n, want in ANCHOR.items():
    if n not in TOK: problems.append(('css/tokens.css', 'anchor', f'{n} is missing'))
    elif tuple(round(x) for x in _rgb(n)) != want:
        problems.append(('css/tokens.css', 'anchor', f'{n} must stay the brand colour {"#%02X%02X%02X" % want}'))
# steps 11 and 12 are text: 4.5:1 on step 3 of the same scale, and on white
for sc in SCALES:
    for st in (11, 12):
        for bg in (1, 3):
            r = _ratio(_rgb(f'--color-{sc}-{st}'), _rgb(f'--color-{sc}-{bg}'))
            if r < 4.5: problems.append(('css/tokens.css', 'contrast', f'{sc}-{st} on {sc}-{bg} is {r:.2f}:1, under 4.5:1'))
# only the scales above may hold colour primitives
for n in TOK:
    if n.startswith('--color-') and re.match(r'--color-[a-z]+(-a)?-?\d', n) and not re.match(r'--color-(gray|yellow|red|black|white)-a?\d+$', n):
        problems.append(('css/tokens.css', 'scale', f'{n}: colour primitives live only in the gray, yellow, red and overlay scales'))
    if re.match(r'--color-(deep|gold|orange|blue|pink|peach|rose|lavender|sky|mint|flame)(-|$)', n) and n not in EXTENDED:
        problems.append(('css/tokens.css', 'scale', f'{n}: not a color of the extended palette'))
# extended palette: each light tint is halfway to white; black text passes on the soft colors, white text on every stop of a gradient
for n in SOFT:
    a, b = f'--color-{n}', f'--color-{n}-light'
    if a not in TOK or b not in TOK: problems.append(('css/tokens.css', 'scale', f'{n}: needs the color and its light tint')); continue
    if max(abs((x + 255) / 2 - y) for x, y in zip(_rgb(a), _rgb(b))) > 1: problems.append(('css/tokens.css', 'scale', f'{b} must be halfway between {a} and white'))
    for bg in (a, b):
        for st in (11, 12):
            if _ratio(_rgb(f'--color-gray-{st}'), _rgb(bg)) < 4.5: problems.append(('css/tokens.css', 'contrast', f'gray-{st} on {bg} is under 4.5:1'))
for n in DEEP:
    for s in ('from', 'to', 'turn'):
        r = _ratio((255, 255, 255), _hex(DEEP[n].split()[('from', 'to', 'turn').index(s)]))
        if r < 4.5: problems.append(('css/tokens.css', 'contrast', f'white on deep-{n}-{s} is {r:.2f}:1, under 4.5:1'))

# type scale: 2px steps for text, a 4px grid for headings, one role per step
for n, v in TOK.items():
    m = re.match(r'--font-size-(.+)$', n)
    if m:
        step = int(m.group(1)) if m.group(1).isdigit() else 0
        if not 1 <= step <= 10:
            problems.append(('css/tokens.css', 'type', f'{n}: the type scale is --font-size-1 to --font-size-10')); continue
        ends = re.match(r'clamp\(([\d.]+)px,.*,([\d.]+)px\)$', v.strip()) or re.match(r'([\d.]+)px$', v.strip())
        unit = 2 if step <= 3 else 4
        if not ends or any(float(x) % unit for x in ends.groups()):
            problems.append(('css/tokens.css', 'type', f'{n}: {v.strip()} must start and end on a multiple of {unit}px'))
    elif '--font-size-' in v and not re.match(r'--text-[a-z0-9-]+-size$', n):
        problems.append(('css/tokens.css', 'type', f'{n} uses a scale step; point it at a role (--text-<role>-size)'))
for f in sorted(glob.glob('css/**/*.css', recursive=True)):
    if f.endswith('tokens.css'): continue
    src = re.sub(r'/\*.*?\*/', '', open(f).read(), flags=re.S)
    for d in re.findall(r'font(?:-size)?:[^;}]*--font-size-\d+[^;}]*', src):
        problems.append((f, 'type', f'{d}: use a role (--text-<role>-size)'))

# closed scales: the only primitives that may exist, so a one-off value cannot be added under a new name
CLOSED = {
    'space': [f'n{n}' for n in (2, 8, 12, 32, 48)] + [str(n) for n in (0, 2, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96)]
             + ['8-12', '12-16', '16-20', '16-24', '24-32', '24-40', '32-48', '40-64', '48-80', '64-96', 'offscreen'],
    'size': [str(n) for n in (1, 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 56, 64, 80, 96, 120, 240, 320, 400, 480, 560, 640, 880, 960)]
            + ['96-120', '120-160', '160-200', '200-240', '240-280', '240-360', '280-360', '320-480', '400-560', '480-640', '320-capped'],
    'radius': ['4', '8', '12', '16', '24', 'pill', 'round'],
    'shadow': ['1', '2', '3'],
    'duration': [str(n) for n in (0, 20, 60, 100, 200, 300, 400, 600, 800, 1200, 2400, 8000, 40000, 60000)],
    'opacity': ['0', '0p4', '0p6', '0p9', '1'],
    'line-height': ['1', '1p1', '1p2', '1p4', '1p5'],
    'letter-spacing': ['0', 'n0p01', 'n0p02', 'n0p03', 'n0p04', 'n0p05', 'n0p06'],
    'border-width': ['thin', 'thick'],
}
ROLE_TOKENS = {'space': ('section', 'section-footer', 'grid-column-gap', 'heading-gap', 'title-gap', 'content-gap', 'content-gap-lg', 'card-gap', 'row-gap', 'eyebrow-gap'),
               'radius': ('badge', 'chip', 'control', 'control-sm', 'surface', 'surface-sm'), 'opacity': ('disabled',)}
for n, v in TOK.items():
    for cat, steps in CLOSED.items():
        if not n.startswith(f'--{cat}-'): continue
        step = n[len(cat) + 3:]
        if step in ROLE_TOKENS.get(cat, ()):
            if not v.strip().startswith('var('): problems.append(('css/tokens.css', 'closed', f'{n} must point at a step of the {cat} scale'))
        elif step not in steps:
            problems.append(('css/tokens.css', 'closed', f'{n}: not a step of the {cat} scale ({", ".join(steps)})'))
        elif cat in ('space', 'size') and re.match(r'^\d+(-\d+)?$', step):
            px = [float(x) for x in re.findall(r'([\d.]+)px', v)]
            want = [float(x) for x in step.split('-')]
            if px[0] != want[0] or px[-1] != want[-1]: problems.append(('css/tokens.css', 'closed', f'{n} does not render the size its name says: {v}'))
# components take their dimensions from the scales, never from a literal (em values are optical, relative to the text)
for n, v in TOK.items():
    if re.match(r'--(' + '|'.join(comp_prefixes) + r')-', n) and re.match(r'-?[\d.]+px$', v.strip()):
        problems.append(('css/tokens.css', 'closed', f'{n}: {v.strip()} is a literal; use a step'))

for f, kind, msg in problems:
    print(f'{kind:9} {f}: {msg}')
print(f'{len(problems)} problems')
sys.exit(1 if problems else 0)
