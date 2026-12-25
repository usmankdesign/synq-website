# HISTORICAL: ran once during the 5.0 migration, against the static pages that src/ replaced.
"""One-time converter (5.0): generate the Astro project in src/ from the static pages, so
the first Astro build renders exactly the approved markup. After it runs, src/ is the source
of truth and the root *.html files are removed; this script is kept for the record.

Shared pieces become components (src/components): Icon, Button, TopBar, SiteHeader, MobileNav,
SiteFooter, Cta, TrustStrip, PageHeader, ProjectCard. Pages (src/pages) keep their own section
markup and use those components. Repeated inline SVGs become src/icons/*.svg."""
import re, os, json, hashlib, html as H
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
PAGES = {'index': 'index', 'work': 'work', 'intro': 'intro', 'contact': 'contact', 'case-compound': 'case-compound'}
SRC = {p: open(p + '.html').read() for p in PAGES}
os.makedirs('src/components', exist_ok=True); os.makedirs('src/layouts', exist_ok=True)
os.makedirs('src/pages', exist_ok=True); os.makedirs('src/icons', exist_ok=True); os.makedirs('src/data', exist_ok=True)

def esc(markup):
    """Raw HTML into Astro template text: braces become expressions."""
    return markup.replace('{', "\x00L").replace('}', "\x00R").replace("\x00L", "{'{'}").replace("\x00R", "{'}'}")
def part(s, a, b):
    i = s.index(a); j = s.index(b, i) + len(b); return s[i:j]

# ---------------------------------------------------------------- icons
ICON_NAMES = {}
def svg_key(v): return hashlib.md5(v.encode()).hexdigest()[:6]
NAMES = {'7f3404': 'star', '1ee5a1': 'close', '93234b': 'arrow-right', 'edf0fc': 'check', 'a38271': 'minus',
         'e7a0a8': 'arrow-right-thin', '7c582d': 'flag-pk', 'ea0a3f': 'flag-us', '2025c7': 'social-linkedin',
         '4653b3': 'social-x', 'e1ac9e': 'social-behance', '3953db': 'social-instagram', '10327e': 'play', 'c016d7': 'check-small'}
for p, s in SRC.items():
    for v in re.findall(r'<svg.*?</svg>', s, re.S):
        k = svg_key(v)
        if k in NAMES:
            ICON_NAMES[v] = NAMES[k]; open(f'src/icons/{NAMES[k]}.svg', 'w').write(v)
assert len(set(ICON_NAMES.values())) == len(NAMES), set(NAMES.values()) - set(ICON_NAMES.values())
def icons(markup):
    for v, n in sorted(ICON_NAMES.items(), key=lambda x: -len(x[0])):
        markup = markup.replace(v, f'\x01{n}\x02')
    return markup
def unicons(markup): return re.sub('\x01([\\w-]+)\x02', r'<Icon name="\1" />', markup)
def tpl(markup):
    """markup -> Astro template: icons swapped for <Icon>, braces escaped."""
    return unicons(esc(icons(markup)))

open('src/components/Icon.astro', 'w').write('''---
// One icon from src/icons, rendered inline exactly as drawn (currentColor where the icon uses it).
// <Icon name="arrow-right" />. Add an icon: save its SVG as src/icons/<name>.svg.
interface Props { name: string }
const all = import.meta.glob('../icons/*.svg', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const { name } = Astro.props;
const svg = all[`../icons/${name}.svg`];
if (!svg) throw new Error(`Unknown icon: ${name}`);
---
<Fragment set:html={svg} />
''')

# ---------------------------------------------------------------- Button
open('src/components/Button.astro', 'w').write('''---
// Button: <a> when href is set, otherwise <button>. See design-system/components/button.md.
// variant: default (outline) | primary (black) | inverse (white on black). size: md | sm. dot: the yellow status dot.
interface Props { href?: string; variant?: 'default' | 'primary' | 'inverse'; size?: 'md' | 'sm'; dot?: boolean; type?: 'button' | 'submit'; class?: string; [key: string]: any }
const { href, variant = 'default', size = 'md', dot = false, type = 'button', class: extra, ...rest } = Astro.props;
const cls = ['button', variant !== 'default' && `button--${variant}`, size === 'sm' && 'button--sm', extra].filter(Boolean).join(' ');
---
{href ? <a class={cls} href={href} {...rest}><slot />{dot && <span class="status-dot" aria-hidden="true"></span>}</a>
      : <button class={cls} type={type} {...rest}><slot />{dot && <span class="status-dot" aria-hidden="true"></span>}</button>}
''')

