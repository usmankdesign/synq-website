"""Build the Claude design-system artifact's tokens.json, tokens.css and components/bundle.css
from css/tokens.css and the component stylesheets. Output: <out>/project/...  usage: gen_tokens.py <out>"""
import re, os, sys, json, glob
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../..'
OUT = os.path.abspath(sys.argv[1]) + '/project'
os.makedirs(OUT + '/components', exist_ok=True)
T = open(ROOT + '/css/tokens.css').read()
D = {}
for m in re.finditer(r'(--[a-z0-9-]+)\s*:\s*((?:[^;"]|"[^"]*")+);', T): D.setdefault(m.group(1)[2:], m.group(2).strip())

def resolve(v, depth=0):
    return re.sub(r'var\(--([a-z0-9-]+)\)', lambda m: resolve(D[m.group(1)], depth + 1), v) if depth < 20 else v
def split_args(s):
    out, d, cur = [], 0, ''
    for ch in s:
        if ch == '(': d += 1
        if ch == ')': d -= 1
        if ch == ',' and d == 0: out.append(cur); cur = ''
        else: cur += ch
    return out + [cur]
def ev(v, w):
    v = resolve(v).strip()
    m = re.match(r'(clamp|min|max)\((.*)\)$', v)
    if m:
        a = [ev(p, w) for p in split_args(m.group(2))]
        return max(a[0], min(a[1], a[2])) if m.group(1) == 'clamp' else (min(a) if m.group(1) == 'min' else max(a))
    v = v.replace('calc(', '(')
    v = re.sub(r'(-?[\d.]+)px', r'(\1)', v); v = re.sub(r'(-?[\d.]+)vw', lambda m: f'({float(m.group(1)) * w / 100})', v)
    return float(eval(v))
def px(x): return ('%g' % round(x, 2)) + 'px'

# ------------------------------------------------------------------ colour
NOTES = {
 'color-black': 'Pure black. Text, the footer, the top bar and primary buttons.',
 'color-white': 'Pure white. The page, raised cards on Mist, text on black.',
 'color-gray-3': 'Mist, gray step 3. The one grey panel colour: cards, accordions, section bands.',
 'color-orange-9': 'Signal Orange, orange step 9 (solid). The accent: status dots, highlights on black, the active marker. Never a large fill behind body text.',
 'color-orange-12': 'Dark Ember, orange step 12 (high-contrast text). Hover of black buttons and of text links; text on orange.',
 'color-red-11': 'Error red, red step 11 (low-contrast text). Form errors only.',
 'color-text-primary': 'Body copy and headings on color-bg-page, color-surface-muted and color-surface-raised (21:1 on white).',
 'color-text-secondary': 'Supporting copy and ledes on white and Mist (black at 70%, about 7:1 on white).',
 'color-text-tertiary': 'Meta lines, captions, counts and labels on white and Mist (black at 55%, 4.7:1: passes WCAG AA).',
 'color-text-disabled': 'The grey second line of two-line headlines ("Run it yourself, with AI.") and disabled controls (black at 30%). An accepted contrast exception: decorative continuation of large text.',
 'color-text-inverse': 'Text on color-surface-inverse (the footer, the top bar, dark cards).',
 'color-text-inverse-secondary': 'Supporting copy on black (white at 70%).',
 'color-text-inverse-tertiary': 'Meta and labels on black (white at 50%, 5.3:1).',
 'color-text-accent-on-dark': 'Orange highlight words inside dark-section headlines and stats.',
 'color-text-on-accent': 'Text on a orange fill (badges, accent tags): black.',
 'color-text-accent-strong': 'Dark Ember text on a soft-orange tag.',
 'color-text-danger': 'Error messages and invalid field borders.',
 'color-link': 'Resting colour of .link, the one text link.',
 'color-link-hover': 'Hover colour of text links on light surfaces: the same Dark Ember as the black button hover.',
 'color-link-inverse-hover': 'Hover colour of text links on black: orange.',
 'color-bg-page': 'The page background.',
 'color-surface-muted': 'Mist panels and cards on white sections.',
 'color-surface-muted-hover': 'Hover of a Mist panel (accordion items, the booking pill).',
 'color-surface-muted-strong': 'Header bar on a Mist table.',
 'color-surface-raised': 'White cards and controls sitting on a Mist section.',
 'color-surface-inverse': 'Black sections, the footer, the top bar, dark cards.',
 'color-surface-inverse-raised': 'Raised controls and tiles on black (white at 8%).',
 'color-border-default': 'Hairlines between rows and around outlined controls (black at 12%).',
 'color-border-subtle': 'Faint inner borders and rings (black at 6%).',
 'color-border-hover': 'Border of an outlined control on hover.',
 'color-border-strong': 'Selected and focused borders: black.',
 'color-border-inverse': 'Borders on black: white.',
 'color-border-inverse-default': 'Hairlines, dividers and tile borders on black (white at 15%).',
 'color-accent': 'The accent fill: status dots, the orange chip, highlight marks.',
 'color-accent-strong': 'The accent pressed or hovered: Dark Ember.',
 'color-accent-soft': 'Soft orange fill for highlighted tags (with color-text-accent-strong).',
 'color-focus-ring': 'Keyboard focus outline: 2px solid black, 3px offset.',
}
def hexify(v):
    v = v.strip()
    if re.fullmatch(r'#[0-9a-fA-F]{3,8}', v): return v.lower()
    if re.fullmatch(r'rgba?\([\d.,\s%]+\)', v): return v.replace(' ', '')
    return None
