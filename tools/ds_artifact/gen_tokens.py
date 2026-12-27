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
 'color-gray-2': 'Mist, gray step 2 (subtle background). The one grey panel colour: cards, accordions, section bands.',
 'color-yellow-9': 'Bright Yellow, yellow step 9 (solid). The accent: status dots, highlights on black, the active marker. Never a large fill behind body text.',
 'color-yellow-12': 'Dark Gold, yellow step 12 (high-contrast text). Hover of black buttons and of text links; text on yellow.',
 'color-red-11': 'Error red, red step 11 (low-contrast text). Form errors only.',
 'color-text-primary': 'Body copy and headings on color-bg-page, color-surface-muted and color-surface-raised (21:1 on white).',
 'color-text-secondary': 'Supporting copy and ledes on white and Mist (black at 70%, about 7:1 on white).',
 'color-text-tertiary': 'Meta lines, captions, counts and labels on white and Mist (black at 55%, 4.7:1: passes WCAG AA).',
 'color-text-disabled': 'The grey second line of two-line headlines ("Run it yourself, with AI.") and disabled controls (black at 30%). An accepted contrast exception: decorative continuation of large text.',
 'color-text-inverse': 'Text on color-surface-inverse (the footer, the top bar, dark cards).',
 'color-text-inverse-secondary': 'Supporting copy on black (white at 70%).',
 'color-text-inverse-tertiary': 'Meta and labels on black (white at 50%, 5.3:1).',
 'color-text-accent-on-dark': 'Yellow highlight words inside dark-section headlines and stats.',
 'color-text-on-accent': 'Text on a yellow fill (badges, accent tags): black.',
 'color-text-accent-strong': 'Dark Gold text on a soft-yellow tag.',
 'color-text-danger': 'Error messages and invalid field borders.',
 'color-link': 'Resting colour of .link and .link-inline.',
 'color-link-hover': 'Hover colour of text links on light surfaces: the same Dark Gold as the black button hover.',
 'color-link-inverse-hover': 'Hover colour of text links on black: yellow.',
 'color-bg-page': 'The page background.',
 'color-surface-muted': 'Mist panels and cards on white sections.',
 'color-surface-muted-hover': 'Hover of a Mist panel (accordion items, the booking pill).',
 'color-surface-raised': 'White cards and controls sitting on a Mist section.',
 'color-surface-inverse': 'Black sections, the footer, the top bar, dark cards.',
 'color-surface-inverse-raised': 'Raised controls and tiles on black (white at 8%).',
 'color-border-default': 'Hairlines between rows and around outlined controls (black at 12%).',
 'color-border-subtle': 'Faint inner borders and rings (black at 6%).',
 'color-border-hover': 'Border of an outlined control on hover.',
 'color-border-strong': 'Selected and focused borders: black.',
 'color-border-inverse': 'Borders on black: white.',
 'color-border-inverse-default': 'Hairlines, dividers and tile borders on black (white at 15%).',
 'color-accent': 'The accent fill: status dots, the yellow chip, highlight marks.',
 'color-accent-strong': 'The accent pressed or hovered: Dark Gold.',
 'color-accent-soft': 'Soft yellow fill for highlighted tags (with color-text-accent-strong).',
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
    sm = re.match(r'color-(gray|yellow|red|black|white)-(a?)(\d+)$', k)
    if sm:
        sc, al, n = sm.group(1), sm.group(2), int(sm.group(3))
        job = next(j for st, j, u in STEP if st == n)
        if sc in ('black', 'white'): note = f'{sc.capitalize()} overlay, step {n} of 12. Scrims, shadows, glass; fixed opacity as in Radix.'
        else: note = f'{sc.capitalize()} {"alpha " if al else ""}step {n}: {job[0].lower() + job[1:]}.' + (' Renders the solid step on white.' if al else '')
        if k in NOTES: note = NOTES[k]
    elif not note: note = 'Primitive.'
    colors.append({'name': k, 'value': val, 'usage': note})