# ---------------------------------------------------------------- link helpers used by shell components
LINKS = '''const { home = false } = Astro.props;
// On the homepage, links to its own sections are in-page (#services); elsewhere they go to index.html#services.
const sec = (id: string) => (home ? `#${id}` : `index.html#${id}`);
// Service links open the matching service row: the homepage reads data-svc, other pages pass it on with data-x.
const svc = (id: string) => (home ? { 'data-svc': id } : { 'data-x': id });'''
W = SRC['work']; I = SRC['index']

# ---------------------------------------------------------------- TopBar
tb = part(W, '<a class="topbar"', '</a>')
tb_t = tpl(tb).replace('href="index.html#svc-engineering"', 'href={sec(\'svc-engineering\')} {...(home ? { \'data-svc\': \'svc-engineering\' } : {})}', 1)
open('src/components/TopBar.astro', 'w').write(f'---\n// Top bar: one announcement linking to a service. See design-system/components/top-bar.md.\ninterface Props {{ home?: boolean }}\n{LINKS}\nimport Icon from \'./Icon.astro\';\n---\n{tb_t}\n')

# ---------------------------------------------------------------- SiteHeader and MobileNav
NAV = [('work', 'Work'), ('services', 'Services'), ('stories', 'Testimonials'), ('why', 'Why Synq'), ('how', 'Process'), ('faq', 'FAQ'), ('contact', 'Contact')]
hdr = part(W, '<header', '</header>')
logo = part(hdr, '<a class="site-header-logo"', '</a>')
navul = part(hdr, '<ul class="site-nav"', '</ul>')
actions = part(hdr, '<div class="site-header-actions">', '</div>\n</div></header>')[:-len('\n</div></header>')]
assert hdr.startswith('<header class="site-header" id="hdr"><div class="container">\n')
header_t = f'''---
// Site header: logo, primary navigation with the sliding indicator, availability, the main call to action and the
// mobile menu button. See design-system/components/header.md.
// current: the nav item for this page; currentAria: false on sub-pages of that item (the case study under Work).
interface Props {{ home?: boolean; current?: string; currentAria?: boolean; bookHref?: string }}
{LINKS}
const {{ current, currentAria = true, bookHref = 'intro.html' }} = Astro.props;
import Button from './Button.astro';
const nav = {json.dumps(NAV)};
const page = (id: string) => (id === 'work' ? (home ? '#work' : 'work.html') : sec(id));
---
<header class="site-header" id="hdr"><div class="container">
{tpl(logo).replace('href="index.html"', "href={home ? '#top' : 'index.html'}")}
<ul class="site-nav" id="nav" {{...(home ? {{ 'data-spy': '' }} : {{}})}}><span class="site-nav-indicator" aria-hidden="true"></span>{{nav.map(([id, label]) => <li><a href={{page(id)}} data-s={{id}} class={{current === id ? 'is-active' : undefined}} aria-current={{current === id && currentAria ? 'page' : undefined}}>{{label}}</a></li>)}}</ul>
<div class="site-header-actions"><span class="availability"><i aria-hidden="true"></i>Q1 2027 open</span><Button href={{bookHref}} variant="primary" dot>Book a call</Button>
<button class="menu-button" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span></button></div>
</div></header>
'''
expect_actions = '<div class="site-header-actions"><span class="availability"><i aria-hidden="true"></i>Q1 2027 open</span><a class="button button--primary" href="intro.html">Book a call<span class="status-dot" aria-hidden="true"></span></a>\n<button class="menu-button" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span></button></div>'
assert actions == expect_actions, actions
open('src/components/SiteHeader.astro', 'w').write(header_t)

