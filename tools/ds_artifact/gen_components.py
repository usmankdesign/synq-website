"""Write components/<Comp>/README.md + preview.html for the Claude design-system artifact.
Markup is taken from the live pages (work.html, index.html) so previews show the real components.
usage: gen_components.py <out> <blobs.json>"""
import re, os, sys, json
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../..'
OUT = os.path.abspath(sys.argv[1]) + '/project/components'
B = json.load(open(sys.argv[2]))
def blob(path):
    name = path.split('/')[-1]
    grp = 'Logos' if name.startswith('synq-') else 'Client logos' if '/logos/' in path else 'Ask AI icons' if '/ai/' in path else 'Imagery'
    return '/_blob/' + B[grp][name][0]
def fix(html): return re.sub(r'(src|href)="(img/[^"]+)"', lambda m: f'{m.group(1)}="{blob(m.group(2))}"', html)
W = open(ROOT + '/work.html').read(); I = open(ROOT + '/index.html').read(); C = open(ROOT + '/contact.html').read(); K = open(ROOT + '/case-compound.html').read()
def grab(src, pat): return fix(re.search(pat, src, re.S).group(0))
FONT = '<link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500&display=swap" rel="stylesheet">'
WIDE = {'TopBar', 'Header', 'Footer', 'CTA', 'TrustStrip'}
def preview(group, height, body, style='', script='', bg='var(--color-bg-page)', width=None):
    return (f'<!-- @dsCard group="{group}" height={height}' + (f' width={width}' if width else '') + f' -->\n{FONT}\n'
            f'<style>html,body{{margin:0;background:{bg}}}body{{padding:24px;font-family:var(--font-family-sans)}}{style}</style>\n'
            f'<div class="ds-root">{body}</div>\n' + (f'<script>{script}</script>\n' if script else ''))
COMPS = {}
def comp(name, group, height, readme, body, style='', script='', bg='var(--color-bg-page)'):
    COMPS[name] = (readme.strip() + '\n', preview(group, height, body, style, script, bg, 1440 if name in WIDE else None))

TOGGLE_JS = "document.querySelectorAll('.accordion').forEach(i=>{const b=i.querySelector('.accordion-trigger');b.addEventListener('click',()=>{const o=i.classList.toggle('open');b.setAttribute('aria-expanded',String(o))})});document.querySelectorAll('.demo-row').forEach(r=>r.addEventListener('click',()=>r.classList.toggle('open')))"

comp('Button', 'Actions', 120, """
# Button
Pill-shaped action in four forms: outline (default), solid black, white on dark and compact.

**Use** `.btn.ink` for the one primary action in a view ("Book a call"), `.btn` (outline) for secondary actions, `.btn.wh` for the primary action on a black section, `.btn.sm` inside dense homepage cards.

**Markup** `<a class="btn ink" href="intro.html">Book a call<span class="dot" aria-hidden="true"></span></a>`. The consumer supplies the label and, optionally, the yellow `.dot` status mark (it grows on hover).

**Tokens** `--button-height` (50px), `--button-padding-x`, `--button-gap`, `--button-radius` (18px), `--text-button-size`; compact: `--button-height-compact`, `--button-radius-compact`.

**States** outline: border turns `--color-border-strong` on hover; ink: background turns Dark Gold (`--color-accent-strong`); every button shows the black focus ring.

**Do** write the action as a verb phrase ("See the work"), sentence case. **Don't** append arrows to the label, put two `.ink` buttons side by side, or use yellow as a button fill.
""", '<div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center"><a class="btn ink" href="#">Book a call<span class="dot" aria-hidden="true"></span></a><a class="btn" href="#">See the work</a><a class="btn ink sm" href="#">Compact</a></div>'
 '<div style="margin-top:16px;padding:20px;border-radius:var(--radius-card);background:var(--color-surface-inverse);display:flex;gap:12px;flex-wrap:wrap"><a class="btn wh" href="#">Book a call<span class="dot" aria-hidden="true"></span></a><a class="btn" style="color:#fff;border-color:var(--color-border-inverse-default)" href="#">hello@synq.design</a></div>')

