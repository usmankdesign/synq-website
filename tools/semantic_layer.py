"""Design system 3.0: expand the semantic layer and route page CSS through it.

Adds colour roles for dark surfaces, hover and disabled states, accent tints and links;
radius, elevation, motion and focus roles; and the typography role set (size, line height,
tracking, weight per role). Then rewrites primitive colour and duration references in
css/ to the matching role, by property context. Re-run safe."""
import re, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
TOK = 'css/tokens.css'
t = open(TOK).read()
defined = set(re.findall(r'(--[a-z0-9-]+):', t))

COLOR = {
    '--color-text-disabled': 'var(--color-black-a320)',
    '--color-text-inverse-secondary': 'var(--color-white-a700)',
    '--color-text-inverse-tertiary': 'var(--color-white-a450)',
    '--color-text-on-accent': 'var(--color-black)',
    '--color-text-accent-strong': 'var(--color-gold-900)',
    '--color-link': 'var(--color-text-primary)',
    '--color-link-hover': 'var(--color-accent-strong)',
    '--color-link-inverse-hover': 'var(--color-accent)',
    '--color-surface-muted-hover': 'var(--color-gray-100)',
    '--color-surface-inverse-raised': 'var(--color-white-a070)',
    '--color-surface-overlay': 'var(--color-white-a780)',
    '--color-accent-soft': 'var(--color-yellow-300-a550)',
    '--color-border-subtle': 'var(--color-black-a060)',
    '--color-border-hover': 'var(--color-black-a300)',
    '--color-border-inverse-subtle': 'var(--color-white-a140)',
    '--color-border-inverse-default': 'var(--color-white-a200)',
}
OTHER = {
    # radius roles
    '--radius-control': 'var(--radius-18)',
    '--radius-control-sm': 'var(--radius-14)',
    '--radius-chip': 'var(--radius-12)',
    '--radius-badge': 'var(--radius-8)',
    '--radius-surface': 'var(--radius-card)',
    '--radius-surface-sm': 'var(--radius-18)',
    # elevation roles
    '--elevation-hairline': 'var(--shadow-elevation-1)',
    '--elevation-raised': 'var(--shadow-elevation-2)',
    '--elevation-overlay': 'var(--shadow-elevation-5)',
    '--elevation-float': 'var(--shadow-elevation-3)',
    '--ring-control': 'var(--shadow-ring-3)',
    '--ring-control-active': 'var(--shadow-ring-5)',
    # focus
    '--focus-ring-width': 'var(--border-width-thick)',
    '--focus-ring-color': 'var(--color-focus-ring)',
    '--focus-ring-offset': 'var(--focus-ring-offset-3)',
    # motion roles
    '--motion-fast': 'var(--duration-200)',
    '--motion-base': 'var(--duration-300)',
    '--motion-moderate': 'var(--duration-400)',
    '--motion-slow': 'var(--duration-500)',
    '--motion-slower': 'var(--duration-800)',
    '--motion-entrance': 'var(--duration-1200)',
    '--motion-ease': 'var(--ease-standard)',
    '--motion-ease-in-out': 'var(--ease-custom-0)',
}
# typography roles: size, line height, tracking, weight
TYPE = [
    ('display-xl', 35, '0p92', 'n0p06', 'regular', 'Footer and CTA wordmark scale; one per page at most'),
    ('display', 34, '0p92', 'n0p06', 'regular', 'Homepage hero headline'),
    ('display-sm', 33, '0p96', 'n0p06', 'regular', 'Large statement headlines on dark sections'),
    ('heading-1', 29, '1', 'n0p05', 'regular', 'Page h1 on inner pages'),
    ('heading-2', 25, '1', 'n0p05', 'regular', 'Section headings (.h2)'),
    ('heading-3', 18, '1', 'n0p04', 'regular', 'Sub-section headings, statement copy'),
    ('heading-4', 12, '1p1', 'n0p03', 'regular', 'Card and block titles'),
    ('heading-5', 9, '1p1', 'n0p03', 'regular', 'Small card titles'),
    ('lead', 7, '1p45', 'n0p02', 'regular', 'Intro paragraphs under headings'),
    ('body-lg', 6, '1p55', 'n0p01', 'regular', 'Long-form reading'),
    ('body', 'body', '1p55', 'n0p01', 'regular', 'Default paragraph text'),
    ('body-sm', 3, '1p45', 'n0p01', 'regular', 'Card descriptions, secondary copy'),
    ('label', 2, '1p35', 'n0p01', 'regular', 'Eyebrows, nav, form labels, buttons in dense UI'),
    ('caption', 2, '1p35', 'n0p01', 'regular', 'Meta lines, footnotes'),
    ('micro', 1, '1p35', '0', 'regular', 'Tags, badges, legal'),
]
for role, step, lh, ls, w, _ in TYPE:
    OTHER[f'--text-{role}-size'] = f'var(--font-size-{step})'
    OTHER[f'--text-{role}-line-height'] = f'var(--line-height-{lh})'
    OTHER[f'--text-{role}-letter-spacing'] = f'var(--letter-spacing-{ls})'
    OTHER[f'--text-{role}-weight'] = f'var(--font-weight-{w})'