mn = part(W, '<nav class="mobile-nav"', '</nav>')
expect_mn = '<nav class="mobile-nav" id="mnav" hidden aria-label="Mobile"><div class="mobile-nav-links">' + ''.join(
    f'<a class="mobile-nav-link" href="{"work.html" if i == "work" else "index.html#" + i}" style="--i:{n}">{l}</a>' for n, (i, l) in enumerate(NAV)) + \
    '</div><div class="mobile-nav-footer"><a class="button button--primary" href="intro.html">Book a call<span class="status-dot" aria-hidden="true"></span></a><a class="mobile-nav-email link-inline" href="mailto:hello@synq.design">hello@synq.design</a><span class="availability"><i aria-hidden="true"></i>Now booking Q1 2027</span></div></nav>'
assert mn == expect_mn, mn
open('src/components/MobileNav.astro', 'w').write(f'''---
// Mobile navigation sheet, opened by the header's menu button below the 1080 tier. See design-system/components/header.md.
interface Props {{ home?: boolean; bookHref?: string }}
{LINKS}
const {{ bookHref = 'intro.html' }} = Astro.props;
import Button from './Button.astro';
const nav = {json.dumps(NAV)};
const page = (id: string) => (id === 'work' ? (home ? '#work' : 'work.html') : sec(id));
---
<nav class="mobile-nav" id="mnav" hidden aria-label="Mobile"><div class="mobile-nav-links">{{nav.map(([id, label], i) => <a class="mobile-nav-link" href={{page(id)}} style={{`--i:${{i}}`}}>{{label}}</a>)}}</div><div class="mobile-nav-footer"><Button href={{bookHref}} variant="primary" dot>Book a call</Button><a class="mobile-nav-email link-inline" href="mailto:hello@synq.design">hello@synq.design</a><span class="availability"><i aria-hidden="true"></i>Now booking Q1 2027</span></div></nav>
''')

# ---------------------------------------------------------------- SiteFooter
ft = part(W, '<footer', '</footer>')
ft_t = tpl(ft)
ft_t = re.sub(r'href="index\.html#([\w-]+)"', lambda m: f"href={{sec('{m.group(1)}')}}", ft_t)
ft_t = re.sub(r' data-x="([\w-]+)"', lambda m: f" {{...svc('{m.group(1)}')}}", ft_t)
open('src/components/SiteFooter.astro', 'w').write(f'---\n// Site footer: statement, Ask AI links, link columns, live location cards, Clutch rating, legal and social.\n// See design-system/components/footer.md.\ninterface Props {{ home?: boolean }}\n{LINKS}\nimport Icon from \'./Icon.astro\';\n---\n{ft_t}\n')

# ---------------------------------------------------------------- Cta, TrustStrip
cta = part(W, '<section class="cta"', '</section>')
cta_t = tpl(cta).replace('<section class="cta" aria-labelledby="ct-h">', '<section class="cta" id={id} aria-labelledby="ct-h">', 1)
cta_t = cta_t.replace('<a class="button button--inverse" href="intro.html">Book a call<span class="status-dot" aria-hidden="true"></span></a>', '<Button href="intro.html" variant="inverse" dot>Book a call</Button>')
cta_t = cta_t.replace('<a class="button" href="mailto:hello@synq.design">hello@synq.design</a>', '<Button href="mailto:hello@synq.design">hello@synq.design</Button>')
open('src/components/Cta.astro', 'w').write(f'---\n// Closing call to action with the parallax photo. See design-system/components/cta.md.\ninterface Props {{ id?: string }}\nconst {{ id }} = Astro.props;\nimport Button from \'./Button.astro\';\n---\n{cta_t}\n')
trust = part(W, '<div class="trust"', '</ul></div></div>')
for p in ('index', 'intro', 'contact'):
    assert trust in SRC[p], p
open('src/components/TrustStrip.astro', 'w').write(f'---\n// Client logo strip with the marquee. See design-system/components/trust-strip.md.\nimport Icon from \'./Icon.astro\';\n---\n{tpl(trust)}\n')