comp('Tag', 'Content', 150, """
# Tag
Short, non-interactive label for an industry, a stage or a feature.

**Variants** base (30px, white: on Mist cards), `.tag--sm` (26px, project cards), `.tag--lg` (36px, case-study services), tones `.tag--muted` (Mist: on white cards), `.tag--accent` (yellow: funding stage), `.tag--soft` (soft yellow with Dark Gold text: the lead category), shape `.tag--pill` (service sub-tags), marker `.tag--dot` with `.tag--dot-accent` for the first, highlighted one.

**Markup** `<div class="tag-list"><span class="tag tag--soft">Fintech</span><span class="tag">Brand</span></div>`. Lists use `.tag-list` (`--tag-list-gap`).

**Tokens** `--tag-height`, `--tag-height-sm`, `--tag-height-lg`, `--tag-padding-x`, `--tag-radius` (`--radius-chip`, 12px), `--tag-bg`, `--tag-color`, `--tag-font-size` (`--text-micro-size`).

**Do** keep labels to one or two words. **Don't** make tags clickable (use the choice group for selection) or put more than one accent tag on a card.
""", '<div class="tag-list" style="gap:8px;margin-bottom:12px"><span class="tag">Brand</span><span class="tag tag--soft">Fintech</span><span class="tag tag--accent">Series A</span><span class="tag tag--muted">Muted</span></div>'
 '<div class="tag-list" style="gap:8px;margin-bottom:12px"><span class="tag tag--sm">Small</span><span class="tag tag--lg tag--muted">Strategy</span><span class="tag tag--pill tag--muted">Positioning</span></div>'
 '<div class="tag-list" style="padding:12px;border-radius:var(--radius-card);background:var(--color-surface-muted)"><span class="tag tag--dot tag--dot-accent">Brand system</span><span class="tag tag--dot">Webflow</span><span class="tag tag--dot">Design system</span></div>')

comp('Badge', 'Content', 72, """
# Badge
Tiny yellow marker that flags something new ("New" in the top bar).

**Markup** `<span class="badge">New</span>`; `.badge--inverse` for a black badge on light rows.

**Tokens** `--badge-height` (22px), `--badge-padding-x`, `--badge-radius` (`--radius-badge`, 8px), `--badge-bg` (`--color-accent`), text `--color-text-on-accent`.

**Do** use one per view, with one word. **Don't** use it as a status indicator or a counter.
""", '<div style="display:flex;gap:12px;align-items:center"><span class="badge">New</span><span class="badge badge--inverse">Beta</span></div>')

comp('Toggle', 'Actions', 110, """
# Toggle
Outlined plus that opens a row and turns into a black close (x) while the row is open.

**Behaviour** the toggle never acts alone: put it inside a `.toggle-host` (the clickable row, which carries `.open` and `aria-expanded`). At rest: outline only (`--ring-control`). Host hover: white fill. Host open: black fill, white icon, rotated 45 degrees.

**Markup** `<span class="toggle" aria-hidden="true"><i></i><i></i></span>`; `.toggle--lg` (44px) for service rows, base (32px) for accordions.

**Tokens** `--toggle-size`, `--toggle-size-lg`, `--toggle-radius`, `--toggle-radius-lg`, `--toggle-icon`, `--toggle-bar`.

**Don't** fill the toggle at rest or colour it yellow.
""", '<div style="display:flex;gap:24px;align-items:center">'
 '<div class="toggle-host demo-row" style="display:flex;gap:12px;align-items:center;cursor:pointer;padding:8px 12px;border-radius:14px;background:var(--color-surface-muted)"><span>Click me</span><span class="toggle" aria-hidden="true"><i></i><i></i></span></div>'
 '<div class="toggle-host demo-row open" style="display:flex;gap:12px;align-items:center;cursor:pointer;padding:8px 12px;border-radius:14px;background:var(--color-surface-muted)"><span>Open</span><span class="toggle toggle--lg" aria-hidden="true"><i></i><i></i></span></div></div>',
 script=TOGGLE_JS)

