"""7.0: put every stylesheet in a cascade layer. Idempotent.

Order (lowest to highest priority), declared once at the top of tokens.css:
  tokens       custom properties
  base         reset, elements, focus, motion defaults
  composition  layout primitives: .container, .grid, .stack, .cluster, .row, .switcher, .flow, .section
  components   every block in css/components/
  pages        page compositions in css/pages/
  utilities    single-purpose helpers (.sr-only, text colour helpers)
A later layer always wins over an earlier one, whatever the specificity, so a page can place
a component and a utility can override both without specificity tricks or !important."""
import glob, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
ORDER = '@layer tokens, base, composition, components, pages, utilities;'
LAYER = {'css/tokens.css': 'tokens', 'css/base.css': 'base', 'css/fonts.css': 'base', 'css/motion.css': 'base', 'css/layout.css': 'composition',
         'css/composition.css': 'composition', 'css/utilities.css': 'utilities'}

def layer_of(f):
    if f in LAYER: return LAYER[f]
    if f.startswith('css/components/'): return 'components'
    if f.startswith('css/pages/'): return 'pages'
    raise SystemExit(f'no layer for {f}')

for f in sorted(glob.glob('css/**/*.css', recursive=True)):
    s = open(f).read()
    name = layer_of(f)
    if re.search(r'^@layer %s \{' % name, s, re.M):
        continue
    head = ''
    m = re.match(r'(\s*/\*.*?\*/\s*)', s, re.S)          # keep the file's header comment outside the block
    if m: head, s = m.group(1), s[m.end():]
    body = f'@layer {name} {{\n{s.rstrip()}\n}}\n'
    if f == 'css/tokens.css': body = ORDER + '\n' + body
    open(f, 'w').write(head + body)
    print(f'{name:12} {f}')