# ---------------------------------------------------------------- projects: data + ProjectCard
CARD = re.compile(r'<li class="project-card" data-c="(?P<c>[^"]*)"><a class="project-card-link" href="(?P<href>[^"]*)" aria-label="(?P<label>[^"]*)"></a>\n'
                  r'<div class="project-card-media"><img class="project-card-image" src="(?P<img>[^"]*)" alt="" loading="lazy"><span class="project-card-logo">(?P<logo>.*?)</span></div>\n'
                  r'<div class="project-card-body"><div class="project-card-meta"><b>(?P<name>[^<]*)</b><span class="(?P<tagcls>tag[^"]*)">(?P<tag>[^<]*)</span><time>(?P<year>[^<]*)</time></div>\n'
                  r'<div class="project-card-title"><h2>(?P<title>[^<]*)</h2><a class="project-card-action" href="(?P=href)" aria-label="(?P=label)" tabindex="-1">(?P<svg><svg.*?</svg>)</a></div>(?P<res>.*?)</div></li>', re.S)
projects = []
for m in CARD.finditer(W):
    d = m.groupdict(); logo = d['logo']
    lm = re.fullmatch(r'<img src="([^"]*)" alt="([^"]*)" loading="lazy">', logo); wm = re.fullmatch(r'<span class="project-card-wordmark">([^<]*)</span>', logo)
    rm = re.fullmatch(r'<div class="project-card-result"><strong>([^<]*)</strong><span>([^<]*)</span></div>', d['res'])
    assert (lm or wm) and (rm or d['res'] == ''), (logo, d['res'])
    assert ICON_NAMES.get(d['svg']) == 'arrow-right'
    projects.append({'categories': d['c'], 'href': d['href'], 'label': H.unescape(d['label']), 'image': d['img'],
                     'logo': {'src': lm.group(1), 'alt': H.unescape(lm.group(2))} if lm else None, 'wordmark': H.unescape(wm.group(1)) if wm else None,
                     'name': H.unescape(d['name']), 'tag': H.unescape(d['tag']), 'tagClass': d['tagcls'], 'year': d['year'],
                     'title': H.unescape(d['title']), 'result': {'value': H.unescape(rm.group(1)), 'label': H.unescape(rm.group(2))} if rm else None})
assert len(projects) == 8, len(projects)
open('src/data/projects.json', 'w').write(json.dumps(projects, indent=2, ensure_ascii=False) + '\n')
open('src/components/ProjectCard.astro', 'w').write('''---
// Project card for the Work grid and "More work". Data: src/data/projects.json. See design-system/components/project-card.md.
import Icon from './Icon.astro';
interface Props { project: { categories: string; href: string; label: string; image: string; logo: { src: string; alt: string } | null;
  wordmark: string | null; name: string; tag: string; tagClass: string; year: string; title: string; result: { value: string; label: string } | null } }
const { project: p } = Astro.props;
---
<li class="project-card" data-c={p.categories}><a class="project-card-link" href={p.href} aria-label={p.label}></a>
<div class="project-card-media"><img class="project-card-image" src={p.image} alt="" loading="lazy"><span class="project-card-logo">{p.logo ? <img src={p.logo.src} alt={p.logo.alt} loading="lazy"> : <span class="project-card-wordmark">{p.wordmark}</span>}</span></div>
<div class="project-card-body"><div class="project-card-meta"><b>{p.name}</b><span class={p.tagClass}>{p.tag}</span><time>{p.year}</time></div>
<div class="project-card-title"><h2>{p.title}</h2><a class="project-card-action" href={p.href} aria-label={p.label} tabindex="-1"><Icon name="arrow-right" /></a></div>{p.result && <div class="project-card-result"><strong>{p.result.value}</strong><span>{p.result.label}</span></div>}</div></li>
''')

def cards_to_components(markup, page):
    """Replace each project card with <ProjectCard>, by name."""
    def rep(m):
        name = H.unescape(m.group('name'))
        i = next(k for k, p in enumerate(projects) if p['name'] == name)
        return f'\x03{i}\x04'
    return CARD.sub(rep, markup)