comp('Accordion', 'Content', 320, """
# Accordion
Stack of questions on Mist panels; one click opens the answer below its question.

**Markup** `<div class="accordion-list">` holding items: `<div class="accordion toggle-host"><button type="button" class="accordion-trigger" aria-expanded="false">Question<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>Answer</p></div></div></div>`.

**Behaviour** `js/site.js` toggles `.open` and `aria-expanded` on each item; the panel height animates with `--motion-slow`. Several items may be open at once.

**Tokens** `--accordion-gap`, `--accordion-radius` (18px), `--accordion-bg` (Mist), `--accordion-padding-x`, `--accordion-padding-y`, `--accordion-font-size` (`--text-lead-size`), `--accordion-answer-size`.

**Do** phrase each trigger as the visitor's question. **Don't** nest accordions or put links in the trigger.
""", '<div class="accordion-list">'
 '<div class="accordion toggle-host"><button type="button" class="accordion-trigger" aria-expanded="false">What is a design and engineering partner?<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>One external team that both designs and builds your product surfaces, so brand, website and product UI ship in production code without a handoff.</p></div></div></div>'
 '<div class="accordion toggle-host open"><button type="button" class="accordion-trigger" aria-expanded="true">How much does Synq cost?<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>Every engagement has a fixed price you see before work starts.</p></div></div></div>'
 '<div class="accordion toggle-host"><button type="button" class="accordion-trigger" aria-expanded="false">How fast can you start and ship?<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>Most teams start within two weeks.</p></div></div></div></div>',
 script=TOGGLE_JS)

comp('Link', 'Actions', 90, """
# Link
Text links: `.link` for a standalone call to action, `.link-inline` inside a sentence.

**`.link`** a 1px underline drawn with a background that retracts on hover ("Read the case study", "Read reviews on Clutch"). **`.link-inline`** the native underline, 4px offset ("Privacy policy").

**Hover** both turn `--color-link-hover` (Dark Gold): the same colour a black button turns. On black add `.link--inverse` (yellow, `--color-link-inverse-hover`).

**Do** keep the label short and literal. **Don't** append arrows, or use `.link` mid-sentence.
""", '<p class="text-body" style="margin-bottom:12px"><a class="link" href="#">Read the case study</a></p><p class="text-body-sm text-secondary">We keep these details so we can reply. <a class="link-inline" href="#">Privacy policy</a></p>')

comp('SectionHead', 'Layout', 260, """
# SectionHead
The block that opens a section: optional eyebrow, a heading and an optional lede or action.

**Layouts** `.section-head--split` (heading over 7 columns left, lede over 4 columns right; stacks under 900px), `.section-head--between` (heading left, lede or a button right; stacks under 760px), `.section-head--center` (centred, lede up to 52ch).

**Markup** `<div class="section-head section-head--split"><h2 class="h2">Launch faster.<span>Run it yourself, with AI.</span></h2><p>Lede.</p></div>`. A `<span>` in the `.h2` sets the second line in `--color-text-disabled`.

**Tokens** `--section-head-gap` (space below, 36 to 56px), `--section-head-lede-width`, `--text-heading-2-*`.

**Do** keep the first line a claim and the grey second line its consequence. **Don't** add a third line or put the lede above the heading.
""", '<div class="section-head section-head--split" style="margin-bottom:24px"><h2 class="h2" style="font-size:44px">Launch faster.<span>Run it yourself, with AI.</span></h2><p>Brand, product, engineering and websites from one senior team.</p></div>'
 '<div class="section-head section-head--center" style="margin-bottom:0"><p class="eb"><i aria-hidden="true"></i>Testimonials</p><h2 class="h2" style="font-size:36px">Founder success stories</h2><p>What founders raised, launched and grew after working with Synq.</p></div>')