USE = {}
exec(re.search(r'USE = \{.*?\n\}', open(ROOT + '/tools/foundation_docs.py').read(), re.S).group(0))
STEP_JOB = {}
exec(re.search(r'STEP = \[.*?\]\n', open(ROOT + '/tools/foundation_docs.py').read(), re.S).group(0)); STEP_JOB = {}
colors = []
for k, v in D.items():
    if not k.startswith('color-'): continue
    m = re.fullmatch(r'var\(--([a-z0-9-]+)\)', v)
    if m: val = '{' + m.group(1) + '}'
    else:
        val = hexify(v)
        if not val: continue
    note = NOTES.get(k) or STEP_JOB.get('--' + k) or (USE.get('--' + k) + '.' if USE.get('--' + k) else None)
    sm = re.match(r'color-(gray|orange|red|black|white)-(a?)(\d+)$', k)
    if sm:
        sc, al, n = sm.group(1), sm.group(2), int(sm.group(3))
        job = next(j for st, j, u in STEP if st == n)
        if sc in ('black', 'white'): note = f'{sc.capitalize()} overlay, step {n} of 12. Scrims, shadows, glass; fixed opacity as in Radix.'
        else: note = f'{sc.capitalize()} {"alpha " if al else ""}step {n}: {job[0].lower() + job[1:]}.' + (' Renders the solid step on white.' if al else '')
        if k in NOTES: note = NOTES[k]
    elif re.match(r'color-(peach|rose|lavender|sky|mint)(-light)?$', k): note = 'Extended palette, ' + ('the light tint of a soft color.' if k.endswith('-light') else 'soft color; black text on it.')
    elif k.startswith('color-deep-'): note = f'Extended palette, the "{k.rsplit("-", 1)[1]}" stop of a deep gradient; white text on it.'
    elif not note: note = 'Primitive.'
    colors.append({'name': k, 'value': val, 'usage': note})
BRAND = ['color-black', 'color-white']   # Mist, Signal Orange, Dark Ember and error red stay in their scales (steps 3, 9, 12, 11)
ROLE_ORDER = ['text', 'link', 'bg', 'surface', 'border', 'icon', 'ornament', 'mask', 'accent', 'focus']
def order(c):
    n = c['name']
    if n in BRAND: return (0, BRAND.index(n), n)
    stem = n.split('-')[1]
    if '{' in c['value'] and stem in ROLE_ORDER: return (1, ROLE_ORDER.index(stem), n)
    sm = re.match(r'color-(gray|orange|red|black|white)-(a?)(\d+)$', n)
    if sm: return (2, ['gray', 'orange', 'red', 'black', 'white'].index(sm.group(1)) * 2 + bool(sm.group(2)), '%02d' % int(sm.group(3)))
    return (3, 0, n)   # scales last, in step order
colors.sort(key=order)

# ------------------------------------------------------------------ type
ROLES = [('Display', ['display']), ('Headings', ['heading-1', 'heading-2', 'heading-3', 'heading-4', 'heading-5', 'heading-6']),
         ('Text', ['lead', 'body', 'caption'])]
RNOTE = {'display': 'The homepage hero headline, the closing call to action and the About h1.', 'heading-1': 'Page h1s and the largest figures.',
 'heading-2': 'Every section heading, on white or black. A <span> inside sets the second line in color-text-disabled.', 'heading-3': 'Headings inside a section: service rows, case study blocks, statement copy, figures.',
 'heading-4': 'Large card titles and figures in cards.', 'heading-5': 'Card and row titles.', 'heading-6': 'Small card titles, FAQ questions and names.',
 'lead': 'Ledes under headings and quotes.', 'body': 'Default text, descriptions and buttons.', 'caption': 'Navigation, eyebrows, labels, tags and meta lines.'}