# ---------------------------------------------------------------- PageHeader
open('src/components/PageHeader.astro', 'w').write('''---
// Page header: the opening block of an inner page. See design-system/components/page-header.md.
// The section and its container come from here; the eyebrow, title, lede and anything below go in the slot.
// variant: center | tall (or none). class: extra classes for the page's own layout hooks.
interface Props { variant?: 'center' | 'tall'; class?: string; labelledby: string }
const { variant, class: extra, labelledby } = Astro.props;
const cls = [extra, 'page-header', variant && `page-header--${variant}`].filter(Boolean).join(' ');
---
<section class={cls} aria-labelledby={labelledby}><div class="container"><slot /></div></section>
''')
PH = re.compile(r'<section class="(?P<extra>[\w-]+) page-header(?: page-header--(?P<v>center|tall))?" aria-labelledby="(?P<lb>[\w-]+)"><div class="container">(?P<body>.*?)</div></section>', re.S)

# ---------------------------------------------------------------- Layout
STYLES = ['tokens', 'base', 'layout', 'motion', 'components/topbar', 'components/header', 'components/button', 'components/eyebrow',
          'components/typography', 'components/trust', '?components/project-card', 'components/badge', 'components/tag', 'components/toggle',
          'components/accordion', 'components/link', 'components/section-head', 'components/card', 'components/field', 'components/choice',
          '?components/page-header', '@page', '?components/cta', 'components/footer']
open('src/layouts/Page.astro', 'w').write(f'''---
// The page shell every page uses: document head (stylesheets in the fixed cascade order), skip link, top bar,
// header, mobile nav, <main> and footer, then the scripts. See design-system/implementation.md.
// The page's own <head> tags (title, meta, canonical, JSON-LD) go in <Fragment slot="head">.
import TopBar from '../components/TopBar.astro';
import SiteHeader from '../components/SiteHeader.astro';
import MobileNav from '../components/MobileNav.astro';
import SiteFooter from '../components/SiteFooter.astro';
interface Props {{
  css: string;                 // the page stylesheet, e.g. 'pages/work'
  js?: string;                 // the page script, e.g. 'pages/work'
  home?: boolean;              // the homepage: in-page section links and scroll spy
  current?: string;            // nav item to mark as current
  currentAria?: boolean;       // false on a sub-page of that item
  bookHref?: string;           // where "Book a call" goes (Intro books on the page itself)
  projectCard?: boolean;       // the page lists projects
  pageHeader?: boolean;        // the page opens with the page header
  cta?: boolean;               // the page ends with the CTA section (default true)
}}
const {{ css, js, home = false, current, currentAria = true, bookHref = 'intro.html', projectCard = false, pageHeader = false, cta = true }} = Astro.props;
const order = {json.dumps(STYLES)};
const sheets = order.flatMap(s => s === '@page' ? [css] : s === '?components/project-card' ? (projectCard ? ['components/project-card'] : [])
  : s === '?components/page-header' ? (pageHeader ? ['components/page-header'] : [])
  : s === '?components/cta' ? (cta ? ['components/cta'] : []) : [s]);
const sprite = {json.dumps(part(W, '<svg width="0" height="0"', '</svg>'))};
---
<!DOCTYPE html>
<html lang="en">
<head>
<slot name="head" />
{{sheets.map(s => <link rel="stylesheet" href={{`css/${{s}}.css`}}>)}}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<TopBar home={{home}} />
<Fragment set:html={{sprite}} />

<SiteHeader home={{home}} current={{current}} currentAria={{currentAria}} bookHref={{bookHref}} />
<MobileNav home={{home}} bookHref={{bookHref}} />

<main id="main"><span id="top"></span>
<slot />
</main>

<SiteFooter home={{home}} />

<script src="js/site.js" is:inline></script>
{{js && <script src={{`js/${{js}}.js`}} is:inline></script>}}
</body>
</html>
''')

