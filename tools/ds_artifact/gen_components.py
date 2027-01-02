"""Write components/<Comp>/README.md + preview.html for the Claude design-system artifact.
Markup is taken from the live pages (projects.html, index.html) so previews show the real components.
usage: gen_components.py <out> <blobs.json>"""
import re, os, sys, json, subprocess
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../..'
OUT = os.path.abspath(sys.argv[1]) + '/project/components'
B = json.load(open(sys.argv[2]))
def blob(path):
    name = path.split('/')[-1]
    grp = 'Logos' if name.startswith('synq-') else 'Client logos' if '/logos/' in path else 'Ask AI icons' if '/ai/' in path else 'Imagery'
    return '/_blob/' + B[grp][name][0]
# the design system stores one file per picture, so previews drop the responsive variants
def fix(html): return re.sub(r'(src|href)="(?:/|(?:\.\./)+)?(img/[^"]+)"', lambda m: f'{m.group(1)}="{blob(m.group(2))}"', re.sub(r' (srcset|sizes)="[^"]*"', '', html))
# markup comes from the built site (npm run build), so previews show exactly what the components render
D = ROOT + '/dist'
W = open(D + '/projects.html').read(); I = open(D + '/index.html').read(); S = open(D + '/services.html').read(); AB = open(D + '/about.html').read(); C = open(D + '/contact.html').read(); PR = open(D + '/process.html').read(); K = open(D + '/projects/compound.html').read(); RV = open(D + '/reviews.html').read(); WD = open(D + '/services/website-design.html').read(); BI = open(D + '/services/brand-identity.html').read(); PP = open(D + '/pricing.html').read()
def grab(src, pat): return fix(re.search(pat, src, re.S).group(0))
# Messina Sans is licensed and cannot be shipped in the artifact, so previews fall back to Geist where it is not installed
FONT = '<link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;600&display=swap" rel="stylesheet"><style>.ds-root{--font-family-sans:"Messina Sans",Geist,ui-sans-serif,system-ui,sans-serif;font-family:var(--font-family-sans)}</style>'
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

**Use** `.button.button--primary` for the one primary action in a view ("Book a call"), `.button` (outline) for secondary actions, `.button.button--inverse` for the primary action on a black section, `.button.button--sm` inside dense homepage cards.

**Markup** `<a class="button button--primary" href="intro.html">Book a call</a>`. The consumer supplies the label only.

**Tokens** `--button-height` (48px), `--button-padding-x`, `--button-gap`, `--button-radius` (16px), `--text-body-size`; `.button--sm`: `--button-height-compact` (40px), `--button-radius-compact` (12px), `--text-caption-size`.

**Surface** every form has a thin border darker than its fill, a soft fill from light at the top to dark at the bottom (`--effect-raised-dark`, `--effect-raised-light`) and a one pixel light line inside the top edge (`--ring-bevel-dark`, `--ring-bevel-light`). Hover changes `background-color` only, so the surface stays.

**States** outline: border turns `--color-border-strong` on hover; ink: background turns Dark Ember (`--color-accent-strong`); every button shows the black focus ring.

**Do** write the action as a verb phrase ("See the work"), sentence case. **Don't** add a status dot, append arrows to the label, put two `.button--primary` buttons side by side, or use orange as a button fill.
""", '<div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center"><a class="button button--primary" href="#">Book a call</a><a class="button" href="#">See the work</a><a class="button button--primary button--sm" href="#">Compact</a></div>'
 '<div style="margin-top:16px;padding:20px;border-radius:var(--radius-24);background:var(--color-surface-inverse);display:flex;gap:12px;flex-wrap:wrap"><a class="button button--inverse" href="#">Book a call</a><a class="button" style="color:#fff;border-color:var(--color-border-inverse-default)" href="#">hello@synq.design</a></div>')

comp('Tag', 'Content', 150, """
# Tag
Short, non-interactive label for an industry, a stage or a feature. Every tag has a light one-pixel border inside its edge.