groups = []
for gname, roles in ROLES:
    styles = []
    for r in roles:
        size = D[f'text-{r}-size']; s390, s1440 = ev(size, 390), ev(size, 1440)
        lh = float(resolve(D[f'text-{r}-line-height'])); ls = resolve(D[f'text-{r}-letter-spacing']); wt = int(resolve(D[f'text-{r}-weight']))
        fl = '' if abs(s390 - s1440) < .01 else f' Fluid: {px(s390)} on phones to {px(s1440)} at 1440px (token --text-{r}-size).'
        styles.append({'name': f'text-{r}', 'fontSize': px(s1440), 'lineHeight': lh, 'letterSpacing': ls if ls != '0' else '0em', 'fontWeight': wt,
                       'sample': 'Design, build and growth, all in sync.' if gname != 'Text' else 'One senior team for brand, product and web.', 'usage': RNOTE[r] + fl})
    groups.append({'name': gname, 'family': 'sans', 'styles': styles})
typ = {'fonts': [], 'families': {'sans': '"Messina Sans", ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif'}, 'groups': groups}

# ------------------------------------------------------------------ spacing, radius, shadow, others
static = lambda v: re.fullmatch(r'-?[\d.]+px|0', resolve(v).strip())
space = [{'name': k, 'value': resolve(v), 'usage': ''} for k, v in D.items() if re.fullmatch(r'space-\d+', k) and static(v)]
space.sort(key=lambda t: float(t['value'].rstrip('px') or 0))
SNOTE = {'space-0': 'No gap.', 'space-2': 'Hairline gaps.', 'space-4': 'Icon to text in a pill.', 'space-8': 'Card title to text; between buttons, tags and list rows.', 'space-12': 'Inner padding of tags and small controls.',
 'space-16': 'Eyebrow to heading; card gap at desktop.', 'space-20': 'Button padding.', 'space-24': 'Heading to text; card padding.', 'space-32': 'Large card padding.', 'space-40': 'Page header bottom.', 'space-48': 'Section head to content.',
 'space-64': 'Page header top.', 'space-80': 'Scroll padding under the header.', 'space-96': 'Section padding at desktop.'}
for t in space: t['usage'] = SNOTE.get(t['name'], 'Step of the 4px grid.') + ' Fluid pairs such as --space-24-32 (24px on phones to 32px from 1440px) build on these steps.'
radius = []
RN = {'radius-4': 'Bars and tiny marks.', 'radius-8': 'Badges and small tags (radius-badge).', 'radius-12': 'Tags, chips and 40px controls (radius-chip).',
 'radius-16': 'Buttons, fields, the navigation, accordion items and media inside a card (radius-control).', 'radius-24': 'Cards, panels and large images (radius-surface).',
 'radius-pill': 'Status pills.', 'radius-round': 'Dots, avatars and circular icons.'}
for k, v in D.items():
    if k.startswith('radius-') and re.fullmatch(r'[\d.]+(px|%)', resolve(v)):
        radius.append({'name': k, 'value': resolve(v), 'usage': RN.get(k, 'Radius step.')})
radius.sort(key=lambda t: (t['value'].endswith('%'), float(re.sub(r'[^\d.]', '', t['value']))))
def hexrgba(s): return re.sub(r'\s+', ' ', resolve(s))
shadow = []
SHN = {'shadow-1': 'Raised: the nav indicator and stacked previews.', 'shadow-2': 'Overlay: logo plates on photos.', 'shadow-3': 'Float: the hero proof card and the comparison column.'}
for k, v in D.items():
    if k.startswith('shadow-') and 'transparent' not in v:
        val = hexrgba(v)
        if 'var(' in val: continue
        shadow.append({'name': k, 'value': val, 'usage': SHN.get(k, 'Ring or outline drawn with box-shadow (no layout shift): focus marks, control outlines, selection rings.')})
borders = [{'name': k, 'value': resolve(v), 'usage': {'border-width-thin': 'Hairlines and outlined controls.', 'border-width-thick': 'Focus outlines.', 'border-width-heavy': 'Active markers.'}.get(k, '')} for k, v in D.items() if k.startswith('border-width-')]
zindex = [{'name': k, 'value': resolve(v), 'usage': {'z-header': 'The sticky header.', 'z-topbar': 'The announcement bar.', 'z-mobile-nav': 'The mobile menu sheet.', 'z-skip-link': 'The skip link, above everything.', 'z-overlay': 'Floating previews and the custom cursor.'}.get(k, 'Layer.')} for k, v in D.items() if k.startswith('z-')]
opacity = [{'name': k, 'value': resolve(v), 'usage': 'Opacity step for fades and dimmed states.'} for k, v in D.items() if k.startswith('opacity-')]