# ---------------------------------------------------------------- pages
for p in PAGES:
    s = SRC[p]
    head = s[s.index('<head>\n') + 7:s.index('<link rel="stylesheet" href="css/tokens.css">')]
    sheets = re.findall(r'<link rel="stylesheet" href="css/([^"]+)\.css">', s)
    pagecss = next(x for x in sheets if x.startswith('pages/'))
    flags = {'projectCard': 'components/project-card' in sheets, 'pageHeader': 'components/page-header' in sheets, 'cta': 'components/cta' in sheets}
    rebuilt = [x for x in (STYLES) if not x.startswith(('?', '@'))]
    order = []
    for x in STYLES:
        if x == '@page': order.append(pagecss)
        elif x == '?components/project-card': order += ['components/project-card'] if flags['projectCard'] else []
        elif x == '?components/page-header': order += ['components/page-header'] if flags['pageHeader'] else []
        elif x == '?components/cta': order += ['components/cta'] if flags['cta'] else []
        else: order.append(x)
    assert order == sheets, (p, order, sheets)
    js = [x for x in re.findall(r'<script src="js/([^"]+)\.js"></script>', s) if x != 'site']
    main = s[s.index('<main id="main"><span id="top"></span>') + len('<main id="main"><span id="top"></span>'):s.index('</main>')]
    home = p == 'index'
    hdr_p = part(s, '<header', '</header>')
    cur = re.search(r'data-s="(\w+)" class="is-active"( aria-current="page")?', hdr_p)
    book = re.search(r'<a class="button button--primary" href="([^"]+)">Book a call', hdr_p).group(1)
    # components inside main
    body = cards_to_components(main, p)
    body = icons(body)
    uses = set()
    if trust in body: body = body.replace(trust, '\x05TRUST\x06'); uses.add('TrustStrip')
    cta_here = re.search(r'<section class="cta"( id="(\w+)")? aria-labelledby="ct-h">', body)
    if cta_here:
        cta_src = part(body, cta_here.group(0), '</section>')
        assert cta_src.replace(cta_here.group(0), '<section class="cta" aria-labelledby="ct-h">', 1) == icons(cta), p
        body = body.replace(cta_src, f'\x05CTA{cta_here.group(2) or ""}\x06'); uses.add('Cta')
    phm = PH.search(body)
    if phm:
        uses.add('PageHeader')
        attrs = f'class="{phm.group("extra")}"' + (f' variant="{phm.group("v")}"' if phm.group('v') else '') + f' labelledby="{phm.group("lb")}"'
        body = body[:phm.start()] + f'\x05PH {attrs}\x06' + esc(phm.group('body')) + '\x05/PH\x06' + body[phm.end():]
        # the slot body was escaped already; protect it from the second escape below
        pre, rest = body.split('\x05PH ', 1); inner_attrs, rest = rest.split('\x06', 1); inner, post = rest.split('\x05/PH\x06', 1)
        body = esc(pre) + f'<PageHeader {inner_attrs}>' + inner + '</PageHeader>' + esc(post)
    else:
        body = esc(body)
    body = unicons(body)
    body = re.sub('\x03(\\d+)\x04', lambda m: f'<ProjectCard project={{projects[{m.group(1)}]}} />', body)
    body = body.replace('\x05TRUST\x06', '<TrustStrip />')
    body = re.sub('\x05CTA(\\w*)\x06', lambda m: f'<Cta id="{m.group(1)}" />' if m.group(1) else '<Cta />', body)
    if '<ProjectCard' in body: uses.add('ProjectCard')
    if '<Icon' in body: uses.add('Icon')
    head_t = head.replace('<script type="application/ld+json">', '<script type="application/ld+json" is:inline>')
    imports = '\n'.join(f"import {u} from '../components/{u}.astro';" for u in sorted(uses))
    if 'ProjectCard' in uses: imports += "\nimport projects from '../data/projects.json';"
    props = [f'css="{pagecss}"'] + ([f'js="{js[0]}"'] if js else []) + (['home'] if home else []) + \
            ([f'current="{cur.group(1)}"'] if cur else []) + (['currentAria={false}'] if cur and not cur.group(2) else []) + \
            ([f'bookHref="{book}"'] if book != 'intro.html' else []) + [k for k, v in flags.items() if v and k != 'cta'] + ([] if flags['cta'] else ['cta={false}'])
    page = f"---\nimport Page from '../layouts/Page.astro';\n{imports}\n---\n<Page {' '.join(props)}>\n<Fragment slot=\"head\">\n{head_t.rstrip()}\n</Fragment>\n{body.strip()}\n</Page>\n"
    open(f'src/pages/{p}.astro', 'w').write(page)
    print(p, sorted(uses), props)
