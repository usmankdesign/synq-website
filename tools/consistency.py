"""Check that every repeated thing on the site is the same everywhere, as the browser really renders it.

The lint proves each value is a token; it cannot see that two sibling cards use different ones. This opens every page at
five widths and compares:
  siblings   every group of repeated blocks (cards, list items, articles): type, padding, margins, corners and gaps match
  columns    in a card, the title and the text under it have one width, and that width is the same in every sibling card
  pictures   a picture inside a card is inset by --card-media-inset on every side it touches, with --card-radius-inset corners
  heads      every section title is heading-2, its lede is body text, and the content starts --space-content-gap below
             (--space-content-gap-lg after <SectionHead gap="lg">)
  titles     the space under a heading: --space-heading-gap from heading-4 up, --space-title-gap in cards below that
  sections   the same left and right edges, and section padding is 0 or --space-section
             (--section-space-continue above <Section space="continue">)
  links      every text link has the one link style: 1px moving underline, --color-link, no browser underline
  avatars    a client photo fills its frame
  lines      the line under the price takes the same number of lines in every plan card of a row
  grids      cards in a grid are --space-card-gap apart
Deliberate differences are listed in ON_PURPOSE with the reason, and in design-system/governance/exceptions.md.
usage: python3 tools/consistency.py [site_dir]        (default: dist)"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rhythm import WIDTHS, pages
from serve import local_only, serve

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'dist')

# (kind, text that the finding contains, reason)
ON_PURPOSE = [
    ('sections', '["section.section.section--flush-bottom.section--muted.section--tool"]', 'Usman, 2027-01-02: the opened plan of the migration planner is as wide as a whole article, text and side column (Section width="tool")'),
    ('siblings', 'div.pricing-offers > div.pricing-row', 'the offers in pairs have the price at the right and no button; the three main offers have both under the name'),
    ('siblings', 'face-wall-column', 'the columns of the face wall start at different heights, like tiles in motion'),
    ('titles', '"Landing page"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Website Build"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Ongoing partnership"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Fast brand sprint"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Full brand system"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"You"', 'a lane name and its caption in the schedule read as one label, like a list row'),
    ('titles', '"Strategy"', 'the same lane label in the schedule'),
    ('titles', '"Design"', 'the same lane label in the schedule'),
    ('titles', '"Build"', 'the same lane label in the schedule'),
    ('titles', '"UX audit"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Product design project"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Mobile app design"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Design + Development"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Ongoing product design"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Ongoing app design"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Short animation"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Product launch video"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Seed deck"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Series A deck"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Migration plan"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Website migration"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Architecture"', 'the same lane label in the schedule'),
    ('titles', '"Front end"', 'the same lane label in the schedule'),
    ('titles', '"Back end"', 'the same lane label in the schedule'),
    ('titles', '"Content"', 'the same lane label in the schedule'),
    ('titles', '"Launch"', 'the same lane label in the schedule'),
    ('titles', '"Next.js website"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Research and UX"', 'the same lane label in the schedule'),
    ('titles', '"UI design"', 'the same lane label in the schedule'),
    ('titles', '"Handoff and build"', 'the same lane label in the schedule'),
    ('titles', '"Review"', 'the same lane label in the schedule'),
    ('titles', '"Findings"', 'the same lane label in the schedule'),
    ('titles', '"Story"', 'the same lane label in the schedule'),
    ('titles', '"Motion"', 'the same lane label in the schedule'),
    ('titles', '"Framer landing page"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Framer website"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Webflow landing page"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Webflow website"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Astro landing page"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Astro website"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"One feature"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"First version"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"AI workflow"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Conversion audit"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Monthly SEO and AEO"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Product design"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Website design and build"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Look"', 'the same lane label in the schedule'),
    ('titles', '"Rank"', 'the same lane label in the schedule'),
    ('titles', '"Show"', 'the same lane label in the schedule'),
    ('titles', '"Numbers"', 'the same lane label in the schedule'),
    ('titles', '"Pages"', 'the same lane label in the schedule'),
    ('titles', '"Research"', 'the same lane label in the schedule'),
    ('titles', '"Site"', 'the same lane label in the schedule'),
    ('titles', '"Test"', 'the same lane label in the schedule'),
    ('titles', '"Code audit"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"MVP cleanup"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it'),
    ('titles', '"Development"', 'the name on a plan card is followed by the price, a figure and not text; the figure has its own space above it; also a lane label in the schedule'),
    ('titles', '"Plan"', 'the same lane label in the schedule'),
    ('titles', '"Audit"', 'the same lane label in the schedule'),
    ('titles', '"Interface"', 'the same lane label in the schedule'),
    ('titles', '"Engineering"', 'the same lane label in the schedule'),
    ('siblings', 'div.scene', 'inside a picture of a development page: one shows code, the next a message or a list; the cards and panels around the pictures are still compared'),
    ('titles', '"A big customer sends a security', 'a card that lies behind the first one in the stack, drawn at 97% or 94% of its size; the first card, at full size, is measured'),
    ('titles', '"Developers want to start again', 'a card that lies behind the first one in the stack, drawn at 97% or 94% of its size; the first card, at full size, is measured'),
    ('titles', '"It slows down with real users', 'a card that lies behind the first one in the stack, drawn at 97% or 94% of its size; the first card, at full size, is measured'),
    ('titles', '"No two screens look alike', 'a card that lies behind the first one in the stack, drawn at 97% or 94% of its size; the first card, at full size, is measured'),
    ('titles', '"You are in good shape.', 'a card that lies behind the first one in the stack, drawn at 97% or 94% of its size; the first card, at full size, is measured'),
    ('siblings', 'ul.visual-frames', 'one page drawn at three screen sizes: the difference is the picture'),
    ('siblings', 'ul.visual-menu', 'the steps of a folder tree: the indent shows what is inside what'),
    ('siblings', '.visual-versions', 'one slide drawn twice, before and after: the difference is the picture'),
    ('siblings', '.visual-layouts', 'six small drawings of slide layouts, each with its own shapes'),
    ('siblings', '.deck-slide-', 'the vision slide is one large line over a photo, the other two have a small line above a drawing'),
    ('siblings', 'div.visual-frame > ', 'inside the picture of a tab: each shows a different screen, some fill their window from edge to edge; the texts beside it are still compared'),
    ('siblings', 'div.visual-flow', 'the steps of one flow: the chosen step has a black outline, the good end a orange icon'),
    ('siblings', 'div.visual-stack > div.visual-card', 'the store card has a search field, the card above it does not'),
    ('siblings', 'ul.visual-states', 'one card in four states: a message stands in the center, a list starts at the edge'),
    ('siblings', '.schedule-', 'lanes and steps of the schedule sit where their dates put them'),
    ('siblings', '.sty', 'the open story is laid out differently from the closed ones'),
    ('siblings', '.hc', 'the open step is laid out differently from the closed ones'),
    ('siblings', '.lg2', 'the two halves of the 80/20 figure mirror each other'),
    ('siblings', '.prose', 'long-form text: the first heading has no space above it'),
]

JS = r"""() => {
  const out = [], box = e => e.getBoundingClientRect(), css = getComputedStyle, near = (a, b, t = 1) => Math.abs(a - b) <= t;
  const probe = document.createElement('div'); probe.style.position = 'absolute'; document.body.append(probe);
  const px = v => { probe.style.height = v; return box(probe).height; };
  const T = { inset: px('var(--card-media-inset)'), cardGap: px('var(--space-card-gap)'), radius: px('var(--card-radius-inset)'), content: px('var(--space-content-gap)'), contentLg: px('var(--space-content-gap-lg)'), section: px('var(--space-section)'), sectionContinue: px('var(--section-space-continue)'),
    heading: px('var(--space-heading-gap)'), title: px('var(--space-title-gap)'), h2: px('var(--text-heading-2-size)'), h4: px('var(--text-heading-4-size)'), h5: px('var(--text-heading-5-size)'), body: px('var(--text-body-size)') };
  probe.remove();
  const shown = e => e.checkVisibility() && box(e).width > 1 && box(e).height > 1;
  const name = e => e.tagName.toLowerCase() + [...e.classList].filter(c => !/^(is-|reveal$)/.test(c)).map(c => '.' + c).join('');
  const text = e => e.textContent.trim().replace(/\s+/g, ' ').slice(0, 32);
  const add = (kind, where, what) => out.push([kind, where, what]);
  const main = document.querySelector('main');
  let measured = 0;

  // siblings and columns
  const PROPS = ['fontSize', 'lineHeight', 'letterSpacing', 'fontWeight', 'textWrap', 'paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft', 'marginBottom', 'borderTopLeftRadius', 'maxWidth', 'columnGap', 'rowGap', 'textAlign'];
  const steps = (e, root) => { const p = []; for (let x = e; x !== root; x = x.parentElement) p.unshift(x.tagName.toLowerCase() + (x.classList[0] && !/^(is-|reveal$)/.test(x.classList[0]) ? '.' + x.classList[0] : '')); return p.join(' > '); };
  for (const parent of main.querySelectorAll('*')) {
    const groups = {};
    for (const c of parent.children) if (/^(LI|ARTICLE|FIGURE|DIV)$/.test(c.tagName) && shown(c)) (groups[c.tagName + '.' + (c.classList[0] || '')] ??= []).push(c);
    for (const [k, all] of Object.entries(groups)) {
      if (all.length < 2 || k === 'DIV.' && !all[0].children.length) continue;
      const seen = {};
      all.forEach((item, i) => {
        const own = {};
        for (const d of [item, ...item.querySelectorAll('*')]) {
          if (!shown(d) || d.closest('svg')) continue;
          const key = steps(d, item); if (own[key]) continue; own[key] = 1; measured++;
          const s = css(d);
          for (const p of PROPS) {
            // the first and last item of a list may drop the space towards the edge
            if (d === item && /padding|marginBottom/.test(p) && (i === 0 || i === all.length - 1) && !item.matches('.card')) continue;
            if (d === item && /font|lineHeight|letter/.test(p)) continue;              // a wrapper's own type shows only through its children
            (seen[key + ' ' + p] ??= new Set()).add(s[p]);
          }
        }
      });
      for (const [what, v] of Object.entries(seen)) if (v.size > 1) add('siblings', name(parent) + ' > ' + k.toLowerCase(), what + ': ' + [...v].join(' / '));
    }
  }
  const cards = [...main.querySelectorAll('.card, .project-card')].filter(shown);
  const columns = new Map();
  for (const c of cards) {
    const h = [...c.querySelectorAll('h2, h3, h4')].find(shown); if (!h) continue;
    const p = h.nextElementSibling; if (!p || !p.matches('p') || !shown(p) || box(p).top < box(h).bottom - 1) continue;
    measured++;
    const lines = Math.round(box(h).height / parseFloat(css(h).lineHeight));
    if (lines > 1 && !near(box(h).width, box(p).width)) add('columns', name(c), `"${text(h)}" is ${Math.round(box(h).width)}px wide, its text ${Math.round(box(p).width)}px`);
    const key = c.parentElement; if (!columns.has(key)) columns.set(key, []); if (!c.matches('.hc, .sty')) columns.get(key).push([c, box(p).width]);
  }
  for (const [k, v] of columns) { const w = v.map(x => x[1]); if (w.length && Math.max(...w) - Math.min(...w) > 1) add('columns', name(k), 'text widths differ between cards: ' + w.map(Math.round).join(' / ')); }

  // pictures in cards: found by size, so a new card cannot skip it
  for (const c of cards) {
    if (c.matches('.hc:not(.is-active), .sty:not(.is-active)') && innerWidth > 900) continue;     // a closed panel is all picture
    const img = [...c.querySelectorAll('img')].find(i => shown(i) && box(i).width > 160); if (!img) continue;
    let f = img; while (f.parentElement !== c && (parseFloat(css(f).borderTopLeftRadius) === 0)) f = f.parentElement;
    const a = box(c), b = box(f), sides = { left: b.left - a.left, top: b.top - a.top, right: a.right - b.right, bottom: a.bottom - b.bottom };
    measured++;
    const off = Object.entries(sides).filter(([, v]) => v < 40 && !near(v, T.inset));
    if (off.length) add('pictures', name(c), off.map(([k, v]) => `${k} ${Math.round(v)}px`).join(', ') + ` (want ${T.inset})`);
    const want = T.radius;
    if (!near(parseFloat(css(f).borderTopLeftRadius), want)) add('pictures', name(c), `corner ${css(f).borderTopLeftRadius} (want ${want}px)`);
  }

  // section heads
  for (const h of main.querySelectorAll('.section-head')) {
    if (!shown(h)) continue; measured++;
    const t = h.querySelector('h2'), p = h.querySelector(':scope > p:not(.eyebrow)'), where = `"${text(t || h)}"`;
    if (p && parseFloat(css(p).fontSize) !== T.body) add('heads', where, `lede is ${css(p).fontSize} (want ${T.body}px)`);
    let n = h; while (n && !n.nextElementSibling && !n.matches('section')) n = n.parentElement; n = n && !n.matches('section') && n.nextElementSibling;
    if (n && shown(n)) { const g = box(n).top - box(h).bottom, want = h.classList.contains('section-head--gap-lg') ? T.contentLg : T.content; if (!near(g, want)) add('heads', where, `content starts ${Math.round(g)}px below (want ${want})`); }
  }
  for (const t of main.querySelectorAll('.section-title')) if (shown(t)) {
    measured++; const s = parseFloat(css(t).fontSize); if (!near(s, T.h2, .1) && !t.closest('.mw')) add('heads', `"${text(t)}"`, `title is ${s}px (want ${T.h2})`);
    const n = t.nextElementSibling; if (n && n.matches('p') && shown(n) && parseFloat(css(n).fontSize) !== T.body) add('heads', `"${text(t)}"`, `lede is ${css(n).fontSize} (want ${T.body}px)`);
  }

  // the space under headings
  for (const h of main.querySelectorAll('h1, h2, h3, h4')) {
    const p = h.nextElementSibling; if (!shown(h) || !p || !p.matches('p') || !shown(p) || h.closest('.prose')) continue;
    const g = box(p).top - box(h).bottom; if (g < 0 || box(p).left > box(h).right) continue;
    measured++; const s = parseFloat(css(h).fontSize), small = s <= T.h5 + .1, want = small ? T.title : T.heading;
    if (!h.closest('.section-head--split, .row-list') && !near(g, want)) add('titles', `"${text(h)}"`, `${Math.round(g)}px to the text (want ${want})`);
  }

  // sections: edges and padding
  const edges = {};
  for (const s of main.querySelectorAll('section')) {
    if (!shown(s) || s.matches('.page-header, .hero, .cta, .faq-section')) continue; measured++;
    for (const side of ['paddingTop', 'paddingBottom']) { const v = parseFloat(css(s)[side]), want = side === 'paddingTop' && s.matches('.section--continue') ? T.sectionContinue : T.section; if (v && !near(v, want)) add('sections', name(s), `${side} ${v}px (want 0 or ${want})`); }
  }
  for (const c of main.querySelectorAll('.container')) if (shown(c)) { const s = css(c), l = Math.round(box(c).left + parseFloat(s.paddingLeft)); (edges[l] ??= []).push(name(c.closest('section') || c)); }
  if (Object.keys(edges).length > 1) add('sections', 'content edges', JSON.stringify(edges));

  // text links: anything that is not a button, a menu, a chip, a whole-card link or a whole-row link (.link-row, .link-card, .route-card, .term-card, the title of an .insight-card, the name in .team-list); .article-contents and .term-letters are menus, .article-pills and a.tag are chips
  const linkColor = (() => { const a = document.createElement('a'); a.className = 'link'; main.append(a); const c = css(a).color; a.remove(); return c; })();
  for (const a of main.querySelectorAll('a')) {
    if (!a.textContent.trim() || a.matches('.button, .tag, .avail, .link-row, .link-card, .route-card, .link--inverse, [aria-disabled="true"], [aria-label]') || a.closest('.toc, .article-contents, .article-pills, .term-letters, .term-card, .insight-card :is(h2, h3), .team-list-name')) continue; measured++;
    const s = css(a), wrong = [];
    if (!s.backgroundImage.startsWith('linear-gradient') || s.backgroundSize !== '100% 1px') wrong.push('no moving underline');
    if (s.textDecorationLine !== 'none') wrong.push('browser underline');
    if (s.color !== linkColor) wrong.push(`colour ${s.color} (want ${linkColor})`);
    if (wrong.length) add('links', `"${text(a)}"`, wrong.join(', '));
  }

  // a client photo fills its avatar
  for (const i of main.querySelectorAll('.avatar img')) {
    if (!shown(i)) continue; measured++;
    const a = box(i), b = box(i.parentElement);
    if (!near(a.width, b.width) || !near(a.height, b.height)) add('avatars', name(i.parentElement), `photo ${Math.round(a.width)}x${Math.round(a.height)} in a ${Math.round(b.width)}x${Math.round(b.height)} frame`);
  }

  // plan cards side by side: the line under the price has the same number of lines in each
  for (const g of document.querySelectorAll('.plan-cards')) {
    const t = [...g.querySelectorAll('.plan-text')].filter(shown); if (t.length < 2 || !near(box(g.children[0]).top, box(g.children[1]).top)) continue; measured++;
    const n = t.map(e => Math.round(box(e).height / parseFloat(css(e).lineHeight)));
    if (new Set(n).size > 1) add('lines', name(g), `the text under the price takes ${n.join(', ')} lines`);
  }

  // grids of cards
  for (const g of new Set(cards.map(c => c.parentElement))) {
    const kids = [...g.children].filter(e => shown(e) && e.matches('.card, .project-card')); if (kids.length < 2 || !/flex|grid/.test(css(g).display)) continue; measured++;
    const row = kids[1], a = box(kids[0]), b = box(row), gap = b.left >= a.right - 1 ? b.left - a.right : b.top - a.bottom;
    if (g.matches('.cases')) continue;                                                            // full-width rows use --space-row-gap
    if (!near(gap, T.cardGap) && gap > 0) add('grids', name(g), `cards are ${Math.round(gap)}px apart (want ${T.cardGap})`);
  }
  return { out, measured };
}"""


def measure(job):
    base, w, names = job; rows, n = [], 0
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_context(viewport={'width': w, 'height': 900}, reduced_motion='reduce').new_page()
        pg.route('**/*', local_only)
        for page in names:
            pg.goto(f'{base}/{page}', wait_until='load')
            pg.evaluate("document.querySelector('#plan[hidden]')?.removeAttribute('hidden')")      # the migration plan is closed until a scan: look at it open
            pg.add_style_tag(content='.reveal{transform:none!important}')
            r = pg.evaluate(JS); n += r['measured']
            rows += [(page, w, *x) for x in r['out']]
        b.close()
    return rows, n


if __name__ == '__main__':
    bad, purpose, seen = {}, set(), 0
    with serve(SITE) as base, ProcessPoolExecutor(3) as pool:
        names = sorted(pages(SITE))
        for rows, n in pool.map(measure, [(base, w, names) for w in WIDTHS]):
            seen += n
            for page, w, kind, where, what in rows:
                why = next((r for k, t, r in ON_PURPOSE if k == kind and (t in where or t in what)), None)
                if why: purpose.add((kind, where.split(' > ')[0], why)); continue
                bad.setdefault((kind, where, page), []).append((w, what))
    for (kind, where, page), rows in sorted(bad.items()):
        print(f'{kind:9} {page:26} {where}'); [print(f'            {w}px: {what}') for w, what in rows[:6]]
    print(f'consistency: {seen} things measured, {len(bad)} problems, {len(purpose)} differences on purpose')
    sys.exit(1 if bad else 0)