tokens = {'name': 'Synq', 'version': 3, 'color': {'themes': [{'id': 'light', 'name': 'Light'}], 'tokens': colors}, 'type': typ,
          'spacing': {'note': 'A 4px grid. Layouts use fluid pairs between grid steps (--space-24-32), defined in the code tokens; static steps are listed here.', 'tokens': space[:60]},
          'radius': {'tokens': radius}, 'shadow': {'tokens': shadow[:60]}, 'borderWidth': {'tokens': borders}, 'zIndex': {'tokens': zindex}, 'opacity': {'tokens': opacity},
          'meta': {'source': 'github', 'repo': 'usmankdesign/synq-website', 'ref': os.popen(f'git -C {ROOT} rev-parse --abbrev-ref HEAD').read().strip() + '@' + os.popen(f'git -C {ROOT} rev-parse --short HEAD').read().strip(),
                   'paths': {'tokens': ['css/tokens.css'], 'components': ['css/components/'], 'assets': ['img/']}, 'synced': '2026-12-26'}}
json.dump(tokens, open(OUT + '/tokens.json', 'w'), indent=1, ensure_ascii=False)

# ------------------------------------------------------------------ tokens.css (compiled layout)
inj = set()
L = ['/* Synq — generated from tokens.json */', ':root, [data-theme="light"] {']
for c in colors:
    v = c['value']; L.append(f'  --{c["name"]}: {("var(--" + v[1:-1] + ")") if v.startswith("{") else v};'); inj.add(c['name'])
for s in shadow: L.append(f'  --{s["name"]}: {s["value"]};'); inj.add(s['name'])
L.append('}'); L.append(':root {')
for fam in (space, radius, borders, zindex, opacity):
    for t in fam: L.append(f'  --{t["name"]}: {t["value"]};'); inj.add(t['name'])
L.append(f'  --font-sans: {typ["families"]["sans"]};'); L.append('}')
open(OUT + '/tokens.css', 'w').write('\n'.join(L) + '\n')

# ------------------------------------------------------------------ bundle.css: remaining tokens + base + components
rest = [f'  --{k}:{v};' for k, v in D.items() if k not in inj]
order = ['base', 'layout', 'composition', 'motion'] + [f'components/{c}' for c in ['topbar', 'header', 'header-inverse', 'button', 'eyebrow', 'typography', 'trust', 'badge', 'tag', 'toggle', 'accordion', 'link', 'section-head', 'card', 'field', 'choice', 'project-card', 'page-header', 'cta', 'qa', 'prose', 'article', 'reading-time', 'code-font', 'insight-card', 'insight-visual', 'route-planner', 'choice-table', 'fact-table', 'self-check', 'learn-more', 'scene-cards', 'route-cards', 'stack-chooser', 'audit-report', 'test-calculator', 'workflow-picker', 'migration-planner', 'shift-cards', 'stack-cards', 'method-cards', 'visual-migration', 'visual-redirects', 'term-list', 'figure', 'avatar', 'clutch-stars', 'line-list', 'client-logo', 'icon-tile', 'motion-clip', 'contact-card', 'service', 'review-strip', 'review-columns', 'quote-cards', 'filter', 'team-reel', 'row-list', 'collage', 'sync-wave', 'location', 'face-wall', 'point-list', 'team-list', 'stat-list', 'stat-cards', 'art', 'process-step', 'statement-list', 'layer-list', 'link-rows', 'link-cards', 'price','plan-cards', 'offer-card', 'tab-switch', 'team-plan', 'agent-demo', 'schedule', 'auto-tabs', 'value-tabs', 'visual', 'visual-window', 'visual-brand', 'visual-website', 'visual-product', 'visual-mobile', 'visual-motion', 'visual-deck', 'scene', 'tool', 'tool-site', 'tool-lines', 'tool-framer', 'tool-webflow', 'tool-code', 'tool-rescue', 'deck-slides', 'compare-table', 'step-tabs', 'check-mark', 'check-list', 'result-cards', 'footer']] + ['utilities']
missing = {f[:-4] for f in os.listdir(ROOT + '/css/components')} - {o.split('/')[-1] for o in order}
assert not missing, f'add to order: {missing}'
B = ['/* Synq components: the site\'s own stylesheets (github.com/usmankdesign/synq-website, css/), in the site\'s cascade layers. Tokens that tokens.json does not hold are declared first. */',
     '@layer tokens, base, composition, components, pages, utilities;',
     ':root{', *rest, '}']
for f in order: B.append(f'/* ---- css/{f}.css ---- */\n' + open(f'{ROOT}/css/{f}.css').read())
css = '\n'.join(B)
assert '</style' not in css.lower()
open(OUT + '/components/bundle.css', 'w').write(css)
print('colors', len(colors), 'type styles', sum(len(g['styles']) for g in groups), 'space', len(space), 'radius', len(radius), 'shadow', len(shadow), 'bundle tokens', len(rest), 'bundle KB', len(css) // 1024)
