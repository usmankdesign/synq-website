"""Rewrite css/tokens.css in canonical layered, grouped order and emit tokens/tokens.json
(W3C DTCG format). css/tokens.css is the source of truth; run this after any token change."""
import re, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
src = open('css/tokens.css').read()
D = {}
for m in re.finditer(r'(--[a-z0-9-]+)\s*:\s*((?:[^;"]|"[^"]*")+);', src): D.setdefault(m.group(1), m.group(2).strip())

COMPONENTS = ['audit', 'scene', 'tool', 'shift', 'choice-table', 'booking', 'insight-card', 'article', 'price', 'schedule', 'plan', 'offer', 'tab-switch', 'team-plan', 'agent', 'visual', 'deck-slide', 'auto-tabs', 'value-tabs', 'compare-table', 'step-tabs', 'check-mark', 'check-list', 'result-card', 'client-logo', 'clutch-stars', 'qa', 'prose', 'avatar', 'contact-card', 'service', 'icon-tile', 'motion-clip', 'review-strip', 'review-card', 'review-columns', 'quote-card', 'team-reel', 'team-list', 'team-card', 'collage', 'sync-wave', 'location', 'face-wall', 'point-list', 'art', 'process-step', 'statement', 'layer', 'row-list', 'stat-list', 'stat-card', 'line-list', 'button', 'tag', 'badge', 'toggle', 'status', 'card', 'field', 'choice', 'stat', 'quote', 'accordion', 'link', 'section-head',
              'topbar', 'header', 'nav', 'footer', 'hero-glow', 'hero', 'trust', 'cta', 'project-card', 'page-header', 'inline-media', 'comparison', 'dots']
SEM_RX = r'--(stack|cluster|row|switcher|flow|section-space|center)(-|$)|--(color-(text|bg|surface|border|accent|focus|link|icon|ornament|mask)|effect-|measure-|grid-|text-|space-(section|grid|eyebrow|heading|title|content|card)|radius-(control|chip|badge|surface)|elevation-|ring-|focus-ring-(width|color|offset)$|motion-|layout-|container-|z-)'
COMP_RX = r'--(' + '|'.join(re.escape(c) for c in COMPONENTS) + r')-'
def layer(n):
    if re.match(COMP_RX, n): return 'component'
    if re.match(SEM_RX, n): return 'semantic'
    return 'primitive'