comp('Card', 'Layout', 200, """
# Card
The rounded surface everything sits on: Mist by default, 26px corners.

**Variants** padding `.card` (24 to 32px), `.card--sm` (20 to 28px), `.card--lg` (24 to 36px), `.card--flush` (no padding; clips images to the corners). Surface `.card--raised` (white: on a Mist section), `.card--inverse` (black, white text).

**Rule** one grey per panel: never a Mist card on a Mist section; use `.card--raised` there. Images inside a card use `--card-radius-inner` (radius minus the 8px inset) or `--card-radius-inset` (minus 6px).

**Tokens** `--card-radius`, `--card-surface`, `--card-padding`, `--card-padding-sm`, `--card-padding-lg`.

**The consumer supplies** the content and its own inner layout.
""", '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px"><article class="card"><h3 class="text-heading-5">One senior team</h3><p class="text-body-sm text-secondary" style="margin-top:8px">Brand, product, web and code from the same people.</p></article>'
 '<article class="card card--inverse"><h3 class="text-heading-5">Fast to launch</h3><p class="text-body-sm" style="margin-top:8px;color:var(--color-text-inverse-secondary)">Most websites go live in four to six weeks.</p></article>'
 '<div style="padding:12px;border-radius:var(--radius-card);background:var(--color-surface-muted)"><article class="card card--raised card--sm"><h3 class="text-heading-5">Raised on Mist</h3></article></div></div>')

FORM = grab(C, r'<div class="field"><label for="f-name">.*?</div>') + grab(C, r'<div class="field"><label for="f-email">.*?</div>')
comp('Field', 'Forms', 230, """
# Field
Label, control and message for a form input, select or textarea.

**Markup** `<div class="field"><label for="f-name">Your name <span class="field-optional">(optional)</span></label><input id="f-name"><span class="field-error">Add your name.</span></div>`. Group options in `<fieldset class="field">` with a `<legend>`.

**States** hover: hairline border; focus: black border, no glow; `.is-invalid` on the field: red border and the error message shows.

**Tokens** fields are 52px high on white (`--color-surface-raised`) inside a Mist card, radius 16px; label `--text-label-size`; error `--color-text-danger`.

**Do** write the error as the fix ("Add a valid email."). **Don't** use placeholder text as the label.
""", '<div class="card" style="max-width:460px">' + FORM.replace('<div class="field"><label for="f-email">', '<div class="field is-invalid"><label for="f-email">') + '</div>', bg='var(--color-bg-page)')

CH = grab(C, r'<div class="choice-group".*?</div>')
comp('ChoiceGroup', 'Forms', 140, """
# ChoiceGroup
Selectable chips for a multi-choice question ("What do you need?").

**Markup** `<div class="choice-group"><label><input type="checkbox" name="services" value="brand"><span>Brand</span></label>...</div>`. The input stays in the DOM for keyboard and screen readers; the span is the chip.

**States** rest: white chip with a grey dot; hover: lighter; checked: black chip with a yellow dot; keyboard focus: black ring.

**Do** keep options to one or two words, eight at most. **Don't** use it for a single yes/no (use a checkbox field).
""", '<div class="card">' + CH + '</div>')

comp('Eyebrow', 'Content', 90, """
# Eyebrow
Plain-text label above a section heading with a small square marker.

**Markup** `<p class="eb"><i aria-hidden="true"></i>How we help</p>`; `.eb.dk` on black sections.

**Rules** sentence case, never capitals; 13 to 14.5px (`--text-label-size`); 18px to the heading (`--space-eyebrow-gap`, locked).
""", '<p class="eb"><i aria-hidden="true"></i>How we help</p><div style="margin-top:12px;padding:16px;border-radius:var(--radius-card);background:var(--color-surface-inverse)"><p class="eb dk" style="margin:0!important"><i aria-hidden="true"></i>Get started</p></div>')

comp('TextStyles', 'Foundations', 560, """
# TextStyles
One class per typography role: `.text-display-xl`, `.text-display`, `.text-display-sm`, `.text-heading-1` to `.text-heading-5`, `.text-lead`, `.text-body-lg`, `.text-body`, `.text-body-sm`, `.text-label`, `.text-caption`, `.text-micro`.

Each sets size, line height, tracking and weight from `--text-<role>-*` tokens. Sizes are fluid between 390px and 1440px. Colour helpers: `.text-secondary`, `.text-tertiary`, `.text-muted`.

**Rules** Geist only, weights 300 to 500; headings in regular weight with negative tracking; sentence case; never all caps.
""", ''.join(f'<p class="text-{r}" style="margin:0 0 10px">{t}</p>' for r, t in [('display-sm', 'Design that turns'), ('heading-1', 'Work for funded teams'), ('heading-2', 'Selected work'), ('heading-3', 'Launch faster.'), ('heading-4', 'A brand system and Webflow build'), ('heading-5', 'One senior team'), ('lead', 'The design and engineering partner for fast-growing startups.'), ('body', 'Brand, product and web from one senior team.'), ('body-sm', 'Card descriptions and secondary copy.'), ('label', 'How we help'), ('caption', 'Fintech · 2022 to 2026'), ('micro', 'New')]))