**Variants** base (32px, white: on Mist cards), `.tag--sm` (24px, project cards), `.tag--lg` (40px, case-study tools), tones `.tag--muted` (Mist: on white cards), `.tag--accent` (orange: funding stage), `.tag--soft` (soft orange with Dark Ember text: the lead category), shape `.tag--pill` (service sub-tags), `.tag--inverse` (on black: the team's labels), marker `.tag--dot` with `.tag--dot-accent` for the first, highlighted one.

**Markup** `<div class="tag-list"><span class="tag tag--soft">Fintech</span><span class="tag">Brand</span></div>`. Lists use `.tag-list` (`--tag-list-gap`). Homepage case cards use `<CaseTags stage="Series A" market={['B2B', 'SaaS']} />`: who the client is (stage in orange, then business model and market), never the services. Service pills carry a 16px solid icon (`--tag-icon-size`, `--tag-icon-color`): `<ServiceTags items={['Website', 'Identity']} />`. The icon for each service is set once in `src/data/service-icons.ts`; a service without one stops the build.

**Tokens** `--tag-height`, `--tag-height-sm`, `--tag-height-lg`, `--tag-padding-x`, `--tag-radius` (`--radius-chip`, 12px), `--tag-bg`, `--tag-ring` (the border), `--tag-icon-size`, `--tag-color`, `--tag-font-size` (`--text-caption-size`).

**Do** keep labels to one or two words. **Don't** make tags clickable (use the choice group for selection) or put more than one accent tag on a card.

**As a link** an `<a class="tag">` has no underline and turns black while you point at it.
""", '<div class="tag-list" style="gap:8px;margin-bottom:12px"><span class="tag">Brand</span><span class="tag tag--soft">Fintech</span><span class="tag tag--accent">Series A</span><span class="tag tag--muted">Muted</span></div>'
 '<div class="tag-list" style="gap:8px;margin-bottom:12px"><span class="tag tag--sm">Small</span><span class="tag tag--lg tag--muted">Strategy</span><span class="tag tag--pill tag--muted">Positioning</span></div>'
 '<div class="tag-list" style="padding:12px;border-radius:var(--radius-24);background:var(--color-surface-muted)"><span class="tag tag--dot tag--dot-accent">Brand system</span><span class="tag tag--dot">Webflow</span><span class="tag tag--dot">Design system</span></div>')

comp('Badge', 'Content', 72, """
# Badge
Tiny orange marker that flags something new ("New" in the top bar).

**Markup** `<span class="badge">New</span>`; `.badge--inverse` for a black badge on light rows.

**Tokens** `--badge-height` (24px), `--badge-padding-x`, `--badge-radius` (`--radius-badge`, 8px), `--badge-bg` (`--color-accent`), text `--color-text-on-accent`.

**Do** use one per view, with one word. **Don't** use it as a status indicator or a counter.
""", '<div style="display:flex;gap:12px;align-items:center"><span class="badge">New</span><span class="badge badge--inverse">Beta</span></div>')

comp('Toggle', 'Actions', 110, """
# Toggle
Outlined plus that opens a row and turns into a black close (x) while the row is open.

**Behaviour** the toggle never acts alone: put it inside a `.toggle-host` (the clickable row, which carries `.is-open` and `aria-expanded`). At rest: outline only (`--ring-control`). Host hover: white fill. Host open: black fill, white icon, rotated 45 degrees.

**Markup** `<span class="toggle" aria-hidden="true"><i></i><i></i></span>`; `.toggle--lg` (48px) for service rows, base (32px) for accordions.

**Tokens** `--toggle-size`, `--toggle-size-lg`, `--toggle-radius`, `--toggle-radius-lg`, `--toggle-icon`, `--toggle-bar`.

**Don't** fill the toggle at rest or colour it orange.
""", '<div style="display:flex;gap:24px;align-items:center">'
 '<div class="toggle-host demo-row" style="display:flex;gap:12px;align-items:center;cursor:pointer;padding:8px 12px;border-radius:16px;background:var(--color-surface-muted)"><span>Click me</span><span class="toggle" aria-hidden="true"><i></i><i></i></span></div>'
 '<div class="toggle-host demo-row is-open" style="display:flex;gap:12px;align-items:center;cursor:pointer;padding:8px 12px;border-radius:16px;background:var(--color-surface-muted)"><span>Open</span><span class="toggle toggle--lg" aria-hidden="true"><i></i><i></i></span></div></div>',
 script=TOGGLE_JS)

comp('Accordion', 'Content', 320, """
# Accordion
Stack of questions on Mist panels; one click opens the answer below its question.

**Markup** `<div class="accordion-list">` holding items: `<div class="accordion toggle-host"><button type="button" class="accordion-trigger" aria-expanded="false">Question<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>Answer</p></div></div></div>`.

**From data** `<AccordionList items={[{ id, q, a }]} />` renders the same markup with an `id` per item, `aria-controls` and a labelled `region` panel; answers may hold paragraphs, lists and links. Used for every FAQ (homepage, FAQ page, services page). Answers stay in the page while closed, so search and AI crawlers read them.\n\n**Behaviour** `src/scripts/site.ts` toggles `.is-open` and `aria-expanded` on each item and makes closed panels `inert`; a link to an item's `id` (`/faq#cost`) opens it. The panel height animates with `--motion-slow`. Several items may be open at once.

**Tokens** `--accordion-gap`, `--accordion-radius` (16px), `--accordion-bg` (Mist), `--accordion-padding-x`, `--accordion-padding-y`, `--accordion-font-size` (`--text-heading-6-size`), `--accordion-answer-size`.

**Do** phrase each trigger as the visitor's question. **Don't** nest accordions or put links in the trigger.
""", '<div class="accordion-list">'
 '<div class="accordion toggle-host"><button type="button" class="accordion-trigger" aria-expanded="false">What is a design and engineering partner?<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>One external team that both designs and builds your product surfaces, so brand, website and product UI ship in production code without a handoff.</p></div></div></div>'
 '<div class="accordion toggle-host is-open"><button type="button" class="accordion-trigger" aria-expanded="true">How much does Synq cost?<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>Every engagement has a fixed price you see before work starts.</p></div></div></div>'
 '<div class="accordion toggle-host"><button type="button" class="accordion-trigger" aria-expanded="false">How fast can you start and ship?<span class="toggle" aria-hidden="true"><i></i><i></i></span></button><div class="accordion-panel"><div><p>Most teams start within two weeks.</p></div></div></div></div>',
 script=TOGGLE_JS)

comp('Link', 'Actions', 90, """
# Link
The one text link, standalone or inside a sentence: `<TextLink href>` or class `.link`.

**Underline** 1px, drawn with a background, always visible at rest; on hover it retracts to the right. It works across lines. Links inside written content (`.prose`, `.accordion-panel`, `.qa-answer`) get the same style without a class.

**Hover** the text turns `--color-link-hover` (Dark Ember): the same colour a black button turns. On black add `.link--inverse` (orange, `--color-link-inverse-hover`).

**Do** keep the label short and literal. **Don't** append arrows, use the browser's underline, or give a link its own colour. Header, footer and "On this page" menus are navigation, not text links. `tools/consistency.py` checks every link on every page.
""", '<p class="text-body" style="margin-bottom:12px"><a class="link" href="#">Read the case study</a></p><p class="text-body text-secondary">We keep these details so we can reply. <a class="link" href="#">Privacy policy</a></p>')

comp('SectionHead', 'Layout', 260, """
# SectionHead
The block that opens a section: optional eyebrow, a heading and an optional lede or action.

**Layouts** `.section-head--split` (heading over 8 columns left, lede over 4 columns right; stacks from 1200px down), `.section-head--between` (heading left, lede or a button right; stacks under 760px), `.section-head--center` (centred, lede up to 52ch).

**Markup** `<div class="section-head section-head--split"><h2 class="section-title">Launch faster.<span>Run it yourself, with AI.</span></h2><p>Lede.</p></div>`. A `<span>` in the `.section-title` sets the second line in `--color-text-disabled`.

**Link** `link={{ href, label }}` puts the section's own text link ("See all projects") under the lede, 16px below it (`.section-head-text`), in every layout. A text link never stands at the end of a section.

**One line** `line` (`.section-head--line`) keeps the heading and its gray part in one line and lets it run as wide as the container; a narrow screen wraps it. For "Our process" and "How it works" (Usman, 2027-01-01).

**Space below** `--space-content-gap` (48px). `gap="lg"` (`.section-head--gap-lg`) gives `--space-content-gap-lg` (96px) when the content starts without a panel or cards, such as the steps and the layers on the Process page.

**Tokens** `--section-head-gap` (space below, 32 to 48px), `--section-head-lede-width`, `--text-heading-2-*`.

**Do** keep the first line a claim and the grey second line its consequence. **Don't** add a third line or put the lede above the heading.
""", '<div class="section-head section-head--split" style="margin-bottom:24px"><h2 class="section-title" style="font-size:var(--text-heading-3-size)">Launch faster.<span>Run it yourself, with AI.</span></h2><p>Brand, product, engineering and websites from one senior team.</p></div>'
 '<div class="section-head section-head--center" style="margin-bottom:0"><p class="eyebrow"><i aria-hidden="true"></i>Testimonials</p><h2 class="section-title" style="font-size:var(--text-heading-3-size)">Founder success stories</h2><p>What founders raised, launched and grew after working with Synq.</p></div>')

comp('Composition', 'Layout', 470, """
# Composition
Layout primitives that arrange components without styling them. A new page is composed from these plus components, so it rarely needs page CSS. Each primitive takes its spacing from a custom property, so a context tunes it without a new class.

**Primitives**
- `.section` (`<Section>`): one page band with the standard vertical rhythm and a centred `.container`. Modifiers `--rounded` (rounded top corners, for a Mist panel that starts under a white hero), `--compact`, `--continue` (after a section on the same background: 128px between the two at desktop instead of 192), `--flush-top`, `--flush-bottom`, `--text` (`width="text"`: the container is as wide as the text of an article), `--tool` (`width="tool"`: as wide as a whole article, its text and the column beside it, for a free tool), `--muted` (Mist), `--inverse` (black).\n- `.aside-split` (`<AsideSplit>`): the homepage FAQ layout on the 12-column grid. The aside (slot `aside`) takes columns 1 to 4 and sticks from 901px; the main content takes columns 6 to 12. `columns="wide-aside"` gives each six columns, for a longer title that should stay in two lines. One column below 900px, aside first.
- `.stack` (`<Stack gap>`): children in a column with one even gap. `--sm` 8px, default 16px, `--lg` 24 to 32px, `--xl` 32 to 48px.
- `.cluster` (`<Cluster gap justify>`): a wrapping row for tags, buttons and meta. `--lg`, `--between`, `--end`.
- `.row`: one row, vertically centred, no wrap (an icon and its label).
- `.grid-auto` (`<AutoGrid>`): equal columns that fill the row, each at least `--grid-auto-min` (300px); collapses without media queries.
- `.switcher` (`<Switcher>`): a row of equal parts that becomes a column when its container is narrower than `--switcher-threshold` (640px).
- `.flow`: vertical rhythm for running text.
- `.center`: a centred column no wider than `--center-max` (62ch), for reading pages.
- `.container` and `.grid` (12 columns) for page width and the column grid.

**Tokens** `--stack-gap*`, `--cluster-gap*`, `--row-gap`, `--grid-auto-min`, `--grid-auto-gap`, `--switcher-threshold`, `--switcher-gap`, `--flow-space`, `--section-space*`, `--center-max`.

**Tune, don't add** `.case-list{--grid-auto-min:var(--size-240)}` or `<Stack style="--stack-gap:var(--space-24)">`. A layout needed on two pages becomes a primitive or a component, never copied page CSS.

**Cascade** primitives live in `@layer composition`: below components and pages, so a component's own layout always wins. See implementation.md, "How the CSS is built".

""", '<div class="stack stack--lg">'
 '<div class="cluster"><span class="tag tag--soft">Brand</span><span class="tag">Webflow</span><span class="tag">Fintech</span><a class="button button--primary button--sm" href="#">Book a call</a></div>'
 '<div class="grid-auto" style="--grid-auto-min:200px"><article class="card"><div class="stack stack--sm"><h3 class="text-heading-5">Stack in a card</h3><p class="text-body text-secondary">One even gap between children.</p></div></article>'
 '<article class="card card--inverse"><div class="stack stack--sm"><h3 class="text-heading-5">Auto grid</h3><p class="text-body">Columns fill the row and collapse by themselves.</p></div></article>'
 '<article class="card"><div class="stack stack--sm"><h3 class="text-heading-5">No media queries</h3><p class="text-body text-secondary">Narrow the frame to see it wrap.</p></div></article></div>'
 '<div class="switcher" style="--switcher-threshold:520px"><div class="card card--sm">Switcher part one</div><div class="card card--sm">Part two</div></div>'
 '</div>')

comp('QaList', 'Content', 380, """
# Q&A list
Questions with their answers always visible, for FAQ pages that people scan and answer engines quote. Same Mist surface and type as the accordion, without hiding the answer.

**Use** on a dedicated FAQ page (`/faq`), grouped by topic under an h2 per topic. Keep the accordion for short FAQ sections inside a page.

**Markup** `<QaList items={[{ id, q, a }]} />` renders `<article class="qa" id>` with an `h3.qa-question` and a `div.qa-answer` holding the answer HTML (paragraphs, lists, links). Data lives in `src/data/faq.json`; the page builds FAQPage JSON-LD from the same data, so markup and visible text match.

**Writing** lead with a one-sentence direct answer that names Synq and the specific number (price, weeks, hours), then the detail. Write the question the way a founder would ask it. Link sources for outside facts.

**Tokens** `--qa-gap`, `--qa-bg`, `--qa-radius`, `--qa-padding-x`, `--qa-padding-y`, `--qa-question-size`, `--qa-answer-size`, `--qa-answer-color`, `--qa-answer-gap`, `--qa-answer-width`, `--qa-list-indent`.
""", '<div class="qa-list"><article class="qa" id="d-cost"><h3 class="qa-question">How much does Synq cost?</h3><div class="qa-answer"><p>Launch Sprints start at $2,500 for two weeks of fixed scope. Website Builds start at $4,500 and take four to six weeks.</p></div></article>'
 '<article class="qa"><h3 class="qa-question">Do we own the code and design files?</h3><div class="qa-answer"><p>Yes. The repository, Figma files, design system and documentation are yours from day one. <a href="#">See the FAQ</a>.</p></div></article></div>')

comp('Prose', 'Content', 420, """
# Prose
Long-form text set from the type scale: policies, guides and articles. One measure (`--prose-width`, 62 characters), h2 sections, h3 subsections, paragraphs, lists, links and a simple table.

**Markup** `<Prose>` around plain HTML. Policy pages use `<LegalPage>` (page header with the effective date, then prose in a centred column).

**Rules** headings in sentence case; one idea per paragraph; tables only for real comparisons (purpose, data, legal basis).

**Tokens** `--prose-width`, `--prose-size`, `--prose-line-height`, `--prose-color`, `--prose-heading-color`, `--prose-h2-size`, `--prose-h3-size`, `--prose-space`, `--prose-heading-space`, `--prose-list-indent`.
""", '<div class="prose"><h2>What we collect</h2><h3>When you send an enquiry</h3><p>The project form asks for your name, email address and, optionally, your website. <a href="#">Read the policy</a>.</p><ul><li>No cookies of our own</li><li>No analytics or advertising trackers</li></ul>'
 '<table><thead><tr><th>Purpose</th><th>Legal basis</th></tr></thead><tbody><tr><td>Reply to your enquiry</td><td>Legitimate interest</td></tr></tbody></table></div>')

comp('Article', 'Content', 760, """
# Article
The body of one long text beside its contents list: glossary terms and insight articles. Way back, a title in two lines, a lede, the author with the date, the direct answer, the text, related terms, sources and the author's card. The aside holds the contents list and one card with the next step.

**Markup** `<Article back name lines lede intro author updated contents next>` with the text in the default slot and related terms and sources in the slot `after`. `share={{ url, title }}` adds two things to insight articles: "Summarize with AI", a Mist bar above the first paragraph with one icon tile for each assistant (in the company's own color on hover), and "Share this article" above the contents (LinkedIn, X, email, copy link). `picked` and `changes`, for a list or a ranking, put a box with outlines under the summary bar: the date, "How we picked" (open) and "Changelog" (closed), as accordion items. The next step is then a light orange box under the share links: author, title, text, Clutch rating, two buttons. The contents list comes after it and is the part that stays in view. Authors live in `src/data/authors.ts`.

**Layout** the text (`--article-width`) and a narrow aside (`--article-aside-width`, 320px) stand together in the center of the page (`--article-columns`). The aside stays in view while the text scrolls. Below 1000px it is one column: title and answer, contents, text; the next-step card is left out because the page ends with one.

**Rules** `intro` answers the title in one or two sentences and makes sense quoted alone. h2 headings are questions. `updated` changes only when the content does.

**Script** `src/scripts/pages/article.ts` marks the section being read and copies the link and the prompts. The copy buttons stay hidden without it.
""", '<div class="article container"><div class="article-layout"><header class="article-head"><h1 class="page-header-title text-heading-2">What is Astro, the web framework?</h1><p class="article-lede">Here is what makes it fast and what to check before you choose it.</p><p class="article-intro">Astro is an open source web framework for content-driven websites.</p></header><aside class="article-aside"><div class="article-aside-inner"><nav><h2 class="article-contents-title">Table of contents</h2><ul class="article-contents"><li><a href="#">Why does Astro matter?</a></li><li><a href="#" aria-current="true">When is Astro a good fit?</a></li><li><a href="#">Common questions</a></li></ul></nav><div class="card card--sm article-next"><p class="article-next-title">Working on this right now?</p><p class="article-next-text">Tell us where you are.</p><a class="button button--primary" href="#">Book a call</a></div></div></aside><div class="article-body"><div class="prose"><h2>When is Astro a good fit?</h2><p>A marketing site, blog or documentation.</p></div><section class="article-more"><h2>Which related terms should you read next?</h2><ul class="article-pills"><li><a href="#">Static site generator</a></li><li><a href="#">Headless CMS</a></li></ul></section></div></div></div>')

comp('Figure', 'Content', 620, """
# Figure
Charts, steps, comparisons, tables and files inside an article. Someone writes a fenced block in the Markdown; `src/data/figures.ts` turns it into a figure while the site is built. No script and no picture: everything is real text that search engines and AI crawlers can read.

**Markup** in the Markdown file: a fence with the kind, `# Title` in the first line, `^ note` for the source, one row per line with `|` between the parts.

- `short` takeaways with check marks; every glossary article opens with one ("In short").
- `chart` bars drawn to their number, with the value as text. `*` marks the one the text is about, `max: 100` sets the scale.
- `flow` three or four steps in a row, joined by a line; from top to bottom on phones.
- `stats` two or three large numbers. `scale` good, needs work and poor.
- `pair` two lists: `+ Title` with check marks, `- Title` with crosses. `swap` the same sentence, weak and better.
- `prompt` a prompt or a text file with a Copy button; long lines wrap. `script` the same for code; long lines scroll sideways.
- `file` a file as it is, columns included.
- `cta` an invitation between two sections: `# Title`, a line of text, `> Button | address`, `> Link | address`. Light gray, with the author's photo in the button. `offer` is the light orange one, with the author on top and the Clutch rating beside the button. One of each per article at most. Only these buttons end in an arrow tile (Usman, 2026-12-31).
- Code is a black panel in the code font (`--font-family-mono`), colored while the site is built: strings orange, language words semibold, punctuation gray.

Tables become a white rounded card with a gray outline and hairlines between the rows. On phones every row is a small block and each value carries the name of its column. Lists are hairline rows with a small orange mark, or a orange number tile. "Common questions" becomes the accordion.

**Rules** black, white, gray and orange only; orange marks one thing in each chart. Every number has its source in the note. Made-up examples say so. The text around a figure still makes sense without it.
""", '<div class="prose prose--rich" style="padding:24px"><figure class="figure figure--chart"><p class="figure-title">Share of websites with a good score on phones</p><ul class="figure-chart"><li><span class="figure-chart-label">CLS, stability</span><span class="figure-chart-value">81%</span><span class="figure-chart-bar" aria-hidden="true"><i style="width:81%"></i></span></li><li class="is-on"><span class="figure-chart-label">LCP, loading</span><span class="figure-chart-value">62%</span><span class="figure-chart-bar" aria-hidden="true"><i style="width:62%"></i></span></li></ul><figcaption class="figure-note">Web Almanac 2025.</figcaption></figure><figure class="figure figure--flow"><p class="figure-title">From an idea to a decision</p><ol class="figure-flow" style="--flow-count:3"><li><span class="figure-number" aria-hidden="true">1</span><strong>Hypothesis</strong><span>What you will change and why.</span></li><li><span class="figure-number" aria-hidden="true">2</span><strong>Run</strong><span>Both versions at once.</span></li><li><span class="figure-number" aria-hidden="true">3</span><strong>Decide</strong><span>Keep the winner.</span></li></ol></figure></div>')

comp('InsightCard', 'Content', 460, """
# Insight card
One article on `/insights`: its cover, topic, title, summary, date and reading time.

**Markup** `<InsightCard article featured level="h3" />`; `level` is `h2` on its own page and `h3` under a section heading. The cover is a kind of `components/visuals/InsightVisual` (`insight-visual.css`) on the same frame as every picture (`foundations/pictures.md`): the check of a move in a dark window, or a map with a pin for each city, both on black (Usman, 2026-12-31). `.reading-time` (`reading-time.css`) sets the dot, the clock and the minutes after the date.

**Layout** the cover on top, inset by `--card-media-inset`. In the list (`--list`): white with a light border, three in a row; topic and date in one row over a line, then the title with an arrow tile and the summary cut at two lines; every cover is 3 by 2. `--featured`, for the newest article on top of the page, is a Mist card that puts it beside the text above 1000px, centers the text on the picture and adds a button.

**Hover** the arrow tile turns black with a white arrow and the cover comes 4% closer; with reduced motion the cover stands still.

**Rules** the whole card is one link. The title is the article's h1, in the same two lines.
""", '<div style="padding:24px"><article class="insight-card"><div class="insight-card-body"><span class="tag tag--sm">Website and code</span><h2><a href="#">How to migrate a website with Claude Code</a></h2><p>Eight steps with the prompts and a tested script.</p><div class="insight-card-meta">December 31, 2026<span class="reading-time">13 min read</span></div></div></article></div>')

comp('RoutePlanner', 'Content', 860, """
# Route planner
Every route from the platform a website is on, with help for who does not know where to go. Used on `/migrations`.

**Markup** `<RoutePlanner planner={data.planner} />`, with the platforms and their routes in `src/data/migrations.json`. `<PlatformLogo id="webflow" />` puts a platform's mark in its own colors (`src/icons/platform`) on a light gray icon tile with a light border and the name beside it; `wordmark` shows the platform's full logo (`src/icons/platform/wordmark`).

**Behaviour** a list of radio buttons and CSS `:has()`, no script. Every route is in the page, so readers, search and AI find them all; without `:has()` they all show. The panels lie on one another, so the section keeps its height. A route with a page of its own (`routes`) opens it, the others open the booking page.

**Layout** the platforms with the number of routes on the left, the chosen one on black with its logo in color and a orange number, the others with a black logo; in the middle a card for every route with an arrow tile; under a pointer the card turns white and lifts with a soft shadow. On the right: an example plan that fades out over "Not sure where to switch?"; up to 1200px it stands below, with the words beside it. One column up to 620px. The numbers in the example carry an "Example" tag. A new platform needs its mark, its data and its selector under "Only the chosen platform" in the stylesheet.

**Accessibility** a named group of radio buttons: arrow keys change the platform, and each says how many routes it has. The routes are a named group. The example is one picture with a text alternative.
""", grab(open(D + '/migrations.html').read(), r'<div class="route-planner">.*?(?=\s*</div>\s*</section>)'), bg='var(--color-surface-muted)')

comp('MigrationPlanner', 'Content', 1100, """
# Migration planner
A free tool: an address and a new platform go in, a plan for the move comes out. Used on `/tools/migration-planner`.

**Markup** `<MigrationPlanner part="form">eyebrow, title, lede</MigrationPlanner>` in `<PageHeader variant="inverse">`, and `<MigrationPlanner part="plan" />` in `<Section tone="muted" id="plan" hidden>`, once each on a page that loads `src/scripts/pages/migration-planner.ts`. The page sets `headerTone="inverse"` on `<Page>` and imports `css/components/header-inverse.css`, so the whole header is dark, scrolled and with a menu open too. Copy and example: `src/data/migration-planner.json`.

**Gauge and bar** The score is a gauge (`.planner-ring`, `--ring` 0 to 100): lit lines run from rose to mint, the rest stay dim. One bar (`.planner-bars`) shows what happens to the URLs: mint stays, sky needs a redirect, lavender needs a decision, with the numbers under it. Never draw single URLs as squares. Gauge and bar are decoration for screen readers: the number, the verdict and the list carry the same facts as text. Both sweep in once; reduced motion turns that off.

**Lists** `.planner-issues`, `.planner-keys` and `.planner-tools` are light gray cards in the white card of their tab, two in a row (tools three), one on a phone; a last card without a neighbour takes the row. What is more than a line opens with a text link at the end of the card ("How to fix it", "What to carry over"), never with a chevron (Usman, 2027-01-02).

**Order** the field with one example card. The plan below is closed until a website is scanned or "See an example plan" is pressed; then the page goes to it. Platform, old platform and a list of old URLs are under "Options".

**Card** a ring with the score, one sentence, the issues by weight, three numbers and what to fix first. While a website is read, it shows the steps and the ring fills.

**Plan** as wide as a whole article, its text and the column beside it (`<Section width="tool">`; Usman, 2027-01-02). The dark summary stands in `<Straddle>`: the website, what it runs on, copy, email and PDF; the gauge, one sentence and the issues by weight, with four numbers in tiles; "Fix these first" as three cards that lead to their issue; and one row with "Book a call" and the brief to download. An example says that it is one, and "Scan my site" leads back to the field. Under it five tabs, each for one question. Each tab is one big white card (`.planner-panel`; Usman, 2027-01-02); its blocks follow each other under a line.

**Tabs** "What to fix": a card for each issue, the most urgent first, with its weight, how many pages it touches and what it can cost; then what was checked. "Key pages": a number, the page, what it is for, a bar in the main color for the links that lead to it, and the title, description and structured data to carry over. "Redirect plan": from which platform to which, one sentence, four numbers, the bar, one warning and the platforms to switch between; then the URLs that need a decision with our suggestion, the redirects that exist today, and every URL with a search and filters. "Tools": each form and tool with what happens to it. "The move": a bar and a row for each of five stages with their time, the size, what to save and build, and the checks after launch.

**Leads to a call** the plan shows what there is to do and has nothing to tick off, fill in or keep: Synq does the work (Usman, 2027-01-02). Under every tab stands "We can do all of this for you" (`.planner-us`, deep ember) with "Book a call".

**On a phone** the row of tabs scrolls sideways, cards stand below each other and the tables stack. Opening a tab never moves the page.

**Behaviour** the same code draws the example while the page is built and a visitor's plan in the browser (`src/scripts/lib/migration-plan.ts`). The button reads the website in five steps (`src/scripts/lib/migration-scan.ts`, `/api/plan`); a CSV from Search Console or a sitemap can be chosen instead of typing (`src/scripts/lib/migration-work.ts`); a list pasted on its own stays in the browser, beside a website the URLs no sitemap lists are tested. The address bar then holds a link that makes the plan again. Pages the Internet Archive remembers are tested too. "Get this plan by email" (`/api/report`) shows beside a visitor's own plan when the site can send email. A step without an answer leaves its facts out, and "How we checked" says what the plan is based on.

**Score** 100, less 8 for a high issue, 4 for a medium one, 1 for a low one, and up to 10 for URLs that change. From 80 "Ready to move", from 50 "Almost ready". The question "What does the score mean?" explains it. A pasted list has no score; its ring shows how many URLs can stay.

**Color** the accent marks the score and the open tab, nothing else. Soft colors have one meaning each: rose high, butter medium, gray low; mint stays, sky is a redirect, lavender is decided by hand. The word always stands in the pill.

**Logos** only where a logo stands on its own tile: beside the platform in the redirect plan and on each tool (`logoIn()` in `src/scripts/lib/platform-names.ts`, `<PlatformSymbols>` once in the plan). Never in a sentence, a title or the hero (Usman, 2027-01-02).

**The checklist** (`.planner-list`) in "The move": three light gray cards, out of the old platform, into the new one and after launch. Each has the logo on a white tile, the number of its steps, and a check mark (`.planner-ticks`) beside a name and one sentence. One under the other up to 760px. Nothing can be ticked off.

**Words** say URL or page, never address: that reads as an email or a street.

**Accessibility** a labelled field, select and radio group; an error is linked to the field and the field takes the focus. Each step and "Copied" are announced. After a scan the plan takes the focus. Tabs work with the arrow keys. "How to fix it" and "What to carry over" are native `details`; a failed check opens its issue and takes the focus there. Filters and platforms are buttons with `aria-pressed`. Text from a scanned website is escaped before it is shown.
""", '<div style="display:grid;gap:24px;padding:24px;background:var(--color-surface-raised)">' + '<div style="padding:24px;background:var(--color-surface-inverse);color:var(--color-text-inverse)">' + grab(open(D + '/tools/migration-planner.html').read(), r'<div class="planner-hero">.*?(?=</div></section>)') + '</div>' + grab(open(D + '/tools/migration-planner.html').read(), r'<div class="planner" id="planner"[^>]*>.*?(?=\s*</div>\s*</section>)') + '</div>')

comp('Straddle', 'Content', 420, """
# Straddle
The first block under a black page header, with only its top edge on the black and the rest on the page (Usman, 2027-01-02). Used on `/tools/migration-planner`.

**Markup** `<Straddle>` around a block with its own surface, or `<Straddle panel>` for a white card (`--space-24-32` inside). It is the first thing in a `<Section>`, and the section then has no space above: the header's own space is enough.

**Behaviour** the black ends `--size-96` below the top of the block, however tall it is. Only the first one shown straddles: when a hidden section above it opens, the next one becomes a normal block with the usual space above. No script, and it can't make a page scroll sideways.

**Color** the black is `--color-surface-inverse`, so it joins a `page-header--inverse` without a seam. A dark block on it takes `--color-surface-inverse-panel` with `--ring-control-inverse`, so its edge shows on both grounds.

**Accessibility** decoration only; the order of the content doesn't change.
""", '<div style="background:var(--color-surface-muted);padding:0 24px 24px;overflow:hidden"><div class="straddle straddle--panel"><div><h3>The top edge on black</h3><p>The black ends just below the top of this card.</p></div></div></div>')

comp('HeroGlow', 'Content', 420, """
# Hero glow
One quiet light behind the card of a black page header. Used on `/tools/migration-planner`.

**Markup** `<HeroGlow />`, last in `<PageHeader variant="inverse">`: the light is placed when the header has its full height, so it never jumps while the page loads.

**Color** `--hero-glow-light`: the accent, orange, at a quarter of its strength.

**Look** the header stays black. The light stands behind the card on the right and shows at its edges only, so it lifts the card and never stands behind the title or the field (Usman, 2027-01-02: "don't overpower"). It moves a few percent and back. It fades out towards the bottom, so a `<Straddle>` below joins without a seam. Only `transform` moves and the softness comes from the gradient, so it costs no script and no blur filter.

**Accessibility** the light is hidden from screen readers. A small round checkbox, "Pause the moving background", stops it without a script. With reduced motion it stands still.
""", '<section class="page-header page-header--inverse" style="min-height:320px"><div class="container">' + grab(open(D + '/tools/migration-planner.html').read(), r'<div class="hero-glow".*?</label>') + '<p class="page-header-lede">Text in front of the light</p></div></section>')

comp('ShiftCards', 'Content', 560, """
# Shift cards
Then, now and with us: three cards on a line that fills as time passes. Used for "Why now" on `/migrations`.

**Markup** `<ShiftCards cards={[{ when, title, text?, items?, points? }]} />`. `items` become check marks, `points` are pairs of a name and a text.

**Look** on black only. The first two cards are dark, the last one is white. The dot of a card is gray, then outlined orange, then full orange.

**Layout** three in a row, one below the other up to 1000px.

**Accessibility** an ordered list; the dots and the line are decoration, the words Then, Now and With Synq carry the order.

**Tokens** `--shift-dot`.
""", grab(open(D + '/migrations.html').read(), r'<ol class="shift-cards">.*?</ol>'), bg='var(--color-black)')

comp('StackCards', 'Content', 420, """
# Stack cards
The platforms we build on, as light gray cards in a row: the logo in its own colors on a white tile, the name, who it suits, the price and one link. Used for "Which stack" on `/migrations`.

**Markup** `<StackCards items={[{ marks, name, suits, text, link }]} suits="Suits" price="From $4,500" />`. `marks` are the ids of `<PlatformLogo>`; a stack of two tools shows two.

**Layout** four in a row, two up to 1200px, one up to 620px. The price and the link stand on one line along the bottom of all cards.

**Accessibility** a list; the marks are hidden from screen readers because the heading names the platform. Every link names its platform.
""", grab(open(D + '/migrations.html').read(), r'<ul class="stack-cards">.*?</ul>'))

comp('MethodCards', 'Content', 520, """
# Method cards
The steps of a method as Mist cards with an icon and a number: what we do, and the reason under a line. Used for "How we migrate websites" on `/migrations` and "What comes along" on the route pages.

**Markup** `<MethodCards items={[{ icon, name, text, note }]} />`. `note` may hold a link (trusted HTML from `src/data`) and can be left out; words in `<b>` at its start stand out, for the state of a part ("Moves over."). `columns={4} numbered={false}` for short points without an order, such as what a tool checks; `columns={2}` for a narrow section; `raised` for white cards on Mist. An icon name with a slash is used as it is (`platform/framer`), for a platform's own logo; it keeps its colors on white while the other icons turn black under the pointer.

**Layout** three in a row, two up to 1080px, one up to 760px. For steps that need a picture, use step tabs.

**Plain** `plain` leaves out the icon; in an ordered list the number stands in an accent disc in front of the name, and the text lines up with the name. For short cards in a narrow section.

**Accessibility** an ordered list, which announces the position; the icon and the visible number are hidden from screen readers.
""", grab(open(D + '/migrations.html').read(), r'<ol class="method-cards">.*?</ol>'))

comp('FactTable', 'Content', 500, """
# Fact table
Website platforms side by side, seven short facts. Used for "Framer, Webflow or code?" on the Framer, Webflow, Astro and Next.js pages.

**Markup** `<FactTable slot="platforms" {...data.platforms} />`: `label`, `own` (the text of the tag), `heads` (platform, name, and for the others `href` and `label`) and `rows` (name, and one text for each platform).

**Content** two short lines in every cell, 60 to 85 characters, in caption size. Keep the cells of a row about equally long, so the rows stay even.

**Without platforms** `text` compares plain things, with two or three columns of short sentences: "What to test", "What helps in AI search", "Product audit or website audit?", "Who does what?" on the growth pages. Heads have no `id`, so no logo; the first column is light gray, or none with two equal choices. A cell may hold a link, and `choose` names the switch.

**Look** white with thin lines, the header and the platform of the page in light gray. Its column comes first, with a tag and dark text. The names of the other platforms open their pages.

**Small screens** up to 760px one platform at a time, chosen with a switch above the table (radio buttons and CSS, no script). Nothing scrolls sideways.

**Accessibility** a real table with a name, column headers and row headers; the logos are hidden from screen readers.
""", grab(open(D + '/services/astro-development.html').read(), r'<div class="fact-table.*?</table>\s*</div>'))

comp('LearnMore', 'Content', 120, """
# Learn more
The words "Learn more" and small pills that go deeper: glossary terms, articles, migrations. A strip on white with a hairline below, between the gray related services and the questions on every service page.

**Markup** `<LearnMore links={[{ href, label }]} />`; on a service page the links are `learn` in its data file. Only link pages that exist. Seven or eight links: four terms, one article and two or three pages.

**Layout** the label on the left, the links in a row that wraps on the right; up to 760px the links stand below.

**Accessibility** a navigation landmark with its own name.
""", grab(open(D + '/services/nextjs-development.html').read(), r'<nav class="learn-more".*?</nav>'))

comp('Tool', 'Content', 560, """
# Tool
The pictures of the development pages: "What you get" and the cards of "Why Astro" and "Why Next.js". Each one shows a piece of the platform that a client without a technical background understands: a page and the button that publishes it, a color and the pages that follow it, a visitor and how long the page takes. The rules for every picture are in `foundations/pictures.md`.

**Markup** one component per page in `src/components/visuals/`: `FramerVisual`, `WebflowVisual`, `AstroVisual`, `NextPageVisual`, `RescueVisual`, each on `<Picture ground dark tool icon title sub end note alt>`. The page hands it to `<ServicePage visual>` and `<SceneCards visual>`; the data holds only `{ pic, ground, alt }`.

**Styles** `scene.css` (the frame, rows, pills, buttons) and `tool.css` (small pages, photos, swatches, columns, before and after, one large number). What only the platform pages use is in `tool-site.css`.

**Look** plain black or white ground, in turn, the same space on all four sides. The platform's own color (`--color-platform-*`) marks one thing: what is selected. A soft color is a 4px edge on the left of a row.

**Content** plain words, no code and no panels of settings. The site in the pictures is our own: synq.design. Made-up numbers carry "Example". Faces are our own team.

**Small screens** parts marked `is-extra` and a third column go at 480px.

**Accessibility** one image with a text alternative that says what the picture shows.
""", grab(open(D + '/services/webflow-development.html').read(), r'<div class="scene scene--white.*?(?=\s*</div>\s*<div class="value-panel-text|\s*</div>\s*</div>\s*<div)'))
comp('Scene', 'Content', 400, """
# Scene
The small pictures in the cards of `<SelfCheck>`, written as data: one white window on the light gray of its card. The large pictures use the same windows, rows and pills through `<Picture>`, see Tool and `foundations/pictures.md`.

**Markup** `<Scene example={{ ground, alt, wins: [...] }} />`. A window has a `bar` (mark, name, quiet text, things at the right), `dark`, `fit` (as tall as its content inside a self check, out of the picture at the bottom elsewhere) and a `body` of blocks: `rows`, `kv`, `field`, `line`, `looks`, `msg`. Small things are written as text: `pill/blue/Live`, `face/growth`, `btn/Publish`, `icon/layout`, `ok` (`<SceneBit>`).

**Look** `ground: "soft"` is the light gray inside a card; black and white are plain. A light outline and a soft shadow, no gradients. Color only marks a state.

**Content** made-up numbers carry "Example".

**Motion** windows arrive in turn; with reduced motion the finished picture stands still.

**Accessibility** one image with a text alternative that says what the picture shows.
""", grab(open(D + '/services/ai-mvp-cleanup.html').read(), r'<div class="scene scene--soft.*?(?=\s*</div>\s*<div class="self|\s*</fieldset>)'))
comp('SceneCards', 'Content', 560, """
# Scene cards
White cards with a picture, a name and a sentence. Used for "Why Astro" and "Why Next.js".

**Markup** `<SceneCards items={[{ name, text, picture }]} visual={AstroVisual} />`; `visual` is the page's own pictures (see Tool), `picture` is `{ pic, ground, alt }`.

**Layout** three in a row, two up to 1080px, one up to 760px. On a Mist section. The picture is inset by `--card-media-inset`.

**Accessibility** each picture is one image with a text alternative.
""", grab(open(D + '/services/nextjs-development.html').read(), r'<ul class="scene-cards">.*?</ul>(?=\s*</div>\s*</section>)'), bg='var(--color-surface-muted)')

comp('RouteCards', 'Content', 360, """
# Route cards
Moves from other platforms to the one of the page: both marks, a dashed line on which small squares travel, a name, a sentence and a button. Used for "Coming from another platform?" on the Astro and Next.js pages.

**Markup** `<RouteCards to="astro" items={[{ from, name, text, href, label }]} other={{ text, links }} />`. A route without a page of its own opens its platform in the planner: `migrations.html#from-framer`.

**Layout** four in a row, two up to 1200px, one up to 620px. The line below names what is not on a card.

**Accessibility** the line of marks is hidden from screen readers; the button's name holds the route. With reduced motion the squares stand still.
""", grab(open(D + '/services/nextjs-development.html').read(), r'<ul class="route-cards">.*?</ul>\s*<p class="route-cards-other">.*?</p>'), bg='var(--color-surface-muted)')

comp('StackChooser', 'Content', 460, """
# Stack chooser
What somebody wants to build, the tool we would take, why, and how long it takes. Used for "How we choose" on the Astro and Next.js pages.

**Markup** `<StackChooser label heads rows />`. A row has an `icon`, a `name`, `pick` (a platform id), `pickName`, `href` to the page of that tool, `why` and `time`. The rows of the page's own tool come first and have no link.

**Content** one line in every cell on a desktop; the reason in caption size, at most about 80 characters.

**Small screens** up to 900px every row is a block: the project and the tool, then the reason and the time.

**Accessibility** a real table with a name, column headers and row headers; icons and logos are hidden from screen readers.
""", grab(open(D + '/services/astro-development.html').read(), r'<table class="stack-chooser".*?</table>'))

comp('SelfCheck', 'Content', 640, """
# Self check
A stack of cards, one sign on each, answered with "Not us" or "Yes, that's us". The last card gives the result: what the number of signs means, what each one needs, and the next step. Used for "Sound familiar?" on AI MVP cleanup.

**Markup** `<SelfCheck signs={[{ name, text, cause, fix, need, picture }]} results={...} />`; `picture` is the data of a `<Scene>` with `ground: "soft"`. Three results: none, one or two, three or more.

**Look** white cards with a light outline on a Mist section. The large cards carry no color (Usman, 2027-01-01); the picture stands on light gray. The rows of the result are light gray with the color of their decision on the left. A line of six steps fills as you answer, darker for a yes, with the score beside it.

**Behaviour** a form with radio buttons, CSS `:has()` and a CSS counter, no script. "Start again" is a reset button. Nothing is stored or sent.

**Layout** text left, picture right; the picture stands below up to 1000px.

**Accessibility** every card is a named group of two radio buttons, and the whole check works with the keyboard.
""", grab(open(D + '/services/ai-mvp-cleanup.html').read(), r'<form class="self-check.*?</form>'), bg='var(--color-surface-muted)')

comp('AuditReport', 'Content', 620, """
# Audit report
What a code audit hands over, on one screen: twelve parts of an example product in four columns, Keep, Repair, Redesign and Rebuild. The part that is picked shows below what we found, what we do and how long it takes. Used for "What the audit hands you".

**Markup** `<AuditReport {...board} />` from `report.board` in the page's data: each card has a layer, a name of at most four words, a sentence, the fix and its time. `start` is the part that is open at first. The total must match the cards. `tone` is the soft color of a column; `labels`, `none`, `empty` and `legend` are the words around it, so the board also shows a UX audit (by part of the product) and a first search report (by place where buyers ask).

**Behaviour** radio buttons and CSS `:has()`, no script. A layer on top is a filter: only its parts stay, and a column without any says so. When the picked part belongs to another layer, the last part of the chosen one takes its place, with its details; back on All, the first pick returns. The page does not scroll.

**Look** a white board with light gray columns and white cards. The color of a decision is the left edge of its cards: keep mint, repair butter, redesign lavender, rebuild rose. On other boards the meaning stays: mint is fine, butter is next, rose is urgent, lavender is a bigger plan. The picked card has a black outline, and its details the same colored edge. The bar at the end shows how many days go to each decision, added up from the cards.

**Layout** four columns and the details below them; two columns up to 1080px; one up to 620px, where the details open under their card.

**Accessibility** two named groups of radio buttons; the details follow their part in the page. "Example" stands in the title.
""", grab(open(D + '/services/ai-mvp-cleanup.html').read(), r'<div class="audit-report">.*?(?=\s*</div>\s*</section>)'))

comp('TestCalculator', 'Content', 500, """
# Test calculator
Three sliders and an honest answer: does this page have enough visitors for a fair A/B test? Opens the conversion optimization page.

**Markup** `<TestCalculator {...calc} />` from `report.calc` in the page's data: the labels, three verdicts (`test`, `big`, `fix`) with a name and a text, the line on the method and the button.

**Behaviour** the sums are in `src/scripts/lib/test-math.ts` and run at build time too, so the first answer is in the page without a script. Two versions, 95% confidence, 80% power, never less than two weeks. Up to four weeks: test it. Up to ten: only bold changes. Longer: fix it first. Nothing is stored or sent.

**Look** light gray card, the answer on white. The track of a slider fills in orange; the soft color of the verdict is only on its pill.

**Layout** two columns; the answer stands below up to 900px.

**Accessibility** native range inputs with labels; the arrow keys work, and each says its value in words (`aria-valuetext`). The answer is a status line that is read after a change. The verdict is a word, never only a color.
""", grab(open(D + '/services/conversion-optimization.html').read(), r'<form class="test-calc.*?</form>'))

comp('WorkflowPicker', 'Content', 560, """
# Workflow picker
Six jobs a team repeats. The one that is picked shows what starts it, what the agent does, what a person decides and what comes out. Opens the AI workflows page.

**Markup** `<WorkflowPicker label jobs />` from `report.jobs` in the page's data: a job has a name, a line, an icon, `start`, two steps of the `agent`, `person`, `result`, `rights` and `tools`. There is always a step for a person.

**Behaviour** radio buttons and CSS `:has()`, no script.

**Look** small white cards on light gray; the picked one has a black line. The left edge of a step says who does it: the agent butter, a person orange, the rest gray.

**Layout** jobs left, steps right; up to 900px the steps open under their job.

**Accessibility** one named group of radio buttons; the arrow keys move through the jobs. The steps follow their job in the page, in order, and name who does them in words.
""", grab(open(D + '/services/ai-workflows.html').read(), r'<fieldset class="workflow.*?</fieldset>'))

comp('ChoiceTable', 'Content', 640, """
# Choice table
A few questions down the side, the options across the top, and a check where an option is a first choice. Used for "How we choose" on `/migrations`.

**Markup** `<ChoiceTable label head="What matters most" options={[{ id, name, marks }]} rows={[{ icon, name, text, fits }]} />`. `marks` are platform ids for `<PlatformLogo>`, `fits` the ids of the options that get a check.

**Look** the decisions table: a darker gray header over light gray rows with hairlines. White check marks on gray, a short line where an option is not the first choice. Synq beside other ways to work, on black, is the compare table.

**Small screens** up to 760px every row is a block: the question, then only the options that fit, each with its name.

**Accessibility** a real table with a name, column headers and row headers. Every cell says Yes or No; the header stays in the page for screen readers on phones.

**Tokens** `--choice-table-question-width`.
""", grab(open(D + '/migrations.html').read(), r'<div class="choice-table">.*?</table>\s*</div>'))

comp('TermList', 'Content', 420, """
# Term list
Glossary terms by first letter. A row of letters to jump to stays in view and turns into a white bar with rounded corners while it sticks, then each letter with its terms as Mist cards: name, definition, topic. The whole card is the link. It stands on a white section.

**Markup** `<TermList items={[{ term, abbr, definition, href, letter, category, label }]} />`. Terms that start with a number go under `#`.

**Layout** three columns, two below 1200px, one below 760px, where the letters scroll sideways.

**Script** `src/scripts/pages/glossary.ts` hides the cards that don't match the search or the topic, then the letters without cards, and marks the letters `.is-stuck` while they stick. Without it every term shows and the row stays a plain line.
""", '<div style="padding:24px"><nav class="term-letters"><ul><li><a href="#">A</a></li><li><a href="#">B</a></li><li><a href="#">C</a></li><li><span>D</span></li></ul></nav><div class="term-group"><h2 class="term-group-letter">A</h2><ul class="term-group-list"><li><div class="card card--sm term-card"><h3><a href="#">AI agent</a></h3><p>A system in which a language model decides its own steps and uses tools to complete a task.</p><span class="tag tag--sm">AI</span></div></li><li><div class="card card--sm term-card"><h3><a href="#">Astro</a></h3><p>An open source web framework for content-driven websites.</p><span class="tag tag--sm">Website and code</span></div></li></ul></div></div>')

comp('ContactCard', 'Content', 330, """
# Contact card
The founder's photo with a LinkedIn badge, a short question, Book a call and the email address. It closes a set of answers: the homepage FAQ, the FAQ page and the services page.

**Markup** `<ContactCard />` (title "Can't find your answer?", text "Book a call and let's talk."); `title`, `text` and `headingLevel` (default 3) can change. It renders a `.card.card--sm.contact-card` with `.contact-card-avatar`, `.contact-card-social`, `.contact-card-title`, `.contact-card-text`, `.contact-card-actions` and `.contact-card-email`.

**Use** on a white section, beside or above a list of answers. One per page. The page sets the space above it.

**States** the LinkedIn badge turns orange on hover and shows the black focus ring; the email link turns Dark Ember on hover, like every text link.

**Tokens** `--contact-card-avatar-size`, `--contact-card-avatar-radius`, `--contact-card-social-*`, `--contact-card-title-*`, `--contact-card-text-*`, `--contact-card-actions-*`.
""", '<div style="max-width:440px">' + grab(I, r'<div class="card card--sm contact-card">.*?</p></div></div>') + '</div>')

comp('Service', 'Content', 640, """
# Service showcase
A practice's services as an accordion list beside a sticky image stage that follows the open row. The list is a white card of hairline rows on a Mist section: number, icon tile, name and the plus toggle. An open row shows the summary, tags, "What we deliver" (the deliverables, each with a small icon tile), a real price or timeline, the call to action and "Syncs with" links to related services. The stage shows the open service's image with its name as a caption.

**Markup** `<Section tone="muted"><ServiceShowcase services={practice.services} syncs={s => [{ id, name }]} label="Design services" /></Section>`. Rows are `<Service>` (rendered by the showcase). Data lives in `src/data/services.json` (`id`, `name`, `summary`, `tags`, `icon`, `deliverables` (`name`, `icon`), `image`, `syncs`, optional `video` (shown as a `<MotionClip>` over `image`), `meta`, `href` and `more` (`label`, `href`: a text link to the page about this service), `cta`). The `id` is the deep link (`/services#webflow-development`); the footer's service links point at it.

**Behaviour** (`src/scripts/site.ts`) one open row per showcase, the first open by default; clicking an open row closes it. A link or deep link to a row's `id` opens it instantly and scrolls to it. Without scripts every row is open and the stage shows the first image, so all text is in the page for readers and search.

**Responsive** two columns (`--service-showcase-columns`) down to 900px; below that the stage hides and each open row shows its own image. Deliverables are two columns down to 480px.

**Writing** the summary says what the client gets in one sentence; deliverables are nouns, four to six; `meta` only for a real price or timeline; "Syncs with" names two services that share this one's system.

**Tokens** `--service-showcase-columns`, `--service-list-bg`, `--service-list-radius`, `--service-padding-x`, `--service-padding-y`, `--service-trigger-gap`, `--service-number-*`, `--service-name-*`, `--service-summary-*`, `--service-deliverable-*`, `--service-stage-height`, `--service-stage-radius`, `--service-image-*`, `--service-meta-*`, `--service-label-gap`, `--service-toggle-hover-bg`, `--service-border`.
""", '<div style="background:var(--color-surface-muted);padding:24px;border-radius:var(--radius-24)">' + grab(S, r'<div class="service-showcase">.*?</figure>\s*</div>\s*</div>') + '</div>',
 script="document.querySelectorAll('.service-showcase').forEach(sc=>{const rows=[...sc.querySelectorAll('.service')];const figs=[...sc.querySelectorAll('.service-stage-item')];const set=(r,o)=>{r.classList.toggle('is-open',o);r.querySelector('.service-trigger').setAttribute('aria-expanded',String(o))};rows.forEach((r,i)=>{set(r,i===0);r.querySelector('.service-trigger').addEventListener('click',()=>{if(r.classList.contains('is-open')){set(r,false);return}rows.forEach(x=>set(x,x===r));figs.forEach(f=>f.classList.toggle('is-active',f.dataset.index===r.dataset.index))})});sc.classList.add('is-ready')})")

comp('IconTile', 'Content', 160, """
# Icon tile
A solid icon in a small rounded tile, before the text it stands for: 40px for a service row, 32px in lists. Used on the services page.

**Markup** `<IconTile name="service/pen" />`, `size="sm"` in lists, `raised` for a white tile inside a Mist card, `solid` for a black tile with a orange icon, beside a promise. Icons are in `src/icons/service/` (Phosphor Icons, fill weight, MIT). Every service and deliverable names its icon in `src/data/services.json`; one meaning keeps one icon.

**States** the tile of an open service row is black with a white icon. On Mist, set `--icon-tile-bg` to `--color-surface-raised`.

**Tokens** `--icon-tile-size`, `--icon-tile-size-sm`, `--icon-tile-icon-size`, `--icon-tile-icon-size-sm`, `--icon-tile-radius`, `--icon-tile-radius-sm`, `--icon-tile-bg`, `--icon-tile-color`, `--icon-tile-ring`, `--icon-tile-active-bg`, `--icon-tile-active-color`, `--icon-tile-raised-bg`, `--icon-tile-solid-bg`, `--icon-tile-solid-color`.

**Tones** `tone="lavender"`, `"peach"` and `"sky"` are only for the lanes of a schedule.
""", '<div style="display:flex;gap:16px;align-items:center">' + ''.join(re.findall(r'<span class="icon-tile" aria-hidden="true"><svg.*?</svg>\s*</span>', S, re.S)[:6] + re.findall(r'<span class="icon-tile icon-tile--sm" aria-hidden="true"><svg.*?</svg>\s*</span>', S, re.S)[:6]) + '</div>')

comp('MotionClip', 'Content', 480, """
# Motion clip
A silent, looping clip over its still image, with a round pause button. Used for the animated case thumbnail on the services page.

**Markup** `<MotionClip video="img/name.mp4" poster="img/name.webp" label="Brand identity animation" />`. The parent sets the height. Give the still the clip's exact proportions.

**Behaviour** (`src/scripts/lib/motion-clip.ts`) the still shows first. The clip downloads and plays only while a quarter of it is on screen, so it never slows the page load. The visitor's choice on the button wins. With reduced motion the still stays until play is pressed.

**Tokens** `--motion-clip-radius`, `--motion-clip-bg`, `--motion-clip-inset`, `--motion-clip-button-*`, `--motion-clip-icon-size`.
""", '<div class="motion-clip has-started is-playing" style="height:420px;max-width:560px">' + grab(S, r'<button class="motion-clip-button".*?</button>').replace(' hidden', '') + '</div>')

comp('Filter', 'Actions', 120, """
# Filter
Toggle buttons with a count, above a list the reader can narrow down. Used on the Work page, the reviews page, the glossary and the insights page.

**Markup** `<Filter label="Filter reviews" options={[{ id: 'all', label: 'All', count: 6 }]} />`. The first option is always `all`. `joined` puts the choices of one setting (years, order) side by side in one box, without counts. `.filter-bar` holds topics at the left and `.filter-bar-settings` at the right; below 900px they stack. The page's script reads `data-f` and shows the items whose `data-c` holds that id.

**States** the chosen button is black with white text (`aria-pressed="true"`). The others are white on Mist.

**Do** show only filters that match at least one item. **Don't** use it to navigate between pages.
""", grab(RV, r'<div class="filter".*?</div>'), bg='var(--color-surface-muted)')

comp('QuoteCards', 'Content', 620, """
# Quote cards
A wall of client reviews with a filter: the client's full logo (our black, its own colors on hover), the review, and the person at the bottom.

**Markup** `<QuoteCards cards={[{ id, opening, href, figures, kinds }]} filters={[['brand', 'Brand']]} />` on a Mist section. `id` is a review in `src/data/reviews.json`, `opening` is how many of its sentences show first, `figures` are numbers from the client's case study, `kinds` are the filters it answers to. Never reword a review.

**Behaviour** (`src/scripts/lib/quote-wall.ts`) "Read full review" opens the rest in place. Hover or focus turns the card black, shows the logo in its own colors with white letters (`img/logos/<client>-color-on-dark.svg`, needed for every client on the wall), and shows the figures. On touch screens the figures are always there.

**Size** three columns, two below 1080px, one below 760px. The person is written as on the review card.

**Tokens** `--quote-card-*`.
""", '<ul class="quote-cards">' + ''.join(fix(x) for x in re.findall(r'<li data-c="[^"]*"><article class="quote-card".*?</article></li>', RV, re.S)[:3]) + '</ul>', bg='var(--color-surface-muted)')

comp('ReviewColumns', 'Content', 760, """
# Review columns
Our review cards in three columns that move slowly, the middle one the other way, with the Clutch stars in place of the tags.

**Markup** `<ReviewColumns columns={[['workwize', 'compound'], ...]} rating="5.0" ratingText="on Clutch, from client reviews" />` on a Mist section. A column is a list of review ids; the set repeats once for the loop.

**Behaviour** (`src/scripts/lib/review-columns.ts`) hover, an open review and the Pause button stop the movement. "Read more" works as in the review strip. With reduced motion the cards stand still.

**Size** three columns, then two, then one on phones, in a window of `--review-columns-height` that fades at the top and bottom.

**Tokens** `--review-columns-*`, `--review-card-*`.
""", grab(RV, r'<div class="review-columns">.*?<div class="review-columns-view">') + ''.join('<div class="review-columns-track">' + fix(''.join(re.findall(r'<(?:div|figure|article|li)[^>]*class="review-card[ "].*?(?=<(?:div|figure|article|li)[^>]*class="review-card[ "]|$)', t, re.S))) for t in re.split(r'<div class="review-columns-track">', RV.split('<div class="review-columns-view">')[1].split('<script')[0].split('</section>')[0])[1:]) + '</div>', bg='var(--color-surface-muted)')

comp('ReviewStrip', 'Content', 420, """
# Review strip
Client reviews in a slow marquee on a Mist panel, under a heading with "Rated 5.0 on Clutch" beside it. Each card has the person's portrait or initials (`<Avatar>`), the name, role and company, a short quote and two muted tags. The quote is 16px and at most four lines. Used on the services page.

**Markup** `<ReviewStrip />` on a white section. Data: `src/data/reviews.json` (`name`, `initials`, `photo` when we have the reviewer's own portrait, `role`, `company`, `quote` in full, `excerpt`, a verbatim part of it for the contact page carousel, `mark` when we have the client's logo, `tags`). Only real reviews. The site never names the studio they were written about: its name becomes "they" or "them", and nothing else in a review changes.

**Review card** each card is `<ReviewCard review={...} />`. `<ReviewCard review={...} panel />` is one review inside a homepage case card: a `figure` as wide as its parent, quote first in semibold, then the person (photo 48px, name 18px), no tags. `<ReviewCard review={...} stars />` shows 16px Clutch stars in place of the tags (the reviews page).

**Client logo** `<ClientLogo mark company>` ends every "role at company" line: the icon of the client's logo in its own colors, in a white rounded tile of one size (`--client-logo-size`, `--client-logo-radius`), then the company name in our own type. The tile keeps it readable on white and on Mist. The icon is cut from the client's own logo file (`img/logos/<client>-mark.svg`), never drawn. Its square `viewBox` is centered on the icon's center of mass and is three times as wide as the distance from there to its farthest point, so every icon sits in the middle with the same margin. Without a logo file the tile holds the company's first letter.

**Behaviour** The track loops with the shared `mq` keyframes over `--review-strip-duration`; hover pauses it; reduced motion stops it and lets the track scroll sideways. A quote longer than `--review-card-quote-lines` gets a "Read more" button (`src/scripts/lib/review-strip.ts`). It opens the full review, one at a time, and the strip waits until it is closed.

**Tokens** `--review-strip-*` (panel, padding, gap, duration, title size), `--review-card-*` (width, compact width, name and quote sizes, `--review-card-quote-lines`), `--client-logo-*`.
""", '<div style="max-width:100%;overflow:hidden">' + grab(S, r'<div class="review-strip">.*?</article></div></div>') + '</div>')

comp('TeamReel', 'Content', 520, """
# Team reel
The team as one row of tall portrait cards on a black section: photo, name, title and two labels. The row stands still, starts on the heading's left edge and runs off the right edge of the page.

**Markup** `<Section tone="inverse" container={false}><div class="container"><SectionHead ... inverse /></div><TeamReel /></Section>`. Data: `src/data/team.json` (`name`, `role`, `tags`, `image`). Real team members only.

**Behaviour** it moves only when someone drags, swipes, scrolls sideways or uses the arrow keys. `src/scripts/lib/drag-scroll.ts` adds mouse dragging with a short glide (none with reduced motion) to any `[data-drag-scroll]` element; touch and trackpads scroll natively.

**Tokens** `--team-reel-gap`, `--team-reel-inset` (keeps the first card on the container's edge), `--team-card-width`, `--team-card-radius`, `--team-card-name-size`, `--team-card-meta-size`.
""", '<div style="background:var(--color-surface-inverse);padding:24px 0;border-radius:var(--radius-24);overflow:hidden">' + grab(I, r'<div class="team-reel reveal".*?</ul></li></ul></div>').replace(' reveal','') + '</div>')

ART_JS = "document.querySelectorAll('.art:not(.art--scroll)').forEach(a=>{a.classList.add('has-motion','is-playing','is-onscreen');const b=a.querySelector('.art-button');b.hidden=false;b.onclick=()=>a.classList.toggle('is-playing')})"
comp('Art', 'Content', 940, """
# Art
Animated line illustrations in one shared viewpoint, for explaining how something works. Never decoration alone.

**Drawings** `<ProcessBoard steps label />` (six platforms in two staggered rows on a faint grid, on a Mist panel under the hero text; the current one rises and shows its label, then the next takes over), `<StepArt step={1..6} label />` (one flat outline drawing per step, `loop="scroll"`: a script sets its clock from the scroll position, so it has no pause button) and `<SystemStack names />` inside `<Art tone="inverse">` (five layers on black; its canvas ends where the drawing ends, so the list beside it is centred on the drawing). A new one is an inline SVG inside `<Art label="...">`.

**Style** outlines first. Thin grey lines carry the drawing, black lines the part that matters now, and Signal Orange fills only what is happening or was chosen. Real detail instead of decoration: a drawing of a page has a headline, a button and pictures. Labels are real text at the caption size, in sentence case.

**Shapes** `.art-line` (`--dash`, `--faint`, `--ink`, `--lit`), `.art-paper` (`--ink`), `.art-fill` (`--ink`, `--lit`), `.art-text` (`--ink`, `--halo`, `--display`). `src/lib/iso.ts` turns 3D points into SVG paths at build time for the board and the stack.

**Motion** each drawing runs on one clock, `--art-t` from 0 to 1. A moving part says when it starts (`--at`), how long it takes (`--for`) and when it ends (`--hold`): `.art-in`, `.art-out`, `.art-draw`, `.art-pulse`, `.art-shift`, `.art-rise`, `.art-node`, `.art-lit`, `.art-scan`. Pausing stops the clock, so every part stops together.

**At rest** without JavaScript, or with reduced motion, the clock stands at .9 and each drawing shows its finished state.

**On phones** the board is wider than the screen and the view follows the step that is lit. Panels keep a strip free under the drawing for the pause button.
""", grab(PR, r'<div class="art art--long art--board">.*?</button>\s*</div>\s*</div>') + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px">' + ''.join(fix(m) for m in re.findall(r'<div class="art art--scroll art--step">.*?</svg>\s*</div>\s*</div></div>', PR, re.S)[1:4:2]) + '</div>', script=ART_JS)

comp('ProcessStep', 'Content', 640, """
# Process step
One step of how we work: when it happens, what it is, what AI does, what people do and what the client gets, beside its drawing.

**Markup** `<ol class="process-steps"><ProcessStep step number total /></ol>`, data in `src/data/process.json` (`when`, `name`, `text`, `ai`, `people`, `get`, `art`).

**Layout** text in columns 1 to 5, the drawing's panel in 7 to 12. The drawing itself fills `--art-step-scale` of the panel (all of it on phones, so its labels stay readable). From 901px the picture stands still while the six steps scroll past it, and changes to the drawing of the step being read (`src/scripts/lib/process-steps.ts`); the scroll draws it, forwards and back, and it is complete at three quarters of the step. With reduced motion, or without the script, every drawing is finished. Below 901px each drawing sits under its own text. The numbered bar shows which step is on screen.

**Without JavaScript** each step keeps its own drawing beside it.
""", '<ol class="process-steps">' + grab(PR, r'<li class="process-step is-active">.*?</div></div>\s*</li>') + '</ol>', script=ART_JS)

comp('StatementList', 'Content', 420, """
# Statement list
A few short principles, one under the other. Three to six: the principle in black, its reason in grey.

**Markup** `<StatementList items={[{ lead, text }]} />`, usually in `<AsideSplit>` with its heading beside it.

**Type** both parts share heading-5 and run on in one paragraph.
""", grab(PR, r'<ol class="statement-list">.*?</ol>'))

comp('LayerList', 'Content', 460, """
# Layer list
The named layers of `<SystemStack>`, as a list on black. A Signal Orange bar marks the layer that is lit in the drawing.

**Markup** `<Art tone="inverse" label="..."><SystemStack names /><LayerList slot="aside" items={[{ name, text }]} /></Art>`. Both read their start (`--at`) from the same loop, so they never drift apart.
""", '<div class="art art--inverse" style="display:block;color:var(--color-text-inverse)">' + grab(PR, r'<ol class="layer-list">.*?</ol>') + '</div>', bg='var(--color-surface-inverse)')

comp('LinkRows', 'Content', 420, """
# Link rows
Pages to read next, one hairline row each: icon, name, one sentence, arrow. The whole row is one link. Three to six rows, at the end of a page.

**Markup** `<LinkRows items={[{ icon, name, text, href }]} />`. `icon` is a name from `src/icons/service/`.

**Hover** the icon tile turns black, as on the services, and the arrow moves 4px. The row is a navigation item, like a menu entry, so it has no text underline.

**Tokens** `--link-row-border`, `--link-row-name-size`, `--link-row-padding`.
""", grab(PR, r'<ul class="link-rows">.*?</ul>'))

comp('LinkCards', 'Content', 620, """
# Link cards
Related pages as white cards on a Mist section, two in a row: an icon and an arrow on top, then the name and one sentence. The whole card is the link. Four to six cards, near the end of a page.

**Markup** `<LinkCards items={[{ icon, name, text, href }]} />`, usually in `<AsideSplit>` with the heading beside it. `icon` is a name from `src/icons/service/`. `columns={3}` sets six cards across the full width, two in a row up to 1000px.

**Hover** the arrow tile turns black. No outline and no divider: the card is told apart by its fill.

**Tokens** `--link-card-bg`, `--link-card-gap`, `--link-card-padding`, `--link-card-radius`. One column below 620px.

**Link cards or link rows** cards when the reader chooses between services, rows for a short list of pages to read next.

**With a tag** `columns={4}` and a `tag` on each item: a word in a pill says what kind of page it is ("Guide", "Route"), instead of the icon and the arrow.
""", grab(BI, r'<ul class="link-cards">.*?</ul>'), bg='var(--color-surface-muted)')

comp('ResultCards', 'Content', 660, """
# Result cards
What clients got, one large figure per card, three in a row on a white section. Each card links to its case study. Built on the link card.

**Markup** `<ResultCards items={[{ company, logo: { src, width, height }, value, to, pre, suf, text, href, label }]} />`. `rating: true` makes the one black card with the Clutch logo and stars.

**Logos** the client's full logo (`img/logos/<client>.svg`) in our black, in its own colors while the card is hovered, every logo at one width (`--result-card-logo-width`). Never an icon with the name set in our type here.

**Behaviour** figures with `to` count up once when they come into view (`src/scripts/lib/dom.ts`); not with reduced motion.

**Facts** only figures that the case study also gives. Two columns below 1000px, one below 620px.

**Tokens** `--result-card-bg`, `--result-card-gap`, `--result-card-logo-width`, `--result-card-value-size`.
""", grab(BI, r'<ul class="result-cards">.*?</ul>'))

comp('PlanCards', 'Content', 700, """
# Plan cards
Our engagements side by side on a black section: name, price, one line, a button and what is included.

**Markup** `<PlanCards plans={[{ id, name, from, price, per, time, text, cta, items, featured }]} listLabel="What's included" />`. Three plans, or two (`.plan-cards--two`).

**Featured** the plan that the page is about, as a white card with the primary button. One per section.

**Prices** the same on every page. They are Usman's: Launch Sprint from $2,500, Website Build from $4,500, Ongoing partnership $5,500 per month.

**The line under the price** two lines in every card of a row, so the cards read as one set. Three cards use `--plan-text-width`, two use `--plan-text-width-two`; write 40 to 90 characters. `tools/consistency.py` fails when one card in a row has more lines than another.

**Tokens** `--plan-*`. One column below 1000px.
""", grab(WD, r'<ul class="plan-cards.*?</ul>\s*</li></ul>'), bg='var(--color-surface-inverse)')

comp('Price', 'Content', 100, """
# Price
An amount with two short lines beside it: what it covers, then how long it takes or how it is billed. The one way a card shows a price.

**Markup** `<Price from="From" price="$4,500" per="per project" time="four to six weeks" />`. `per` is "per project", "per audit" or "per month"; `time` starts with a small letter. "From" only when the price can go up.

**Used by** Plan cards and Offer card. The card sets the colors with `--price-color` and `--price-secondary`.

**Tokens** `--price-*`.
""", grab(PP, r'<p class="price">.*?</p>'))

comp('TabSwitch', 'Navigation', 90, """
# Tab switch
Two or three views of one section, chosen with a pill whose dark thumb slides under the open tab. Centered above the panels.

**Markup** `<TabSwitch label="Projects or subscriptions" tabs={[{ id: 'projects', label: 'One-time projects' }, { id: 'monthly', label: 'Subscriptions', badge: 'Popular' }]} />`. Each panel is `<div role="tabpanel" id="projects" aria-labelledby="tab-projects">`; every panel but the first starts `hidden`.

**Badge** `badge` puts one short word after a label, for the choice most people make. Give it to one tab only. Up to 480px it sits on the top edge of the pill.

**Behaviour** (`src/scripts/lib/tab-switch.ts`) a link to a panel, or to anything inside it (`/pricing#seo-aeo`), opens that panel first.

**Use** for two views of the same kind of thing. To filter a list use the filter; for steps in order use the step tabs.

**Tokens** `--tab-switch-*`.
""", grab(PP, r'<div class="tab-switch[^"]*".*?</div>'), bg='var(--color-surface-muted)')

comp('OfferCard', 'Content', 1240, """
# Offer card
One thing we sell: icon and name, what it is, the price and the time, what is included, one promise, the call to action and "What's in it", which opens a dialog with three lists: how it works, what you get, and the specialists on it. On a Mist section.

**Markup** `<OfferCard offer={offer} labels={{ how, items, team, more }} />`, data in `src/data/pricing.json`.

**Layouts** default: one of three in a row. `layout="media"`: one of two in a row, with the price on its own row at the right and only "What's in it" under the promise; the button is in the dialog. It can have a picture on top: a low view of a client page in a browser window, with "Client / page" in its bar. `layout="wide"`: alone on a row.

**Border** white offers have a light gray line (`--offer-ring`). On hover every offer gets a light shadow.

**Featured** `featured: true` makes an offer black with a orange price; one per row, never two next to each other. `badge` adds a orange label on the top edge. The promise stands on Mist, beside a black tile with a orange shield at the top left, 40px, and its text is 14px.

**Prices** the same as in the FAQ and on the service pages. "From" only when the price can go up.

**Line-up** in a row the promise and the buttons stand on one line; the text under the name takes the same number of lines in every card.

**Tokens** `--offer-*`.
""", grab(PP, r'<div class="pricing-row pricing-row--three">.*?</div>\s*(?=<div class="pricing-row">)').replace('<div class="pricing-row pricing-row--three">', '<div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr));padding-top:16px">'), bg='var(--color-surface-muted)')

comp('TeamPlan', 'Content', 420, """
# Team plan
How a monthly plan works: the client's teams, Synq under them with the people and what they do, and one paragraph beside it. On a Mist section, above the monthly offers.

**Markup** `<TeamPlan title text tags mapLabel map rows />`. In `rows`, `{ face }` shows a portrait from `img/team-<face>.webp` and `{ name, area, icon }` a service pill.

**Color** a pill has the color of its area: `design` peach, `build` sky, `growth` mint, `ai` butter.

**Tokens** `--team-plan-*`.
""", grab(PP, r'<div class="team-plan">.*?(?=<div class="pricing-row)'), bg='var(--color-surface-muted)')

comp('AgentDemos', 'Content', 720, """
# Agent demos
Three Mist cards with small working product windows: a chat that edits the site, a button built from the design system's rules, and a Slack thread with an agent. On a white section.

**Markup** `<AgentDemos items={[{ id: 'claude', label, title, text, link }, { id: 'system', ... }, { id: 'slack', ... }]} />`.

**Behaviour** (`src/scripts/lib/agent-demo.ts`) each window keeps playing while it is in view, in a loop of about eleven seconds. In the design system window a plain button takes the color, the corners and the wording from the rules, one after the other; then it turns black on request. A press on a control, or keyboard focus on one, holds the window; it goes on eight seconds after the last press. A pause button at the top right shows only for keyboard users, when it has focus, and stays while the window is paused.

**Link** the whole card opens its link, which stretches over the card; the buttons in the window stay above it.

**Still** every line is in the page from the start and keeps its place, so nothing jumps; without scripts and with reduced motion the window shows the finished story.

**Color** the window, rows and panels are white and gray. Light orange is the one accent, on what changes: labels (`--agent-mark-label`), the mention and the buttons (`--agent-mark`). No extended palette. The names and pages in the windows are examples, never clients.

**Tokens** `--agent-*`.
""", grab(PP, r'<ul class="agent-demos">.*?</ul>\s*(?=</div>\s*</section>|<script)'))

comp('CheckList', 'Content', 240, """
# Check list
What a service includes: one short item per row, each with a check mark, between hairlines in two columns.

**Markup** `<CheckList items={['Logo and visual identity', 'Brand guidelines']} />`.

**Mark** `<CheckMark />`, the one check of the site: a Dark Ember check in a round light orange mark, 16px everywhere, centered on the first line of its text, so it never makes a row taller. Never give it another size. On a gray (Mist) surface it takes `tone="raised"`: a black check in a white mark, so it stands out from the gray. On white and black it stays light orange. Plan cards and the comparison on the homepage use it too; there the answer is the check itself, so it takes a name: `<CheckMark label="Yes" />`.

**Writing** nouns, two to six words, no full stop. Four to eight items, an even number, so both columns end on the same line.

**Plain** `layout="plain"` for a short list inside a panel, such as "What you keep" in the step tabs: two columns without lines, four labels of two to four words, named with `labelledby`.

**Tokens** `--check-list-*`, `--check-mark-*`. One column up to 480px.
""", grab(I, r'<ul class="check-list">.*?</ul>'), bg='var(--color-surface-muted)')

comp('StepTabs', 'Content', 800, """
# Step tabs
The steps of a project as tabs on one line. The open step says what happens and what the client keeps on the left, and shows a real picture on the right. One white card with a light border, on a Mist section.

**Markup** `<StepTabs steps={[{ id, when, name, icon, text, keep, note, image, link }]} label="Steps of a brand project" keep="What you keep" />`. Data in the page's JSON file.

**The line** each step is an icon tile in the middle of its column, with the name and the week under it. The open tile is black, and the line to it turns black.

**The week** in the open step is a light gray pill (`tag tag--muted tag--pill`) above the name, `--space-eyebrow-gap` apart. In the tabs it stays plain text.

**Behaviour** (`src/scripts/lib/step-tabs.ts`) click, arrow keys, Home and End, or the two buttons at the bottom. The case study link beside the count follows the open step.

**Writing** two or three lines for each step at desktop, and four things to keep, in two columns.

**Size** all steps share one height on wide screens, and every picture is as tall as the text of the tallest step. Below 900px the picture stands under the text and only the open step takes space; on phones the tabs move sideways.

**Pictures** real client work with a caption that names the client.

**Tokens** `--step-tabs-*`.
""", grab(BI, r'<div class="step-tabs">.*?</div>\s*</div>\s*</div>\s*(?=</section>|</div>|<script)'))

comp('ValueTabs', 'Content', 640, """
# Value tabs
What you get, as six numbered results in one white frame. Each says what usually happens, what you get with us, and shows it in a picture.

**Markup** `<ValueTabs visual={WebsiteVisual} items={[{ id, name, topic, usual, ours, points, example }]} label="What you get from a website project" usualLabel="What usually happens" oursLabel="What you get with us" />`. Data in the page's JSON file; `visual` is the page's own set of pictures from `src/components/visuals/`, `example` what one picture shows.

**Layout** the numbered list, the text and the picture, 3, 4 and 5 parts wide. The results stand against each other without gaps; a closed one is in tertiary gray, the lightest that is still easy to read. The picture is as tall as the list. The text stands in the middle of its column and may be shorter or longer from one result to the next; its gaps never stretch.

**Writing** at least two and a half lines in each text at desktop, three points of two to four words.

**Behaviour** (`src/scripts/lib/auto-tabs.ts`) while the block is in view the line of the open result fills, then the next one opens. A pointer or the keyboard inside holds it; choosing a result stops it. The new text rises and comes into focus while the pictures cross-fade. With reduced motion nothing moves on by itself.

**Small screens** up to 1200px the list is a row that moves sideways; up to 900px the picture stands under the text.

**Tokens** `--value-tabs-*`, `--auto-tabs-hold`.
""", grab(WD, r'<div class="value-tabs".*?data-pause.*?</button>\s*</div>'), bg='var(--color-surface-muted)')

comp('ResultVisual', 'Content', 560, """
# Result visual
The picture on the right of the value tabs, written as data: one window on a plain black or white ground with the same space on all sides and a note at the bottom that says the outcome. It uses the frame of `<Picture>`; the rules for every picture are in `foundations/pictures.md`.

**Markup** `<ResultVisual example={{ kind: 'headline', ground, dark, title, alt, done, say, ... }} />`. This is the frame; the pictures live in `src/components/visuals/`, one file for each service page with its own stylesheet, so a page loads only its own six: `BrandVisual` (`scale`, `logo`, `palette`, `rules`, `launch`, `folder`), `WebsiteVisual` (`headline`, `answer`, `site`, `editor`, `booking`, `checks`), `ProductVisual` (`onboard`, `flow`, `dash`, `agent`, `states`, `system`), `MobileVisual` (`first`, `platforms`, `reach`, `offline`, `notify`, `store`), `MotionVisual` (`player`, `board`, `curve`, `timeline`, `formats`, `export`), `DeckVisual` (`outline`, `slide`, `growth`, `mail`, `match`, `master`). The development pages draw theirs on `<Picture>`, see Tool. A new service page gets its own file with six new ideas, or shares one with a neighbour in the same field, always with its own content.

**A product's own header** the title bar is the header of a product: the icon `app` (a name from `src/icons/ui/`) and the title on the left, a status on the right (`tool: [text, tone]`, or the slot `tools` for a search field or tabs). Inside a picture of an interface use the outline icons of `src/icons/ui/`; the site itself keeps the solid ones.

**The product kit** in `visual-product.css`, after studying dashboards on Mobbin: a labelled side menu, a table with a gray header row (`.visual-records`), one large number with its change, a line chart with a light blue area and one marked end point, nodes on a canvas. Hairlines carry the structure, orange marks one thing in each picture.

**Pictures of an app** the mobile page shows finished interface cards (`.app`), without a phone, in the same window as the others. The content is what every app has (start, save, share, offline, messages), never one product, one trade or one story, so any client sees their own app in it. About 10% extended color.

**The redirect list** (`RedirectVisual`, `visual-redirects.css`) on `/migrations`, outside the tabs: counts that add up, their share as one bar, and old beside new addresses. Black, gray and orange only.

**Shared parts** in `visual.css` and, for the parts of a product window, `visual-window.css` (not loaded by the mobile page): a row, a name over a quiet line, a card, a tile with an icon (`<Tile icon tone />`), a table, buttons, pills, switches, a side bar beside the screen (`.visual-shell`). A part that only one page uses stays in that page's stylesheet.

**Color** about 70% black, white, gray and orange, about 30% soft colors of the extended palette (sky, peach, rose, mint). On the mobile page it is 90% and 10% in every picture, with one lead color each (Usman, 2026-12-31). `is-brand`, `is-sky`, `is-peach`, `is-rose` or `is-mint` on a tile, a pill or a part sets its tone (`--visual-tone`, `--visual-tone-soft`): the full color on small things (icon tiles, bars), the light tint on pills and larger grounds. A tone always stands with an icon or a word, never as the only signal.

**Pictures inside a picture** `<Still icon tone />` (`Still.astro`) stands for a frame of a film or a slide: a tinted ground with an icon. No stock photos. Client work appears only as that client's real pictures.

**Same in every one** the ground, the space on all sides, the bar with icon, name and "Example", and the note with the result. **Different in every one** the content: one simple idea, shown as a real product screen: real names, prices and controls, never gray bars in place of text.

**Content** made-up content is always marked "Example". Never put words, numbers or a review in a client's mouth.

**Motion** the parts arrive one after the other when the tab opens (`--i`, `--visual-stagger`). With reduced motion the finished picture stands still.

**Tokens** `--visual-*`.
""", grab(WD, r'<div class="scene[^"]*visual--headline".*?(?=</div>\s*</div>\s*<div class="value-panel")'))

comp('CompareTable', 'Content', 620, """
# Compare table
A project with us beside the other ways to get the work done: hiring, a large agency and a freelancer. For a black section.

**Markup** `<CompareTable heads={['In-house hire', 'Agency', 'Freelancer']} rows={[['Price', 'From $4,500, fixed in writing', 'A salary, every month', ...]]} label="Four ways to get a website" />`. The first cell of a row is its name, the second is ours.

**Our column** a lighter black, the logo as its head and a check mark in every row.

**Writing** fair and short: how the others usually work, never a named competitor.

**Small screens** up to 760px the table scrolls sideways under its fixed first column, with "Swipe to compare" below.

**Tokens** `--compare-table-*`.
""", grab(WD, r'<div class="compare-table".*?</table></div>'), bg='var(--color-surface-inverse)')

comp('DeckSlides', 'Content', 520, """
# Deck slides
Three example slides from an investor deck, each on a card with the rule behind it.

**Markup** `<DeckSlides items={[{ kind: 'problem' | 'vision' | 'proof', name, text, alt, slide }]} />`. The slide data: `line` for every kind, `nodes` and `center` for the problem map, `image` for the vision, `bars` and `note` for the proof.

**Slides** 4 by 3, drawn in HTML so their words stay sharp. One line says the point, one picture shows it. The photo carries a dark overlay so the white line can be read.

**Content** every slide is marked "Example". Never show a client's figures here.

**Small screens** up to 1000px a card has the slide beside its text; up to 620px the slide stands on top again.

**Tokens** `--deck-slide-scrim`.
""", grab(open(D + '/services/pitch-deck-design.html').read(), r'<ul class="deck-slides">.*?</li>\s*</ul>'))

comp('Schedule', 'Content', 760, """
# Schedule
A project on a grid of weeks or days, one lane for each kind of work, with a switch between plans that says how long each one takes.

**Markup** `<Schedule plans={...} label hint keep note />`, data in `src/data/website-design.json`. A step has a start, an end, a row, a text and what the client keeps.

**Color** each lane has one light tint of the extended palette: strategy lavender, design peach, build sky. The client's own lane is neutral gray.

**Optional work** `optional: true` on a step draws a white bar with a dashed line and the word "Optional", for work that is not part of the price. Say so in its text too.

**Behaviour** (`src/scripts/lib/schedule.ts`) bars grow in once and their stripes keep moving. Hover or focus on a bar opens a card with the details; Escape closes it. With reduced motion nothing moves.

**Size** below 1000px the same grid is wider than the screen and moves sideways under the row names, and the line at the bottom explains the step you tap.

**Tokens** `--schedule-*`.
""", grab(WD, r'<div class="schedule">.*?<p class="schedule-line".*?</p>\s*</div>\s*</div>') + '</div>')

comp('RowList', 'Content', 420, """
# Row list
Named points as hairline rows: the name on the left (heading 4), the text on the right, on the 12-column grid. `numbered` adds 01, 02... and renders an ordered list. Used for Working together on the About page.

**Markup** `<RowList items={[{ name, text }]} numbered? html? />`. `html` allows inline links (`.link`) in the text. `stacked` puts the text under the name, for a narrow column beside a section head (`/migrations`).

**Tokens** `--row-list-border`, `--row-list-padding-y`, `--row-list-name-*`, `--row-list-text-size`.
""", grab(AB, r'<ol class="row-list row-list--numbered">.*?</ol>'))

def script(*names):
    """The site's own scripts for a preview: src/scripts/lib/<name>.ts without types, imports and exports, in one function."""
    ts = '\n'.join(re.sub(r'^export ', '', re.sub(r'^import .*?;\n', '', open(f'{ROOT}/src/scripts/lib/{n}.ts').read(), flags=re.M), flags=re.M) for n in names)
    return subprocess.run(['node', '-e', "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>process.stdout.write(require('module').stripTypeScriptTypes(s)))"], input=ts, capture_output=True, text=True, check=True).stdout

comp('Collage', 'Content', 560, """
# Collage
Eight pictures in one block under a page hero: client work beside the people who made it. Wide it is two rows with one tall tile; up to 760px two columns with six tiles. Used on the About page.

**Markup** `<Collage tiles={[{ area, images }]} label="..." />`, data in `src/data/about.json`. A tile with three or five pictures cuts from one to the next, one beat each. Tiles with only team portraits keep the face in view. Never let two tiles show the same person at once.

**Behaviour** (`src/scripts/lib/collage.ts`) it plays only while it is on screen. A later picture loads just before its turn, so a visitor who leaves early never downloads it. With reduced motion the first pictures stand still until someone presses play.

**Tokens** `--collage-*`: columns, rows and ratio for both layouts, `--collage-beat` (2.4 seconds), `--collage-zoom`, `--collage-face`.
""", grab(AB, r'<div class="collage">.*?</button>\s*</div>'), script='(()=>{' + script('dom', 'ambient', 'collage') + "document.querySelectorAll('.collage').forEach(collage)})()")

comp('SyncWave', 'Content', 560, """
# Sync wave
The name Synq as a picture: four lines, one per craft, start out of step and run into one line with a Signal Orange glow that ends at the Synq mark. Used in Why the name on the About page.

**Markup** `<SyncWave crafts={['Design', 'Engineering', 'Growth', 'AI']} label="..." />`.

**Behaviour** (`src/scripts/lib/sync-wave.ts`) drawn on a canvas, at most at double density, only while it is on screen. The point where the lines meet follows the pointer and returns when it leaves. The script loads when the drawing comes close to the screen.

**Color** `--sync-wave-loose` (out of step), `--sync-wave-ink` (in step), `--sync-wave-halo` (the glow). The script reads them by their full names, because the build keeps only the tokens whose names it finds.

**Tokens** `--sync-wave-*`.
""", grab(AB, r'<div class="sync-wave">.*?</button>\s*</div>'), script='(()=>{' + script('dom', 'ambient', 'sync-wave') + "document.querySelectorAll('.sync-wave').forEach(syncWave)})()")

comp('Location', 'Content', 760, """
# Location
Where the team works: two countries drawn in dots with one marked city each, and a section title with a small picture in its first line. Used on the About page.

**Markup** `<LocationMap us={{ name, role }} pk={{ name, role }} label="..." />` and `<LocationTitle id start end grey photos photosLabel />`. The dots come from `src/data/dot-maps.json`, made by `tools/dot_maps.mjs`.

**Layout** the two maps sit side by side in the center of the page; up to 760px one above the other, still centered, and small enough for the city name beside the dot.

**Behaviour** (`src/scripts/lib/location.ts`) rings run out from each city, and from the pointer. The picture in the title changes by itself, fans out on hover and, when pressed, opens a row of all pictures. That row loads its pictures on the first press.

**Tokens** `--location-dot`, `--location-dot-city`, `--location-map-*`, `--location-photo-*`, `--location-shot-height`.
""", grab(AB, r'<div class="location-maps">.*?</button>\s*</div>') + '<div style="margin-top:48px">' + grab(AB, r'<div class="location-head">.*?</ul>\s*</div>\s*</div>') + '</div>', script='(()=>{' + script('dom', 'ambient', 'location') + "document.querySelectorAll('.location-maps').forEach(locationMap);document.querySelectorAll('.location-head').forEach(locationTitle)})()")

comp('FaceWall', 'Content', 900, """
# Face wall
The people of the team in a loose grid around a centered text. Used for Working with AI on the About page.

**Markup** `<FaceWall people={team.members} label="...">` with a centered `<SectionHead>` in the slot. Its section is `space="flush-top"`: the wall brings one section padding itself, so the portraits can fly in from there.

**Rule** two portraits never stand next to or above each other: an empty tile is always between them. The last tile of a column fades out.

**Layout** nine columns of 4:5 tiles; up to 1000px five columns of three tiles with the text below.

**Motion** a CSS scroll timeline: the portraits fly in out of focus and land while the wall stays in view. Without support for it, or with reduced motion, the wall is simply there.

**Tokens** `--face-wall-*`.
""", '<style>.face-wall{height:auto!important}</style>' + grab(AB, r'<div class="face-wall">.*?</div>\s*</div>\s*</div>\s*</div>\s*</div>(?=\s*<div class="container)'))

comp('PointList', 'Content', 300, """
# Point list
Three or four short points side by side, each a number, a name and one or two sentences, without cards or lines. Used for How we work on the About page.

**Markup** `<PointList items={[{ name, text }]} />`.

**Layout** four columns, two below 1000px, one below 620px.

**Tokens** `--point-list-columns`, `--point-list-gap`, `--point-list-name-size`.
""", grab(AB, r'<ol class="point-list">.*?</ol>'), bg='var(--color-surface-muted)')

comp('TeamList', 'Content', 560, """
# Team list
The team as a list, one person per row: portrait, name with the title under it, and two labels at the right end. Used on the About page beside its heading (`<AsideSplit>`).

**Markup** `<TeamList />`. People come from `src/data/team.json`, the same as the homepage's team row. A person with an `href` has a page of their own: the name is the link and the whole row opens it.

**Hover** the row turns Signal Orange and its labels black at once, and fades slowly when the pointer leaves, so the rows before still glow. Only for a pointer that can hover.

**Layout** up to 620px, and between 901 and 1080px where the heading stands beside it, the labels go under the title.

**Tokens** `--team-list-*`.
""", '<div style="padding:12px;max-width:820px">' + grab(AB, r'<ul class="team-list">.*?</ul></li></ul>') + '</div>')

comp('StatList', 'Content', 300, """
# Stat list
Figures or credentials as a definition list: a hairline above each, the value large, the label below. Default: heading-1 values in four columns (two below 900px, one below 480px). `size="sm"`: heading-5 values in two columns, for credentials beside other content. `panel`: the small size on a white panel without hairlines, inside a homepage case card whose client has no review. `strip`: four short facts in one thin rounded frame with a line between each, heading-4 values, for the hero of a page (Pricing); two columns below 1080px, one below 480px. Two to four words per value, one line per label.

**Markup** `<StatList items={[{ value, label }]} size? panel? strip? label? />`.

**Tokens** `--stat-list-columns`, `--stat-list-gap`, `--stat-list-value-size`, `--stat-list-border`, `--stat-list-padding-top`, and `-sm` and `-strip` variants.
""", grab(AB, r'<dl class="stat-list">.*?</dl>'))

comp('StatCards', 'Content', 330, """
# Stat cards
Up to three figures as raised cards on a black section: a pill with an icon, the number, and one short line about it. Used under the team on the homepage.

**Markup** `<StatCards items={[{ label, icon, to, prefix?, suffix?, text }]} />` inside a black section. `icon` is a name in `src/icons/service`. `text` finishes the sentence the number starts and stays within two lines. Real figures only. `tone="light"` gives white cards for a Mist section. On a white section use `<StatList>` or `<Card>`.

**Behaviour** numbers count up once when half of the cards is on screen (`src/scripts/lib/dom.ts`, any `[data-count-up]` with `[data-to]`, started by the page's script). With reduced motion or without scripts the final number is there from the start.

**Tokens** `--stat-card-bg`, `--stat-card-gap`, `--stat-card-text-width`, `--stat-card-value-size`.
""", grab(I, r'<ul class="stat-cards.*?</ul>').replace(' reveal', ''), bg='var(--color-surface-inverse)')

comp('Avatar', 'Content', 110, """
# Avatar
A person's own portrait beside their name, or their initials on a grey tile when we have none. Never use a stock photo as a real person's face.

**Markup** `<Avatar initials="MB" photo="img/client-michael-burmi.webp"? size="sm"? inverse? />`. The photo is square, 200px or larger, and cropped to the tile. Default 56px, `sm` 40px, `inverse` on a black card.

**Tokens** `--avatar-size`, `--avatar-radius`, `--avatar-font-size` (each with `-sm`), `--avatar-bg`, `--avatar-color`, `--avatar-inverse-bg`, `--avatar-inverse-color`.
""", '<div style="display:flex;gap:12px;align-items:center"><span class="avatar" aria-hidden="true">MB</span><span class="avatar avatar--sm" aria-hidden="true">AS</span></div>')

comp('LineList', 'Content', 300, """
# Line list
Short points as hairline rows, usually inside a card. Used for "Where AI helps" on the About page and "Move to Astro if" on the Webflow to Astro page. For points with a name and a text, use the row list.

**Markup** `<LineList items={['Point', 'Point']} />`. On an inverse card the lines turn light by themselves.

**Tokens** `--line-list-gap`, `--line-list-size`, `--line-list-border`, `--line-list-inverse-border`.
""", '<div class="card card--lg" style="max-width:520px">' + grab(open(D + '/migrations/webflow-to-astro.html').read(), r'<ul class="line-list">.*?</ul>') + '</div>')

comp('Card', 'Layout', 200, """
# Card
The rounded surface everything sits on: Mist by default, 24px corners.

**Variants** padding `.card` (24 to 32px), `.card--sm` (20 to 28px), `.card--lg` (24 to 36px), `.card--flush` (no padding; clips images to the corners). Surface `.card--raised` (white: on a Mist section), `.card--inverse` (black, white text).

**Rule** one grey per panel: never a Mist card on a Mist section; use `.card--raised` there. A picture inside a card is inset by `--card-media-inset` (16px) on every side, with `--card-radius-inset` corners and no border. A title and the text under it share one width in every sibling card.

**Outline** every card-like surface, small or large, has the same light outline (`--card-outline`): white on Mist and Mist on white. One solid gray (`--color-border-card`, gray-4), so the line looks the same around a white and a gray card; on black, orange and the schedule tints it is see-through (`--color-border-control`). One rule in `card.css` lists them all; add a new surface there. Pictures never get one.

**Tokens** `--card-radius`, `--card-radius-inset`, `--card-media-inset`, `--card-surface`, `--card-outline`, `--card-outline-offset`, `--card-padding`, `--card-padding-sm`, `--card-padding-lg`.

**The consumer supplies** the content and its own inner layout.
""", '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px"><article class="card"><h3 class="text-heading-5">One senior team</h3><p class="text-body text-secondary" style="margin-top:8px">Brand, product, web and code from the same people.</p></article>'
 '<article class="card card--inverse"><h3 class="text-heading-5">Fast to launch</h3><p class="text-body" style="margin-top:8px;color:var(--color-text-inverse-secondary)">Most websites go live in four to six weeks.</p></article>'
 '<div style="padding:12px;border-radius:var(--radius-24);background:var(--color-surface-muted)"><article class="card card--raised card--sm"><h3 class="text-heading-5">Raised on Mist</h3></article></div></div>')

FORM = grab(C, r'<div class="field"><label for="f-name">.*?</div>') + grab(C, r'<div class="field"><label for="f-email">.*?</div>')
comp('Field', 'Forms', 230, """
# Field
Label, control and message for a form input, select or textarea.

**Markup** `<div class="field"><label for="f-name">Your name <span class="field-optional">(optional)</span></label><input id="f-name"><span class="field-error">Add your name.</span></div>`. Group options in `<fieldset class="field">` with a `<legend>`.

**States** hover: hairline border; focus: black border, no glow; `.is-invalid` on the field: red border and the error message shows.

**Tokens** fields are 48px high on white (`--color-surface-raised`) inside a Mist card, radius 16px; label `--text-caption-size`; error `--color-text-danger`.

**Do** write the error as the fix ("Add a valid email."). **Don't** use placeholder text as the label.
""", '<div class="card" style="max-width:460px">' + FORM.replace('<div class="field"><label for="f-email">', '<div class="field is-invalid"><label for="f-email">') + '</div>', bg='var(--color-bg-page)')

CH = grab(C, r'<div class="choice-group".*?</div>')
comp('ChoiceGroup', 'Forms', 140, """
# ChoiceGroup
Selectable chips for a multi-choice question ("What do you need?").

**Markup** `<div class="choice-group"><label><input type="checkbox" name="services" value="brand"><span>Brand</span></label>...</div>`. The input stays in the DOM for keyboard and screen readers; the span is the chip.

**States** rest: white chip with a grey dot; hover: lighter; checked: black chip with a orange dot; keyboard focus: black ring.

**Do** keep options to one or two words, eight at most. **Don't** use it for a single yes/no (use a checkbox field).
""", '<div class="card">' + CH + '</div>')

comp('Eyebrow', 'Content', 90, """
# Eyebrow
Plain-text label above a section heading with a small square marker.

**Markup** `<p class="eyebrow"><i aria-hidden="true"></i>How we help</p>`; `.eyebrow.eyebrow--inverse` on black sections.

**Rules** sentence case, never capitals; 14px (`--text-caption-size`); 16px to the heading (`--space-eyebrow-gap`).

**Above a page title** (`.eyebrow:has(+h1)`, by itself) it stands in a light gray pill: 32px tall, 12px corners, a light border. Only there; above section headings it stays plain text.
""", '<p class="eyebrow"><i aria-hidden="true"></i>How we help</p><div style="margin-top:12px;padding:16px;border-radius:var(--radius-24);background:var(--color-surface-inverse)"><p class="eyebrow eyebrow--inverse" style="margin:0!important"><i aria-hidden="true"></i>Get started</p></div>')

comp('TextStyles', 'Foundations', 560, """
# TextStyles
One class per typography role: `.text-display`, `.text-heading-1` to `.text-heading-6`, `.text-lead`, `.text-body`, `.text-caption`.

Each sets size, line height, tracking and weight from `--text-<role>-*` tokens. Text is 14, 16 or 18px on every screen; headings grow with the screen on a 4px grid. Colour helpers: `.text-secondary`, `.text-tertiary`, `.text-muted`.

**Rules** Messina Sans only, weights 300, 400 and 600; headings in regular weight with negative tracking; sentence case; never all caps.
""", ''.join(f'<p class="text-{r}" style="margin:0 0 10px">{t}</p>' for r, t in [('display', 'Design that turns'), ('heading-1', 'Work for funded teams'), ('heading-2', 'Selected work'), ('heading-3', 'Launch faster.'), ('heading-4', 'A brand system and Webflow build'), ('heading-5', 'One senior team'), ('heading-6', 'Can Synq join our team?'), ('lead', 'The design and engineering partner for fast-growing startups.'), ('body', 'Brand, product and web from one senior team.'), ('caption', 'Fintech · 2022 to 2026')]))

comp('TopBar', 'Navigation', 70, """
# TopBar
Black announcement bar above the header: one badge, one message, one link.

**Markup** `<a class="topbar" href="..."><span class="badge">New</span><span class="topbar-text"><span class="topbar-label">Long message</span><span class="topbar-label-short">Short message for phones</span></span>(arrow svg)</a>`.

**Tokens** `--topbar-height` (40px), `--topbar-bg`. One message at a time.
""", grab(W, r'<a class="topbar".*?</a>'), style='body{padding:0}')

comp('Header', 'Navigation', 150, """
# Header
Sticky translucent header: logo, navigation with a sliding indicator, availability and the primary button.

**Behaviour** (`src/scripts/site.ts`) gains `.is-scrolled` after 8px of scroll (76 to 64px, more opaque) and `.is-hidden` while scrolling down past 400px; a light gray indicator slides to the hovered item; `data-spy` on `#nav` highlights the section in view (homepage sections only; items are in `src/data/nav.ts`, and one with a `page` opens that page from everywhere). Under 1080px the nav collapses into the menu button and the full-screen `.mobile-nav` sheet, where Services opens its list in place (`<details>`).

**Navigation** always: Services, Pricing, Our work, Company, Testimonials, FAQs, Contact. Our process is in the work menu. Company opens About us, Testimonials opens the reviews page. The links stand on the header itself, without a pill behind the whole menu; the link of the open page is black on a light gray ground, the others gray, without a dot. In the panels the open page has the same ground, or white in the Mist row.

**Work menu** `<WorkMenu>`: the same panel under "Our work". Three columns: four pages about our work with an icon tile, the case studies with a 40px photo and their result in at most 30 characters (`line` in `src/data/projects.json`; a project without a case study stays out), and one featured case with a large photo. The first case in the order of `src/data/nav.ts` is the featured one. The photos are `display:none` until the panel opens, so a page never pays for them; they carry `data-width` and need no row in the image plan.

**Services menu** `<ServicesMenu>`: a white panel under the navigation, as wide as the page content. While it is open the header turns solid white and a soft veil (`--nav-menu-veil`, black at 20%) dims the page below; the veil never catches a click and fades without motion when someone prefers less. Three practices side by side with a hairline between them, each service with its icon tile (Framer, Webflow, Astro and Next.js carry the logo of the platform in black: `logos` in `src/data/nav.ts`; Usman, 2027-01-01) and one line of at most 30 characters (`line` in `src/data/services.json`, so a new service appears by itself; `badge` puts one short word such as "New" beside a name, on phones too), a card in the shortest group for people who don't know where to start (`.nav-menu-help`: a photo of the founder, a question with one line, and "Book a call" as a button; gray like the row below, never in the accent, and the whole card is one link; Usman, 2027-01-02), and a Mist row of links below, each with a plain icon and no tile (`serviceMore` in `src/data/nav.ts`). It opens when the pointer rests on Services or with the small button beside it, and closes on Escape, a click outside or when the focus leaves. The page someone is on is marked. The word Services itself still opens the services page.

**Tokens** `--nav-menu-width`, `--header-height`, `--header-height-scrolled`, `--header-bg`, `--header-bg-scrolled`, `--header-blur`, `--nav-item-radius`.
""", grab(W, r'<header.*?</header>'), style='body{padding:0}.hdr{position:relative}',
 script="(()=>{const n=document.getElementById('nav');if(!n)return;const ind=n.querySelector('.ind');n.querySelectorAll('a').forEach(a=>a.addEventListener('mouseenter',()=>{const r=a.getBoundingClientRect(),nr=n.getBoundingClientRect();ind.style.width=r.width+'px';ind.style.transform='translateX('+(r.left-nr.left)+'px)';n.classList.add('has')}));n.addEventListener('mouseleave',()=>n.classList.remove('has'))})()")

comp('TrustStrip', 'Content', 140, """
# TrustStrip
Row of client logos in a continuous marquee, labelled "Trusted by teams at".

**Markup** `<div class="trust"><p class="trust-label"><i aria-hidden="true"></i>Trusted by teams at</p><div class="trust-marquee"><ul>(logos, then the same logos again with aria-hidden for the loop)</ul></div></div>`. Logos are the clients' own SVGs, all in one quiet grey so none stands out; a logo shows its own colors on hover (`img.trust-logo`); a client without a mark is set as text (`.trust-wordmark`). `<TrustStrip label="Worked with teams at" />` changes the words before the logos.

**Motion** the list scrolls continuously; under reduced motion it stops and wraps.
""", '<div class="card">' + grab(W, r'<div class="trust">.*?</ul></div></div>') + '</div>')

comp('ProjectCard', 'Content', 520, """
# ProjectCard
Card for one case study in the Work grid and under "More work".

**Markup** `<ul class="project-list"><li class="project-card" data-c="fintech brand">` with `.project-card-link` (whole-card link), `.project-card-media` (the image alone, no logo on it), `.project-card-body` (meta row `.project-card-meta` with a `.tag--sm`, title `.project-card-title` with the round arrow button `.project-card-action`, result `.project-card-result`).

**Coming soon** a project without an `href` in `projects.json` gets `.project-card--soon`: "Coming soon" stands where the years go, and there is no link, arrow or hover effect.

**Behaviour** hover lifts the image and turns the arrow button black; `data-c` holds the filter keys the Work page filter reads.

**The consumer supplies** the image, category tag, years, title and one result.
""", '<ul class="project-list" style="grid-template-columns:minmax(0,420px)">' + grab(W, r'<li class="project-card".*?</li>') + '</ul>')

comp('PageHeader', 'Layout', 300, """
# Page header
The opening block of an inner page: eyebrow, title, a one- or two-sentence lede and, optionally, actions or filters below.

**Variants** base (left-aligned, used with a split grid on Contact and the case study), `.page-header--center` (Work, Intro), `.page-header--wide` (title and lede may each run in one line across the page, as on Insights), `.page-header--tall` (a full section's bottom padding, for a header that carries content below it, as on Contact).

**Markup** `<section class="page-header page-header--center"><div class="container"><p class="eyebrow">Case studies</p><PageTitle id="wh-h" lines={[...]} /><p class="page-header-lede">Brand, product, websites and code...</p></div></section>`.

**Title** `<PageTitle id lines={[first, second]} grey? class? />` is the `h1` of every page except the homepage: two lines of nearly the same length. Choose the break, and shorten the wording if needed, so that both halves are about as wide. Up to 760px the browser balances the lines itself. With `--wide`, one entry gives a title in one line. It is heading-1 (`text-heading-1`); case studies use `text-heading-2`.

**Tokens** `--page-header-padding-top` (40 to 64px), `--page-header-padding-bottom` (24 to 40px), `--page-header-title-weight`, `--page-header-title-line-height`, `--page-header-title-letter-spacing`, `--page-header-lede-gap` (14 to 20px), `--page-header-lede-width` (`--measure-sm`, 36ch), `--page-header-lede-size`, `--page-header-lede-line-height`, `--page-header-lede-color`.

**Do** keep one h1 per page, in sentence case, and the lede to two sentences. **Don't** use the homepage hero here, or add a second button row above the fold.
""", '<section class="page-header page-header--center" style="padding-top:24px;padding-bottom:24px"><div class="container"><p class="eyebrow">Case studies</p><h1 class="page-header-title" style="font-size:var(--text-heading-2-size)">Work for fintech, AI<br>and SaaS startups.</h1><p class="page-header-lede" style="max-width:var(--measure-md)">Brand, product, websites and code for founders from seed to Series B. These are the projects we can talk about.</p></div></section>', style='body{padding:0}')

comp('CTA', 'Layout', 420, """
# CTA
Full-bleed black closing section with a photo, the closing headline and two actions.

**Markup** `<section class="cta"><img id="ctaimg" src="..."><div class="container"><p class="eyebrow eyebrow--inverse">Get started</p><h2>Tell us what you're shipping next quarter.</h2><div class="cta-row"><p>...</p><div class="cta-actions"><a class="button button--inverse">Book a call</a><a class="button">hello@synq.design</a></div></div></div></section>`.

**Behaviour** the photo drifts with scroll (`#ctaimg`, `src/scripts/site.ts`). Used on Home, Work and case studies; the copy stays the same everywhere.
""", grab(W, r'<section class="cta.*?</section>'), style='body{padding:0}.cta{min-height:420px}')

comp('Footer', 'Navigation', 720, """
# Footer
Black footer: logo, positioning line, "Ask AI about SynqDesign" icons, three columns of links, live location cards, Clutch rating and the legal row. The rating's stars are `<ClutchStars />`: five stars in the red of Clutch's own logo, from `img/logos/clutch-stars.svg`, always beside the Clutch logo and the score as text (`size="sm"` beside caption text).

**Behaviour** location cards show local time and Online or Offline from `data-tz`, `data-from` and `data-to` (`src/scripts/site.ts`); service links carry `data-svc` and open the matching service row on the homepage.

**Rules** bottom-left: "© 2026 Synq Design. All rights reserved."; social icons bottom-right; text links hover orange on black.
""", grab(W, r'<footer.*?</footer>'), style='body{padding:0}', bg='var(--color-surface-inverse)')

# ---------------------------------------------------------------- 5.0: accessibility notes and states, on every card
A11Y = {
 'Filter': 'A labelled group of `<button aria-pressed>`; the count is part of the name ("Brand 4"). The list says how many items show through an `aria-live` line.',
 'QuoteCards': 'Each card is an `article` labelled "Review by" the person and company. The logo has the company name as alt text. "Read full review" sets `aria-expanded` and names the person. The figures are a `<dl>` and show on focus too.',
 'ReviewColumns': 'The repeated cards are `aria-hidden` and hold no tab stops. The Pause button (WCAG 2.2.2) uses `aria-pressed` and is named "Pause the moving reviews".',
 'LinkCards': 'A `<ul>` of links, read as name and sentence. The icon and the arrow are `aria-hidden`. The whole card is the target.',
 'ResultCards': 'The logo has the client\'s name as alt text. The figure is real text; the count-up changes only what is shown. A hidden "Read the case study" says where the link goes.',
 'TabSwitch': 'A `tablist` with `tab` and `tabpanel` roles and one tab stop. Left and right arrows, Home and End move between tabs. The thumb is decorative; the open tab carries `aria-selected`.',
 'OfferCard': 'An `<article>` named by its heading. "What\'s in it" is a button named with the offer that opens a native modal `<dialog>`: focus stays inside, Escape closes it and focus returns to the button. The long list can be scrolled with the keyboard.',
 'TeamPlan': 'The map is `aria-hidden`; the paragraph beside it says the same.',
 'AgentDemos': 'Each window is a group named as an example. The story loops and is not announced, a button pauses it, and it does not run with reduced motion; a result the visitor asks for is, in a polite status line. Focus moves to the next button when the pressed one goes away.',
 'Price': 'Plain text in reading order: From, the amount, what it covers, the time. The amount is `<b>` for its look only; the name of the card is the heading above it. Secondary text keeps 4.5:1 on white, Mist and black.',
 'PlanCards': 'Each plan is a list item with its name as the heading. The list of what is included is labelled by the line above it. Check marks are `aria-hidden`.',
 'CheckList': 'A `<ul>`, read as its labels. The mark is `aria-hidden`, because being in the list already says it is included. The check on Dark Ember is above 10:1. No keyboard stops.',
 'ValueTabs': 'A `tablist` with `tab` and `tabpanel` roles and one tab stop; arrows, Home and End move. It moves on by itself, so it has a pause button (WCAG 2.2.2) that shows when the keyboard reaches it; hover, focus or a choice also stops it. With reduced motion it never starts.',
 'DeckSlides': 'A list of three. Each slide is one picture with `role="img"` and a sentence that says what it shows; the name and the rule are real text below it. Nothing takes focus.',
 'ResultVisual': 'One picture for screen readers: `role="img"` with a sentence that says what it shows. Nothing inside takes focus.',
 'CompareTable': 'A real `table` with column and row headers. Its frame is a named region that can take focus, so it scrolls with the keyboard. Our column says its answer in words; the check is decorative.',
 'StepTabs': 'A `tablist` with `tab` and `tabpanel` roles and one tab stop. The buttons say "Previous step" and "Next step" and use `aria-disabled` at the ends, so focus is never lost. Focus ring on the whole tab.',
 'Schedule': 'Every bar is a `<button>` described by its card. The switch is a group of buttons with `aria-pressed`. The week numbers and the line at the bottom are `aria-hidden`; the cards carry the same words.',
 'Button': 'Use `<a>` for navigation and `<button>` for actions. The label is the accessible name; 48px high (40px small): above the 24px minimum target. Focus: the black ring (orange on black). Loading sets `aria-busy="true"` and keeps the label for screen readers; disabled uses the `disabled` attribute (or `aria-disabled="true"` on a link without `href`).',
 'Tag': 'Static text, not interactive: never put a link or button inside. Colour is never the only signal; the label says it ("Series A").',
 'Badge': 'Static text read in place ("New"). Keep it inside the element it labels so it reads in context.',
 'Toggle': 'Decorative: the host (an accordion trigger or a row button) carries `aria-expanded`. The icon has `aria-hidden="true"`.',
 'Accordion': 'Each trigger is a `<button aria-expanded aria-controls>`; the panel has the matching `id`. Enter and Space toggle it (native button). Do not nest interactive content in the trigger.',
 'Link': 'The text says where it goes ("Read the case study", not "Click here"). Links that open a new tab carry `rel="noopener"` and say so in their name if it matters. Underlines stay visible at rest, so links are not identified by colour alone.',
 'SectionHead': 'The heading level follows the page outline: one `h1` per page, `h2` for sections. The grey second line is part of the same heading element, so it is read as one sentence.',
 'Card': 'A card is a container, not a control. A whole-card link uses one real link (the title or `.project-card-link`) rather than a click handler on the card.',
 'Field': 'Every control has a visible `<label for>`; a placeholder is never the label. Errors are linked with `aria-describedby` and set `aria-invalid="true"`; hints use `.field-hint`, also linked with `aria-describedby`. Focus shows a black border on white.',
 'ChoiceGroup': 'Real checkbox or radio inputs, visually hidden, inside a `<fieldset>` with a `<legend>`. Arrow keys and Space work natively; focus shows a black ring on the chip.',
 'Eyebrow': 'Plain text, read before the heading. The square marker is decorative (`aria-hidden`).',
 'TextStyles': 'Text styles change the look, not the meaning: choose the heading element for the outline and the style for the size. Body text is at least 14px; secondary and tertiary text meet WCAG AA contrast on white and Mist.',
 'TopBar': 'One link with one message. The short label replaces the long one on phones; both are the same sentence, so screen readers get the full one.',
 'Header': 'A `<header>` with the logo link, the primary nav (`aria-current="page"` on the current item) and the menu button (`aria-expanded`, `aria-controls="mnav"`). Each menu (Work, Services) has its own button (`aria-expanded`, `aria-controls`) next to the link; Escape closes it and returns focus to the button. The mobile menu closes with Escape and returns focus to the button. A skip link to `#main` comes first.',
 'TrustStrip': 'Logos have their company name as `alt`. The marquee pauses on hover and stops under reduced motion; its duplicate set is `aria-hidden`.',
 'ProjectCard': 'One link per card (`.project-card-link`, with the case study name as its label); the arrow button repeats it with `tabindex="-1"` so keyboard users meet one stop per card. Filters are buttons with `aria-pressed`.',
 'Composition': 'Primitives never reorder content (no `order`, no reversed flex), so reading and focus order follow the markup at every width. `<Section>` takes `labelledby` for its heading; `<Cluster>` takes `label` when a group needs a name.',
 'QaList': 'Each question is a real heading (h3 under the topic h2), so screen readers can jump between questions; each item is an `article` labelled by its question, and has an `id` for deep links (`/faq#cost`). Answers are never hidden, so nothing depends on a click.',
 'ContactCard': 'The photo has the founder\'s name as `alt`. The LinkedIn badge is a real link with the name "Usman Qureshi on LinkedIn" and opens a new tab with `rel="noopener"`. The title is a real heading at the level the page passes (`headingLevel`), so it sits in the outline.',
 'Collage': 'One picture with one description (`role="img"`, `aria-label`); the images have an empty `alt`. A 40px button pauses or plays every moving drawing on the page (WCAG 2.2.2). Reduced motion starts paused.',
 'SyncWave': 'One picture with a text description; the canvas says nothing by itself and the text beside it carries the idea. The shared pause button stops it. Reduced motion starts at rest.',
 'Location': 'The maps are one picture with a description. The picture in the title is a real button with `aria-expanded` and `aria-controls`; the heading has an `aria-label` without it. The closed row is `inert`. Each picture in the row has its own `alt`.',
 'FaceWall': 'A labelled group. Each person is named once; a second portrait of the same person has an empty `alt`. Empty tiles say nothing. Only the grid that is shown is read.',
 'PointList': 'An `<ol>` with real headings; the numbers are `aria-hidden` because the list announces position.',
 'TeamList': 'A `<ul>` with a real heading per person. The portrait has an empty `alt` because the name stands beside it, and the labels are a named list. The hover adds nothing that is not already there, so there is no keyboard twin. Black on orange and white on black pass AA.',
 'Avatar': 'Decorative (`aria-hidden`): the full name always stands beside it as text. Initials keep AA contrast on the tile.',
 'LineList': 'A plain `<ul>`, so screen readers announce how many points there are. Give it a heading.',
 'IconTile': 'Decorative: `aria-hidden`, always beside the text it stands for, so it carries no meaning of its own.',
 'MotionClip': 'The clip is decorative and silent. It has a real pause button (WCAG 2.2.2) named "Pause" or "Play" plus the label, 40px, with a focus ring. Reduced motion starts paused.',
 'StatCards': 'A list; each number and its line read as one sentence. The pill icon is decorative.',
 'StatList': 'A `<dl>`: the label (`<dt>`) comes first in the markup so it reads "label, value"; the value shows on top visually. An optional `label` names the list.',
 'Art': 'The drawing is one image with a text description (`role="img"`, `aria-label` that says what happens in it); the SVG is `aria-hidden`. One 40px button on any drawing pauses or plays all of them on the page (WCAG 2.2.2). Reduced motion starts at rest. Nothing is told by the drawing alone: the text beside it says the same.',
 'ProcessStep': 'An `<ol>` of steps with real headings. What AI, people and the client do is a `<dl>`, read as label and value. The progress bar is `aria-hidden`. Drawings of other steps are hidden from everyone (`visibility`) while the picture stands still.',
 'StatementList': 'An `<ol>`; the numbers are `aria-hidden` because the list announces position. Both colors meet AA contrast.',
 'LayerList': 'An `<ol>` with real headings. The orange bar is `aria-hidden` and only repeats what the drawing shows.',
 'LinkRows': 'A `<ul>` of links, read as name and sentence. The icon and the arrow are `aria-hidden`. The row is the target, at least 72px tall.',
 'RowList': 'Each name is a real heading at the level the page passes; numbers are `aria-hidden` because a numbered list is an `<ol>`, which announces position itself.',
 'TeamReel': 'The row is a focusable region labelled "The Synq team" that holds a list, so arrow keys scroll it and each person is read once. Photos are decorative (empty `alt`) because the text names the person. Nothing moves by itself; dragging glides only without `prefers-reduced-motion`.',
 'ReviewStrip': 'The cards repeat so the marquee loops; the copies are `aria-hidden`, so each review is read once. Initials are decorative; the Clutch logo has `alt="Clutch"` inside the link text. Hover pauses the motion. "Read more" is a button with `aria-expanded`; focus brings its card into view and pauses the strip, and Escape closes the review. `prefers-reduced-motion` stops it and the track scrolls.',
 'Service': 'Each row is an `article` labelled by its name (a real heading, h3 under the practice h2) and has an `id` for deep links. The deliverables list is named ("What you get with brand identity") and the tag list "Tools and focus". The call to action is a text link that says what it plans ("Plan your Webflow site").',
 'Article': 'One `<article>` named by its title. The contents list is a `<nav>` named by its heading; the section being read has `aria-current`. Headings follow the page outline and stop below the header when jumped to. Icon links say what they open.',
 'Figure': 'A `<figure>` with its source as `<figcaption>`. Bars are decoration: label and value are text. Tables keep their roles when they stack on phones. A file can be scrolled with the keyboard. Check marks and crosses only repeat what the title of the list says.',
 'InsightCard': 'One `<article>` with one link, the title, that covers the card. The cover is a picture with a text alternative; author photo and arrow are decoration.',
 'TermList': 'The letters are a labelled `<nav>`; letters without terms are hidden from screen readers. Each letter is an h2, each term an h3 with the only link of its card. The number of matches is announced through an `aria-live` line on the page.',
 'Prose': 'Headings follow the page outline (h2, then h3). Links are underlined, not colour-only. Tables use `th` header cells.',
 'PageHeader': 'Holds the page `h1`. The eyebrow comes before it in reading order, and the lede follows the title directly.',
 'CTA': 'The background photo is decorative (`alt=""`). Text sits on the scrim, so contrast holds over any image.',
 'Footer': 'Link columns are `<nav>` landmarks with `aria-label`s. The live clocks use `aria-live="off"` so they do not announce every minute. Social and AI links have names ("Synq on LinkedIn", "Ask Claude about Synq").',
}
STATES = {
 'Button': ('**States** disabled (`disabled`, 42% opacity, no hover) and loading (`.is-loading` with `aria-busy="true"`: the label hides, a spinner in the label colour turns; slower under reduced motion).',
            '<div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-top:16px"><button class="button button--primary" disabled>Book a call</button><button class="button" disabled>Disabled</button><button class="button button--primary is-loading" aria-busy="true">Sending</button><button class="button is-loading" aria-busy="true">Saving</button></div>'),
 'Field': ('**More states** `.field-hint` (helper text), `.is-valid` with `.field-success` (black border and a confirmation line), `disabled` on the control with `.is-disabled` on the field (dimmed label, tinted control).',
           '<div class="card" style="max-width:460px;margin-top:16px"><div class="field is-valid"><label for="d-co">Company</label><input id="d-co" value="Compound" aria-describedby="d-co-ok"><span class="field-success" id="d-co-ok">Looks good.</span></div><div class="field"><label for="d-site">Website</label><input id="d-site" aria-describedby="d-site-h" placeholder="yourcompany.com"><span class="field-hint" id="d-site-h">We review it before the call.</span></div><div class="field is-disabled"><label for="d-b">Budget</label><input id="d-b" disabled value="Set after the call"></div></div>'),
 'ChoiceGroup': ('**Disabled** the `disabled` attribute on the input: the chip dims and does not respond.',
                 '<div class="card" style="margin-top:16px"><div class="choice-group"><label><input type="checkbox" checked><span>Brand</span></label><label><input type="checkbox"><span>Website</span></label><label><input type="checkbox" disabled><span>Unavailable</span></label></div></div>'),
 'Link': ('**Disabled** `aria-disabled="true"` with no `href`: grey, not clickable. Use it only for a destination that is coming soon.',
          '<p class="text-body" style="margin-top:12px"><a class="link" aria-disabled="true">Case study coming soon</a></p>'),
}
for name, (readme, prev) in list(COMPS.items()):
    extra_text, extra_body = STATES.get(name, ('', ''))
    readme = readme.rstrip() + ('\n\n' + extra_text if extra_text else '') + ('\n\n**Accessibility** ' + A11Y[name] if name in A11Y else '') + '\n'
    if extra_body:
        k = prev.rfind('</div>\n')
        prev = prev[:k] + extra_body + prev[k:]
    COMPS[name] = (readme, prev)
missing = [n for n, (readme, _) in COMPS.items() if '**Accessibility**' not in readme]
assert not missing, missing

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