GROUPS = {
 'primitive': [('Font family', '--font-family-'), ('Colour: base', '--color-(black|white)$'), ('Colour: gray scale (1 page, 3 Mist, 12 text)', '--color-gray-\\d'), ('Colour: gray alpha (renders the gray scale on white)', '--color-gray-a'),
   ('Colour: yellow scale (9 Bright Yellow, 12 Dark Gold)', '--color-yellow-\\d'), ('Colour: yellow alpha', '--color-yellow-a'), ('Colour: red scale (feedback; 11 error red)', '--color-red-\\d'), ('Colour: red alpha', '--color-red-a'),
   ('Colour: gold black', '--color-gold-black'), ('Colour: flame, in place of the yellow on single tool pages (near-black text)', '--color-flame'), ('Colour: soft colors of the extended palette, each with a light tint (black text)', '--color-(peach|rose|lavender|sky|mint)'), ('Colour: deep gradients of the extended palette, from, to and turn (white text)', '--color-deep-'),
   ('Colour: platforms (the color of a logo, only in the pictures of that platform)', '--color-platform-'),
   ('Colour: black overlays (5 to 95%)', '--color-black-a'), ('Colour: white overlays (5 to 95%)', '--color-white-a'), ('Font size: text 1 to 3 in 2px steps, headings 4 to 10 on a 4px grid', '--font-size-'), ('Font weight', '--font-weight-'),
   ('Line height', '--line-height-'), ('Letter spacing (em)', '--letter-spacing-'), ('Space: 14 steps on a 4px grid, and 10 fluid pairs between two steps (320 -> 1440px)', '--space-'),
   ('Size: controls and icons to 120px, layout from 240px in steps of 80', '--size-'), ('Radius', '--radius-'), ('Border width', '--border-width-'),
   ('Focus and underline offsets', '--(focus-ring|underline)-offset'), ('Shadow: 3 levels', '--shadow-'), ('Opacity', '--opacity-'), ('Duration', '--duration-'), ('Easing', '--ease-')],
 'semantic': [('Colour: text', '--color-text-'), ('Colour: links', '--color-link'), ('Colour: surfaces', '--color-(surface|bg)-'), ('Colour: borders', '--color-border-'),
   ('Colour: icons, ornaments and masks', '--color-(icon|ornament|mask)'), ('Colour: accent and focus', '--color-(accent|focus)'), ('Effects: masks, scrims, textures', '--effect-'), ('Typography roles: size, line height, tracking, weight', '--text-'), ('Layout: page, containers, measures, grid', '--(layout|container|measure|grid)-'), ('Composition: stack, cluster, row, switcher, flow, section', '--(stack|cluster|row|switcher|flow|section-space|center)(-|$)'),
   ('Rhythm', '--space-'), ('Radius roles', '--radius-'), ('Elevation and rings', '--(elevation|ring)-'), ('Focus', '--focus-ring-'), ('Motion', '--motion-'), ('Layering', '--z-')],
 'component': [(c.replace('-', ' ').capitalize(), f'--{c}-') for c in COMPONENTS],
}
def num(n): return [float(x.replace('p', '.').replace('n', '-')) for x in re.findall(r'n?\d+(?:p\d+)?', n)]
def sk(n): return (re.sub(r'n?\d+(?:p\d+)?', '#', n), num(n), n)
out = ['/* =========================================================================',
       ' * Synq design tokens  ·  source of truth for every design value on the site',
       ' * Layers:  1 primitives (raw scales)  ->  2 semantic (intent)  ->  3 component',
       ' * Rule: components use component tokens, pages use semantic tokens; reach for',
       ' * a primitive only when no role describes the intent. Never hardcode a value.',
       ' * Docs: design-system/foundations/tokens.md   JSON: tokens/tokens.json',
       ' * ========================================================================= */', ':root{', '  color-scheme:light;']
used = set()
for i, lay in enumerate(['primitive', 'semantic', 'component'], 1):
    out.append(f'\n  /* ======== {i}. {lay.upper()} ======== */')
    for title, rx in GROUPS[lay]:
        names = sorted([n for n in D if n not in used and layer(n) == lay and re.match(rx, n)], key=sk)
        if not names: continue
        out.append(f'\n  /* {title} */')
        for n in names: used.add(n); out.append(f'  {n}:{D[n]};')
rest = [n for n in D if n not in used]
assert not rest, rest
out.append('}')
open('css/tokens.css', 'w').write('\n'.join(out) + '\n')

def ttype(n):
    if n.startswith('--effect-'): return 'gradient'
    if n.startswith('--grid-') or n.endswith('-columns'): return 'string'
    if n.startswith(('--color', '--link')): return 'color'
    if n.startswith('--font-family'): return 'fontFamily'
    if 'weight' in n: return 'fontWeight'
    if n.startswith(('--duration', '--motion')) and 'ease' not in n: return 'duration'
    if 'ease' in n: return 'cubicBezier'
    if n.startswith(('--shadow', '--elevation', '--ring')): return 'shadow'
    if n.startswith(('--opacity', '--z-')) or 'line-height' in n: return 'number'
    return 'dimension'
def ref(v): return re.sub(r'var\(--([a-z0-9-]+)\)', lambda m: '{' + m.group(1) + '}', v)
J = {'$description': 'Synq design tokens, generated from css/tokens.css by tools/format_tokens.py. Values are CSS strings; references use {token-name}.',
     'primitive': {}, 'semantic': {}, 'component': {}}
for n, v in D.items(): J[layer(n)][n[2:]] = {'$value': ref(v), '$type': ttype(n)}
os.makedirs('tokens', exist_ok=True); json.dump(J, open('tokens/tokens.json', 'w'), indent=2)
print({k: len(v) for k, v in J.items() if isinstance(v, dict)})
