"""Export css/tokens.css as W3C Design Tokens (DTCG format, design-tokens.org): tokens/synq.tokens.json.

Tools such as Figma variables importers, Tokens Studio and Style Dictionary read this file. Structure:
  color.gray.1 ... color.gray.12, color.gray.a1 ..., color.text.secondary (aliases: "{color.gray.a11}"),
  space.24-32, font-size.12, radius.surface, duration.300, button.height ...
Every token keeps its layer in $extensions["design.synq"].layer (primitive, semantic, component) and the exact
CSS in .css. Fluid values (clamp) and composite CSS values are not DTCG types, so they keep $type "dimension" or
none with the CSS string as $value. The export fails if any alias does not resolve.
CSS stays the source of truth: the site, the lint and the Claude design system read it directly."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
css = open(os.path.join(ROOT, 'css/tokens.css')).read()
D = dict(re.findall(r'^\s*(--[a-z0-9-]+):([^;]+);', css, re.M))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
LAYER = {}
section = 'primitive'
for line in css.splitlines():
    m = re.search(r'=+ \d\. (PRIMITIVE|SEMANTIC|COMPONENT)', line)
    if m: section = m.group(1).lower()
    t = re.match(r'\s*(--[a-z0-9-]+):', line)
    if t: LAYER[t.group(1)] = section

def path(name):
    n = name[2:]
    m = re.match(r'color-(gray|yellow|red|orange|blue|pink|black|white)-(a?\d+)$', n)
    if m: return ['color', m.group(1), m.group(2)]
    for cat in ('font-family', 'font-size', 'font-weight', 'line-height', 'letter-spacing', 'border-width', 'z'):
        if n.startswith(cat + '-'): return [cat, n[len(cat) + 1:]]
    head, _, rest = n.partition('-')
    return [head, rest or head]

def kind(name, v):
    v = v.strip()
    if name.startswith('--color-') and (v.startswith('#') or v.startswith('rgb')): return 'color'
    if name.startswith('--font-family'): return 'fontFamily'
    if name.startswith('--font-weight'): return 'fontWeight'
    if name.startswith('--duration'): return 'duration'
    if name.startswith(('--ease', '--motion-ease')) and v.startswith('cubic-bezier'): return 'cubicBezier'
    if re.fullmatch(r'-?[\d.]+(px|rem|em)', v) or v.startswith('clamp('): return 'dimension'
    if re.fullmatch(r'-?[\d.]+', v): return 'number'
    return None

def value(name, v, t):
    v = v.strip()
    m = re.fullmatch(r'var\((--[a-z0-9-]+)\)', v)
    if m: return '{' + '.'.join(path(m.group(1))) + '}'
    if t == 'fontFamily': return [x.strip().strip('"') for x in v.split(',')]
    if t == 'fontWeight' or t == 'number': return float(v) if '.' in v else int(v)
    if t == 'duration' and re.fullmatch(r'[\d.]+m?s', v): return {'value': float(re.sub(r'm?s', '', v)), 'unit': 'ms' if v.endswith('ms') else 's'}
    if t == 'cubicBezier': return [float(x) for x in re.findall(r'-?[\d.]+', v)]
    if t == 'dimension' and re.fullmatch(r'-?[\d.]+(px|rem)', v): return {'value': float(re.match(r'-?[\d.]+', v).group(0)), 'unit': re.search(r'px|rem', v).group(0)}
    return v

tree = {'$description': 'Synq design tokens, exported from css/tokens.css by tools/dtcg.py. Do not edit by hand.'}
for name, v in D.items():
    m = re.fullmatch(r'var\((--[a-z0-9-]+)\)', v.strip())
    t = kind(m.group(1) if m else name, D.get(m.group(1), v) if m else v)
    node = tree
    for seg in path(name)[:-1]: node = node.setdefault(seg, {})
    tok = {'$value': value(name, v, t)}
    if t: tok['$type'] = t
    tok['$extensions'] = {'design.synq': {'layer': LAYER.get(name, 'primitive'), 'css': v.strip(), 'name': name}}
    node[path(name)[-1]] = tok

def get(p):
    node = tree
    for seg in p.split('.'):
        if not isinstance(node, dict) or seg not in node: return None
        node = node[seg]
    return node
bad = []
def walk(n, at=''):
    for k, v in n.items():
        if k.startswith('$'): continue
        if '$value' in v:
            val = v['$value']
            if isinstance(val, str) and re.fullmatch(r'\{[^}]+\}', val) and get(val[1:-1]) is None: bad.append(f'{at}{k} -> {val}')
        else: walk(v, f'{at}{k}.')
walk(tree)
if bad: sys.exit('unresolved aliases:\n' + '\n'.join(bad[:20]))
os.makedirs(os.path.join(ROOT, 'tokens'), exist_ok=True)
out = os.path.join(ROOT, 'tokens/synq.tokens.json')
json.dump(tree, open(out, 'w'), indent=1, ensure_ascii=False)
print(f'{out}: {len(D)} tokens, all aliases resolve')
