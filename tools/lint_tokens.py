"""Design system lint. Run before every commit; exits 1 on any violation.

Checks every stylesheet in css/ except tokens.css:
  1. literal  - no literal colour, size, space, radius, shadow, duration or easing.
                Allowed: 0, %, fr, unitless numbers, angles (deg/turn: icon geometry),
                aspect ratios, and values inside @keyframes percent selectors.
  2. palette  - no raw palette colour (--color-black, --color-gray-200, --color-white-a400 ...):
                pages and components use roles (--color-text-*, --color-surface-* ...).
  3. undefined- every var(--x) is defined in tokens.css (or set locally in the same file).
  4. tier     - media queries use only the 9 width tiers (max-width) or tier+1 (min-width).
  5. layer    - component tokens reference semantic or primitive tokens, never another
                component's tokens.
usage: python3 tools/lint_tokens.py
"""
import re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

TIERS = [1360, 1200, 1080, 1000, 900, 760, 620, 480, 360]
PALETTE = re.compile(r'var\(--color-(black|white|gray|yellow|gold|red)[a-z0-9-]*\)')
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

for f, kind, msg in problems:
    print(f'{kind:9} {f}: {msg}')
print(f'{len(problems)} problems')
sys.exit(1 if problems else 0)