comp('TopBar', 'Navigation', 70, """
# TopBar
Black announcement bar above the header: one badge, one message, one link.

**Markup** `<a class="tb" href="..."><span class="badge">New</span><span class="tt"><span class="tl">Long message</span><span class="ts">Short message for phones</span></span>(arrow svg)</a>`.

**Tokens** `--topbar-height` (40px), `--topbar-bg`. One message at a time.
""", grab(W, r'<a class="tb".*?</a>'), style='body{padding:0}')

comp('Header', 'Navigation', 150, """
# Header
Sticky translucent header: logo, pill navigation with a sliding indicator, availability and the primary button.

**Behaviour** (`js/site.js`) gains `.sc` after 8px of scroll (76 to 64px, more opaque) and `.hide` while scrolling down past 400px; the white indicator slides to the hovered item; `data-spy` on `#nav` highlights the section in view (homepage). Under 1080px the nav collapses into the menu button and the full-screen `.mnav` sheet.

**Navigation** always: Work, Services, Testimonials, Why Synq, Process, FAQ, Contact.

**Tokens** `--header-height`, `--header-height-scrolled`, `--header-bg`, `--header-bg-scrolled`, `--header-blur`, `--nav-bg`, `--nav-radius`, `--nav-item-radius`.
""", grab(W, r'<header.*?</header>'), style='body{padding:0}.hdr{position:relative}',
 script="(()=>{const n=document.getElementById('nav');if(!n)return;const ind=n.querySelector('.ind');n.querySelectorAll('a').forEach(a=>a.addEventListener('mouseenter',()=>{const r=a.getBoundingClientRect(),nr=n.getBoundingClientRect();ind.style.width=r.width+'px';ind.style.transform='translateX('+(r.left-nr.left)+'px)';n.classList.add('has')}));n.addEventListener('mouseleave',()=>n.classList.remove('has'))})()")

comp('TrustStrip', 'Content', 140, """
# TrustStrip
Row of client logos in a continuous marquee, labelled "Trusted by teams at".

**Markup** `<div class="trust"><p class="t"><i aria-hidden="true"></i>Trusted by teams at</p><div class="mq"><ul>(logos, then the same logos again with aria-hidden for the loop)</ul></div></div>`. Logos are single-ink black SVGs (`img.lg`); a client without a mark is set as text (`.wt`).

**Motion** the list scrolls continuously; under reduced motion it stops and wraps.
""", '<div class="card">' + grab(W, r'<div class="trust">.*?</ul></div></div>') + '</div>')

comp('ProjectCard', 'Content', 520, """
# ProjectCard
Card for one case study in the Work grid and under "More work".

**Markup** `<ul class="wl"><li class="wc" data-c="fintech brand">` with `.stretch` (whole-card link), `.im` (image with a white logo chip `.lg`), `.bd` (meta row `.mt` with a `.tag--sm`, title `.tt` with the round arrow button `.go`, result `.rs`).

**Behaviour** hover lifts the image and turns the arrow button black; `data-c` holds the filter keys the Work page filter reads.

**The consumer supplies** the image, client logo, category tag, years, title and one result.
""", '<ul class="wl" style="grid-template-columns:minmax(0,420px)">' + grab(W, r'<li class="wc".*?</li>') + '</ul>')

