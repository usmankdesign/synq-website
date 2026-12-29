"""8.0: colour as complete 12-step scales, the structure Radix Colors and Vercel's Geist use.

Every scale has the same 12 steps, and each step has a job (design-system/foundations/color.md):
   1     page background            7   UI borders, strong ornament
   2     subtle background (panels) 8   strong borders, hover borders, disabled text
   3     UI element background      9   solid colour (the brand accent sits here)
   4     hovered element            10  hovered solid; for gray, meta text
   5     selected / pressed element 11  low-contrast text
   6     subtle borders, dividers   12  high-contrast text
Each solid scale has an alpha twin (-a1 ... -a12) that renders the same colour on white, for use on
panels and images. black-a and white-a are overlay scales with fixed opacities (5 to 95%), for
scrims, shadows and everything on black, as in Radix.

Brand anchors stay exact: gray-1 white, gray-2 Mist #F4F4F4, gray-12 black, yellow-9 Bright Yellow
#FFEB69, yellow-12 Dark Gold #3A341C, red-11 the error red #c4321e. Red follows the Radix red scale
around that anchor. Run once, then prune_tokens.py, format_tokens.py, foundation_docs.py,
token_reference.py."""
import re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

def hx(c): return '#%02x%02x%02x' % tuple(round(v) for v in c)
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def mix(c, a): return tuple(255 - (255 - v) * a for v in c)          # c at opacity a over white
def num(a): return ('%.3f' % a).rstrip('0').rstrip('.').replace('0.', '.', 1) if a < 1 else '1'

def alpha_twin(target):
    """The most transparent colour that renders `target` over white (how Radix makes -a scales)."""
    t = rgb(target)
    a = max((255 - v) / 255 for v in t)
    if a == 0: return 'rgba(0,0,0,0)'
    c = tuple(max(0, min(255, (v - 255 * (1 - a)) / a)) for v in t)
    return 'rgba(%d,%d,%d,%s)' % (*(round(v) for v in c), num(a))

# gray: black opacity per step; the solid scale is the same opacity rendered on white
GRAY_A = [0, .043, .06, .086, .103, .125, .22, .27, .45, .58, .68, 1]
GRAY = [hx(mix((0, 0, 0), a)) for a in GRAY_A]
GRAY[1] = '#F4F4F4'                                                   # Mist, exact
YELLOW_BASE, GOLD = (255, 235, 105), '#3A341C'
YELLOW_A = [.04, .1, .2, .35, .45, .6, .7, .85, 1]                    # steps 1-9 are tints of the brand yellow
YELLOW = [hx(mix(YELLOW_BASE, a)) for a in YELLOW_A] + ['#F5DC3D', '#7A6200', GOLD]
YELLOW[8] = '#FFEB69'
RED = ['#fffcfc', '#fff7f7', '#feebec', '#ffdbdc', '#ffcdce', '#fdbdbe', '#f4a9aa', '#eb8e90', '#e5484d', '#dc3e42', '#c4321e', '#641723']
OVERLAY = [.05, .1, .15, .2, .3, .4, .5, .6, .7, .8, .9, .95]

NEW = {}
for i in range(12):
    n = i + 1
    NEW[f'--color-gray-{n}'] = {0: 'var(--color-white)', 11: 'var(--color-black)'}.get(i, GRAY[i])
    NEW[f'--color-gray-a{n}'] = 'rgba(0,0,0,%s)' % num(GRAY_A[i]) if GRAY_A[i] else 'rgba(0,0,0,0)'
for i in range(12):
    n = i + 1
    NEW[f'--color-yellow-{n}'] = YELLOW[i]
    NEW[f'--color-yellow-a{n}'] = 'rgba(255,235,105,%s)' % num(YELLOW_A[i]) if i < 9 else alpha_twin(YELLOW[i])
for i in range(12):
    NEW[f'--color-red-{i + 1}'] = RED[i]
    NEW[f'--color-red-a{i + 1}'] = alpha_twin(RED[i])
for i in range(12):
    NEW[f'--color-black-a{i + 1}'] = 'rgba(0,0,0,%s)' % num(OVERLAY[i])
for i in range(12):
    NEW[f'--color-white-a{i + 1}'] = 'rgba(255,255,255,%s)' % num(OVERLAY[i])