BRAND = ['color-black', 'color-white']   # Mist, Bright Yellow, Dark Gold and error red stay in their scales (steps 2, 9, 12, 11)
ROLE_ORDER = ['text', 'link', 'bg', 'surface', 'border', 'icon', 'ornament', 'mask', 'accent', 'focus']
def order(c):
    n = c['name']
    if n in BRAND: return (0, BRAND.index(n), n)
    stem = n.split('-')[1]
    if '{' in c['value'] and stem in ROLE_ORDER: return (1, ROLE_ORDER.index(stem), n)
    sm = re.match(r'color-(gray|yellow|red|black|white)-(a?)(\d+)$', n)
    if sm: return (2, ['gray', 'yellow', 'red', 'black', 'white'].index(sm.group(1)) * 2 + bool(sm.group(2)), '%02d' % int(sm.group(3)))
    return (3, 0, n)   # scales last, in step order
colors.sort(key=order)

# ------------------------------------------------------------------ type
ROLES = [('Display', ['display-xl', 'display', 'display-sm']), ('Headings', ['heading-1', 'heading-2', 'heading-3', 'heading-4', 'heading-5']),
         ('Text', ['lead', 'body-lg', 'body', 'body-sm', 'label', 'caption', 'micro'])]
RNOTE = {'display-xl': 'The footer and CTA wordmark scale. One per page at most.', 'display': 'The homepage hero headline ("Design that turns attention into revenue."), with inline image pills.',
 'display-sm': 'Big statements on dark sections.', 'heading-1': 'The h1 of inner pages (Intro, Contact, Work, case studies).', 'heading-2': 'Section headings (.h2). A <span> inside sets the second line in color-text-disabled.',
 'heading-3': 'Sub-section headings and statement copy.', 'heading-4': 'Card and block titles.', 'heading-5': 'Small card titles, FAQ questions at desktop.',
 'lead': 'Ledes under headings and FAQ questions.', 'body-lg': 'Long-form reading on case studies.', 'body': 'Default paragraph text (17px).', 'body-sm': 'Card descriptions and secondary copy.',
 'label': 'Eyebrows, navigation, form labels.', 'caption': 'Meta lines, footnotes and captions.', 'micro': 'Tags, badges, legal lines.'}
groups = []
for gname, roles in ROLES:
    styles = []
    for r in roles:
        size = D[f'text-{r}-size']; s390, s1440 = ev(size, 390), ev(size, 1440)
        lh = float(resolve(D[f'text-{r}-line-height'])); ls = resolve(D[f'text-{r}-letter-spacing']); wt = int(resolve(D[f'text-{r}-weight']))
        fl = '' if abs(s390 - s1440) < .01 else f' Fluid: {px(s390)} on phones to {px(s1440)} at 1440px (token --text-{r}-size).'
        styles.append({'name': f'text-{r}', 'fontSize': px(s1440), 'lineHeight': lh, 'letterSpacing': ls if ls != '0' else '0em', 'fontWeight': wt,
                       'sample': 'Design that turns attention into revenue.' if gname != 'Text' else 'One senior team for brand, product and web.', 'usage': RNOTE[r] + fl})
    groups.append({'name': gname, 'family': 'sans', 'styles': styles})
typ = {'fonts': [], 'families': {'sans': '"Geist", ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif'}, 'groups': groups}

# ------------------------------------------------------------------ spacing, radius, shadow, others
static = lambda v: re.fullmatch(r'-?[\d.]+px|0', resolve(v).strip())
space = [{'name': k, 'value': resolve(v), 'usage': ''} for k, v in D.items() if re.fullmatch(r'space-\d+', k) and static(v)]
space.sort(key=lambda t: float(t['value'].rstrip('px') or 0))
SNOTE = {'space-0': 'No gap.', 'space-2': 'Underline offset of text links.', 'space-4': 'Tight inner gaps (pill padding, icon to text).', 'space-6': 'Gap inside tag lists and between tags.',
 'space-8': 'Gap between buttons, between accordion items; badge padding.', 'space-10': 'Gap between an icon and its label; small tag padding.', 'space-12': 'Inner padding of compact controls.',
 'space-14': 'Large tag padding.', 'space-16': 'Base gap; inset of select arrows.', 'space-18': 'Card inner rhythm on small screens.', 'space-20': 'Gaps in card grids on phones.',
 'space-24': 'Gaps in card grids; card padding on phones.', 'space-28': 'Card padding between phone and desktop.', 'space-32': 'Card padding at desktop.',
 'space-80': 'Scroll padding under the sticky header.', 'space-88': 'Footer padding at desktop.', 'space-96': 'Section padding at desktop.'}
