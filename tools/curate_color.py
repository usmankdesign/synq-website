"""6.0: curate the colour palette. Every primitive step gets one job; near-duplicates merge.

Tints (transparent black, white and yellow) sit on short scales whose neighbours are clearly
different: roughly doubling at the light end (3, 6, 12, 20, 30%), then steps of 15 points or
more (55, 70, 90%). Each step has a job; see design-system/foundations/color.md.
Opaque greys: Mist, one step darker (hovers and image placeholders), near-black (media).
Roles that ended up with the same value and the same intent merge; unused roles go.
Run once; then prune_tokens.py, format_tokens.py, foundation_docs.py, token_reference.py."""
import re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

# old primitive -> new primitive (None: the CSS keyword `transparent`)
PRIM = {
    'black-a000': None, 'black-a025': 'black-a030', 'black-a050': 'black-a060', 'black-a100': 'black-a120',
    'black-a150': 'black-a120', 'black-a250': 'black-a200', 'black-a450': 'black-a550', 'black-a500': 'black-a550',
    'black-a600': 'black-a550',
    'white-a200': 'white-a150', 'white-a400': 'white-a350', 'white-a600': 'white-a800',
    'yellow-300-a000': None, 'yellow-300-a600': 'yellow-300-a550',
    'gray-200': 'gray-100', 'gray-975': 'gray-950',
}
NEW_VALUES = {
    '--color-black-a030': 'rgba(0,0,0,.03)', '--color-black-a060': 'rgba(0,0,0,.06)',
    '--color-gray-100': '#ebebeb',
}
# old role -> surviving role (same value, same intent)
ROLES = {
    'ornament-subtle': 'ornament', 'surface-glass-strong': 'surface-glass', 'surface-code': 'surface-media',
    'border-inverse-subtle': 'border-inverse-default',
}
REMOVE = ['--color-surface-overlay']   # unused: the header uses its own --header-bg

def ref(name): return re.compile(r'var\(--color-%s\)' % re.escape(name))
def rewrite(s):
    for old, new in PRIM.items():
        s = ref(old).sub('transparent' if new is None else f'var(--color-{new})', s)
    for old, new in ROLES.items():
        s = ref(old).sub(f'var(--color-{new})', s)
    return s

t = open('css/tokens.css').read()
# drop definitions of merged primitives and roles, and the removed roles
for old in list(PRIM) + [f'{o}' for o in ROLES]:
    t = re.sub(r'\n\s*--color-%s:[^;]+;' % re.escape(old), '', t)
for r in REMOVE:
    t = re.sub(r'\n\s*%s:[^;]+;' % re.escape(r), '', t)
t = rewrite(t)
for name, val in NEW_VALUES.items():
    if re.search(r'%s:' % re.escape(name), t):
        t = re.sub(r'(%s:)[^;]+;' % re.escape(name), r'\g<1>' + val + ';', t)
    else:
        t = t.replace('  --color-black-a120:', f'  {name}:{val};\n  --color-black-a120:', 1)
open('css/tokens.css', 'w').write(t)

for f in glob.glob('css/**/*.css', recursive=True) + glob.glob('templates/*.css'):
    if f.endswith('tokens.css'): continue
    s = open(f).read(); n = rewrite(s)
    if n != s: open(f, 'w').write(n); print('roles merged in', f)

left = [k for k in list(PRIM) + list(ROLES) if re.search(r'--color-%s(?![\w-])' % re.escape(k), ''.join(open(f).read() for f in glob.glob('css/**/*.css', recursive=True)))]
print('left over:', left or 'none')
