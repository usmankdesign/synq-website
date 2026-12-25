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
usage: python3 tools/lint_tokens.py
"""
import re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

TIERS = [1360, 1200, 1080, 1000, 900, 760, 620, 480, 360]
PALETTE = re.compile(r'var\(--color-(black|white|ink|chalk|mist|gray|glass|yellow|gold|red)(-[a-z0-9-]*)?\)')
LITERAL = re.compile(r'(?<![\w.#-])(-?\d*\.?\d+)(px|rem|em|ms|s|vw|vh|svh|dvh|ch)\b|#[0-9a-fA-F]{3,8}\b|rgba?\(|cubic-bezier\(')

tok = open('css/tokens.css').read()
defined = set(re.findall(r'(--[a-z0-9-]+)\s*:', tok))
# runtime properties set from markup (style="--i:2") or scripts (setProperty('--p', ...))
runtime = ''.join(open(x).read() for x in glob.glob('src/**/*.astro', recursive=True) + glob.glob('templates/*') + glob.glob('js/**/*.js', recursive=True))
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

# tone grid
def _lin(c):
    c /= 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def _tone(v):
    y = _lin(v); return 116 * y ** (1 / 3) - 16 if y > .008856 else 903.3 * y
for name, kind, num, val in re.findall(r'(--color-(ink|chalk|gray)-(\d{3})):\s*([^;]+);', tok):
    target = int(num) / 10
    on_grid = (target % 5 == 0) or ((target > 90 or target < 10) and (target * 2) % 5 == 0)
    if not on_grid:
        problems.append(('css/tokens.css', 'tone', f'{name}: tone {target:g} is off the grid (multiples of 5; 2.5 above 90 and below 10)'))
    m = re.match(r'rgba\((\d+),(\d+),(\d+),([\d.]+)\)', val.replace(' ', ''))
    if kind == 'gray':
        v = int(val.strip()[1:3], 16)
    elif m:
        a = float(m.group(4)); v = 255 * (1 - a) if kind == 'ink' else 255 * a
    else:
        problems.append(('css/tokens.css', 'tone', f'{name}: {val} is not a grey')); continue
    if abs(_tone(v) - target) > .6:
        problems.append(('css/tokens.css', 'tone', f'{name} renders tone {_tone(v):.1f}, not {target:g}'))
for name, val in re.findall(r'(--color-(?:glass|yellow-a)\d+):\s*rgba\([^)]*,([\d.]+)\)', tok):
    if round(float(val) * 100) % 10:
        problems.append(('css/tokens.css', 'tone', f'{name}: opacity {val} is off the 10% grid'))
stray = [n for n in re.findall(r'(--color-(?:black|white)-a\d+):', tok)]
for n in stray: problems.append(('css/tokens.css', 'tone', f'{n}: use an ink- or chalk- tone instead'))

for f, kind, msg in problems:
    print(f'{kind:9} {f}: {msg}')
print(f'{len(problems)} problems')
sys.exit(1 if problems else 0)