for t in space: t['usage'] = SNOTE.get(t['name'], 'Step of the 4px grid.') + ' Fluid pairs such as --space-24-32 (24px on phones to 32px at 1440px) build on these steps.'
radius = []
RN = {'radius-2': 'Toggle bars and hairline ends.', 'radius-4': 'Tiny marks.', 'radius-8': 'Badges and small tags (radius-badge).', 'radius-12': 'Tags, chips and the small toggle (radius-chip).',
 'radius-14': 'Compact controls and the large toggle (radius-control-sm).', 'radius-16': 'Form fields and the header button.', 'radius-18': 'Buttons, the nav pill and accordion items (radius-control).',
 'radius-24': 'Large inner panels.', 'radius-card': 'Every card, panel, image and section band (26px). Nested corners use card-radius minus the inset.',
 'radius-pill': 'Pills, the booking badge, service tags.', 'radius-round': 'Dots, avatars and circular icons.'}
for k, v in D.items():
    if k.startswith('radius-') and re.fullmatch(r'[\d.]+(px|%)', resolve(v)):
        radius.append({'name': k, 'value': resolve(v), 'usage': RN.get(k, 'Radius step.')})
radius.sort(key=lambda t: (t['value'].endswith('%'), float(re.sub(r'[^\d.]', '', t['value']))))
def hexrgba(s): return re.sub(r'\s+', ' ', resolve(s))
shadow = []
SHN = {'shadow-elevation-1': 'A 1px hairline under the sticky header.', 'shadow-elevation-2': 'The nav indicator pill and small floating controls.', 'shadow-elevation-3': 'Floating hero proof card.',
 'shadow-elevation-4': 'Raised previews.', 'shadow-elevation-5': 'Dropdowns and overlays.', 'shadow-elevation-7': 'Large floating media on dark.'}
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
order = ['base', 'layout', 'composition', 'motion'] + [f'components/{c}' for c in ['topbar', 'header', 'button', 'eyebrow', 'typography', 'trust', 'badge', 'tag', 'toggle', 'accordion', 'link', 'section-head', 'card', 'field', 'choice', 'project-card', 'page-header', 'cta', 'qa', 'prose', 'avatar', 'line-list', 'contact-card', 'service', 'review-strip', 'team-reel', 'row-list', 'sync-track', 'stat-list', 'footer']] + ['utilities']
missing = sorted(set(f[:-4] for f in os.listdir(f'{ROOT}/css/components')) - {f.split('/')[1] for f in order if '/' in f})
assert not missing, f'components missing from the design system bundle: {missing}'
B = ['/* Synq components: the site\'s own stylesheets (github.com/usmankdesign/synq-website, css/), in the site\'s cascade layers. Tokens that tokens.json does not hold are declared first. */',
     '@layer tokens, base, composition, components, pages, utilities;',
     ':root{', *rest, '}']
for f in order: B.append(f'/* ---- css/{f}.css ---- */\n' + open(f'{ROOT}/css/{f}.css').read())
css = '\n'.join(B)
assert '</style' not in css.lower()
open(OUT + '/components/bundle.css', 'w').write(css)
print('colors', len(colors), 'type styles', sum(len(g['styles']) for g in groups), 'space', len(space), 'radius', len(radius), 'shadow', len(shadow), 'bundle tokens', len(rest), 'bundle KB', len(css) // 1024)