# ensure primitives referenced by the new roles exist
need = {'--color-black-a320': 'rgba(0,0,0,.32)', '--color-white-a700': 'rgba(255,255,255,.7)', '--color-white-a450': 'rgba(255,255,255,.45)',
        '--color-white-a070': 'rgba(255,255,255,.07)', '--color-white-a140': 'rgba(255,255,255,.14)', '--color-white-a200': 'rgba(255,255,255,.2)',
        '--color-black-a300': 'rgba(0,0,0,.3)', '--color-black-a060': 'rgba(0,0,0,.06)', '--color-gray-100': '#eeeeee',
        '--color-yellow-300-a550': 'rgba(255,235,105,.55)', '--color-white-a780': 'rgba(255,255,255,.78)'}
add = {k: v for k, v in need.items() if k not in defined}
for k, v in list(COLOR.items()) + list(OTHER.items()):
    if k not in defined: add[k] = v
for lh in ['0p92', '0p96', '1', '1p1', '1p35', '1p45', '1p55']:
    if f'--line-height-{lh}' not in defined: add[f'--line-height-{lh}'] = lh.replace('p', '.')
for ls in ['n0p06', 'n0p05', 'n0p04', 'n0p03', 'n0p02', 'n0p01']:
    if f'--letter-spacing-{ls}' not in defined: add[f'--letter-spacing-{ls}'] = '-' + ls[1:].replace('p', '.') + 'em'
if '--letter-spacing-0' not in defined: add['--letter-spacing-0'] = '0'
# the old one-off type roles become aliases of the role set
t = t.replace('  color-scheme:light;', '  color-scheme:light;' + ''.join(f'\n  {k}:{v};' for k, v in add.items()), 1)
open(TOK, 'w').write(t)

# ---------------------------------------------------------------- rewrite usages by context
def a(n): return int(n)
def role(prop, tok):
    m = re.match(r'--color-(white|black)-a(\d+)$', tok)
    if m:
        hue, al = m.group(1), a(m.group(2))
        if prop == 'color':
            if hue == 'white' and 600 <= al <= 850: return '--color-text-inverse-secondary'
            if hue == 'white' and 380 <= al <= 550: return '--color-text-inverse-tertiary'
            if hue == 'black' and al == 320: return '--color-text-disabled'
            if hue == 'black' and 420 <= al <= 500: return '--color-text-tertiary'
        if prop.startswith('border') and not prop.endswith('radius'):
            if hue == 'white' and 100 <= al <= 160: return '--color-border-inverse-subtle'
            if hue == 'white' and 200 <= al <= 240: return '--color-border-inverse-default'
            if hue == 'black' and al == 300: return '--color-border-hover'
            if hue == 'black' and al in (120, 160): return '--color-border-default'
        if prop in ('background', 'background-color'):
            if hue == 'white' and 50 <= al <= 100: return '--color-surface-inverse-raised'
    if prop in ('background', 'background-color'):
        if tok in ('--color-gray-100', '--color-gray-150'): return '--color-surface-muted-hover'
        if tok == '--color-yellow-300-a550': return '--color-accent-soft'
    if prop == 'color' and tok == '--color-accent-strong': return '--color-text-accent-strong'
    if prop == 'border-color' and tok == '--color-red-600': return '--color-text-danger'
    return None
MOTION = {'--duration-200': '--motion-fast', '--duration-300': '--motion-base', '--duration-400': '--motion-moderate',
          '--duration-500': '--motion-slow', '--duration-800': '--motion-slower', '--duration-1200': '--motion-entrance',
          '--ease-standard': '--motion-ease'}
n = 0
for f in glob.glob('css/**/*.css', recursive=True):
    if f.endswith('tokens.css'): continue
    s = open(f).read()
    def decl(m):
        global n
        prop, val = m.group(1), m.group(2)
        def sub(mm):
            global n
            tok = mm.group(1)
            r = role(prop, tok) if prop == 'color' or prop.startswith(('border', 'background')) else None
            if not r and (prop.startswith('transition') or prop.startswith('animation')): r = MOTION.get(tok)
            if r: n += 1; return f'var({r})'
            return mm.group(0)
        return prop + ':' + re.sub(r'var\((--[a-z0-9-]+)\)', sub, val)
    s2 = re.sub(r'(?<=[{;])\s*([a-z-]+)\s*:([^;{}]*)', decl, s)
    open(f, 'w').write(s2)
print('semantic tokens added:', len([k for k in add if not k.startswith(('--color-white', '--color-black', '--color-gray', '--color-yellow', '--line-height', '--letter-spacing'))]), '| references rerouted:', n)