ROLE = {  # semantic role -> scale step
    'text-primary': 'gray-12', 'text-secondary': 'gray-a11', 'text-tertiary': 'gray-a10', 'text-disabled': 'gray-a8',
    'text-inverse-secondary': 'white-a9', 'text-inverse-tertiary': 'white-a7',
    'text-accent-on-dark': 'yellow-9', 'text-accent-strong': 'yellow-12', 'text-code-string': 'yellow-a7', 'text-danger': 'red-11',
    'text-on-accent': 'gray-12', 'icon-primary': 'gray-12', 'focus-ring': 'gray-12', 'border-strong': 'gray-12', 'mask-opaque': 'black',
    'bg-page': 'gray-1', 'surface-raised': 'gray-1', 'surface-muted': 'gray-2', 'surface-hover-subtle': 'gray-a2',
    'surface-disabled': 'gray-a3', 'surface-muted-hover': 'gray-4', 'surface-muted-strong': 'gray-5', 'surface-placeholder': 'gray-4',
    'surface-glass': 'white-a3', 'surface-inverse-raised': 'white-a2', 'surface-media': 'black-a12', 'surface-translucent-hover': 'white-a10',
    'border-default': 'gray-a6', 'border-subtle': 'gray-a3', 'border-hover': 'gray-a8',
    'border-inverse-default': 'white-a3', 'border-inverse-strong': 'white-a6',
    'ornament': 'gray-a6', 'ornament-strong': 'gray-a7', 'ornament-separator': 'gray-a8', 'ornament-inverse': 'white-a6',
    'accent': 'yellow-9', 'accent-soft': 'yellow-a6', 'accent-strong': 'yellow-12',
}
# old primitive -> new, for references outside the roles above (component tokens, shadows, effects)
UI = {'ink-975': 'gray-a2', 'ink-950': 'gray-a3', 'ink-900': 'gray-a6', 'ink-800': 'gray-a7', 'ink-750': 'gray-a8',
      'ink-450': 'gray-a10', 'ink-350': 'gray-a11', 'ink-100': 'black-a11', 'mist': 'gray-2', 'gray-925': 'gray-4', 'gray-050': 'black-a12',
      'chalk-075': 'white-a2', 'chalk-150': 'white-a3', 'chalk-400': 'white-a6', 'chalk-550': 'white-a7', 'chalk-750': 'white-a9',
      'glass-80': 'white-a10', 'glass-90': 'white-a11', 'yellow-a20': 'yellow-a3', 'yellow-a60': 'yellow-a6', 'yellow-a70': 'yellow-a7',
      'yellow-300': 'yellow-9', 'gold-900': 'yellow-12', 'red-600': 'red-11'}
OVER = dict(UI, **{'ink-975': 'black-a1', 'ink-950': 'black-a1', 'ink-900': 'black-a2', 'ink-800': 'black-a4', 'ink-750': 'black-a5',
                   'ink-450': 'black-a8', 'ink-350': 'black-a9'})                  # shadows, scrims and gradients use overlays
OLD = set(UI)

def sub(val, table):
    return re.sub(r'--color-([a-z0-9-]+)', lambda m: '--color-' + table.get(m.group(1), m.group(1)), val)

if __name__ == '__main__':
    t = open('css/tokens.css').read()
    for o in OLD:
        t = re.sub(r'\n\s*--color-%s:[^;]+;' % re.escape(o), '', t)
    def fix(m):
        name, val = m.group(1), m.group(2)
        role = name[len('--color-'):] if name.startswith('--color-') else None
        if role in ROLE: return f'{name}:var(--color-{ROLE[role]});'
        overlay = name.startswith(('--shadow', '--effect')) or 'gradient' in val or 'shadow' in name
        return f'{name}:{sub(val, OVER if overlay else UI)};'
    t = re.sub(r'(--[a-z0-9-]+):([^;]+);', fix, t)
    block = ''.join(f'\n  {k}:{v};' for k, v in NEW.items())
    t = re.sub(r'(\n\s*--color-white:[^;]+;)', lambda m: m.group(1) + block, t, count=1)
    open('css/tokens.css', 'w').write(t)
    left = re.findall(r'--color-(ink|chalk|glass|mist|gold-900|yellow-300|red-600|gray-925|gray-050)\b', t)
    print('scales written;', len(NEW), 'steps; old names left:', len(left))
    for k in ('gray', 'yellow', 'red'):
        print(k, [NEW[f'--color-{k}-{i}'] for i in range(1, 13)])