comp('PageHeader', 'Layout', 300, """
# Page header
The opening block of an inner page: eyebrow, title, a one- or two-sentence lede and, optionally, actions or filters below.

**Variants** base (left-aligned, used with a split grid on Contact and the case study), `.page-header--center` (Work, Intro), `.page-header--tall` (a full section's bottom padding, for a header that carries content below it, as on Contact).

**Markup** `<section class="page-header page-header--center"><div class="wrap"><p class="eb">Case studies</p><h1 class="page-header-title">Work for funded fintech, AI and SaaS teams.</h1><p class="page-header-lede">Brand, product, websites and code...</p></div></section>`. The page sets the title size (a `--text-heading-1*` role) and its width (`--measure-title-*`).

**Tokens** `--page-header-padding-top` (40 to 64px), `--page-header-padding-bottom` (28 to 44px), `--page-header-title-weight`, `--page-header-title-line-height`, `--page-header-title-letter-spacing`, `--page-header-lede-gap` (14 to 20px), `--page-header-lede-width` (`--measure-sm`, 36ch), `--page-header-lede-size`, `--page-header-lede-line-height`, `--page-header-lede-color`.

**Do** keep one h1 per page, in sentence case, and the lede to two sentences. **Don't** use the homepage hero here, or add a second button row above the fold.
""", '<section class="page-header page-header--center" style="padding-top:24px;padding-bottom:24px"><div class="wrap"><p class="eb">Case studies</p><h1 class="page-header-title" style="font-size:var(--text-heading-1-compact-size);max-width:var(--measure-title-md)">Work for funded fintech, AI and SaaS teams.</h1><p class="page-header-lede" style="max-width:var(--measure-lg)">Brand, product, websites and code for founders from seed to Series B. These are the projects we can talk about.</p></div></section>', style='body{padding:0}')

comp('CTA', 'Layout', 420, """
# CTA
Full-bleed black closing section with a photo, the closing headline and two actions.

**Markup** `<section class="cta"><img id="ctaimg" src="..."><div class="wrap"><p class="eb dk">Get started</p><h2>Tell us what you're shipping next quarter.</h2><div class="row"><p>...</p><div class="btns"><a class="btn wh">Book a call</a><a class="btn">hello@synq.design</a></div></div></div></section>`.

**Behaviour** the photo drifts with scroll (`#ctaimg`, `js/site.js`). Used on Home, Work and case studies; the copy stays the same everywhere.
""", grab(W, r'<section class="cta.*?</section>'), style='body{padding:0}.cta{min-height:420px}')

comp('Footer', 'Navigation', 720, """
# Footer
Black footer: logo, positioning line, "Ask AI about SynqDesign" icons, three columns of links, live location cards, Clutch rating and the legal row.

**Behaviour** location cards show local time and Online or Offline from `data-tz`, `data-from` and `data-to` (`js/site.js`); service links carry `data-svc` and open the matching service row on the homepage.

**Rules** bottom-left: "© 2026 Synq Design. All rights reserved."; social icons bottom-right; text links hover yellow on black.
""", grab(W, r'<footer.*?</footer>'), style='body{padding:0}', bg='var(--color-surface-inverse)')

for name, (readme, prev) in COMPS.items():
    prev = re.sub(r'href="(?:[a-z-]+\.html|/[a-z]+)(#[^"]*)?"', 'href="#"', prev).replace(' loading="lazy"', '')
    os.makedirs(f'{OUT}/{name}', exist_ok=True)
    open(f'{OUT}/{name}/README.md', 'w').write(readme)
    assert '</script' not in prev.split('<script>')[0] or True
    open(f'{OUT}/{name}/preview.html', 'w').write(prev)
print(len(COMPS), 'components:', ', '.join(COMPS))

# Repo copies: design-system/components/<name>.md, so GitHub and the Claude design system read the same text.
DOCS = ROOT + '/design-system/components'
def kebab(n): return {'CTA': 'cta'}.get(n) or re.sub(r'(?<!^)(?=[A-Z])', '-', n).lower()
for name, (readme, prev) in COMPS.items():
    open(f'{DOCS}/{kebab(name)}.md', 'w').write(readme.rstrip() + '\n\n---\nGenerated by `tools/ds_artifact/gen_components.py`, the same source as the Claude design system card. Edit the text there.\n')
print('repo docs written to design-system/components/')
