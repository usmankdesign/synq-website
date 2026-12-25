# Implementation guide

## File structure

```
index.html  intro.html  contact.html  work.html  case-compound.html
css/
  tokens.css            all design tokens (source of truth)
  base.css              reset, body, headings, focus, skip link, reduced motion
  layout.css            .wrap container, .grid, section rhythm locks
  motion.css            reveal (.rv)
  components/           topbar, header, button, eyebrow, typography, trust,
                        project-card, cta, footer
  pages/                home, intro, contact, work, case-study
js/
  site.js               shared: header states, mobile nav, reveal, nav indicator
                        and scroll spy (data-spy), CTA parallax, location clocks
  pages/                home, intro, contact, work, case-study
tokens/tokens.json      DTCG export (generated)
tools/                  QA and migration scripts
design-system/          this documentation
```

## Cascade order

`tokens → base → layout → motion → topbar, header, button, eyebrow, typography, trust (+ project-card), badge, tag, toggle, accordion, link, section-head, card, field, choice → page → cta → footer`. This mirrors the approved cascade, where the CTA and footer styles came after page styles. Components never depend on a page file. A page file may only refine components inside that page's own sections.

## Building a new page

1. Copy `templates/page.html` to `<name>.html` and `templates/PAGE.css` to `css/pages/<name>.css`; fix the stylesheet link, title, meta and canonical URL.
2. Keep the top bar, header (seven nav items, `.on` on the current one), CTA and footer exactly as they are.
3. Compose `<main>` from components only: `.section-head` + `.eb` to open each section, `.card` surfaces, `.btn`, `.link`, `.tag`, `.accordion`, `.field`, `.choice-group`, text-style classes. Copy the markup from the component docs or the Claude design system.
4. Page CSS may only lay things out (grid columns, order, gaps, widths) and must use tokens. A pattern needed twice becomes a component in `css/components/` with component tokens, documented here and in the Claude design system.
5. Check 1440, 1024, 768, 390 and 320px, keyboard focus and reduced motion; add the page to `tools/snap.py`, `functional.py` and `states.py`.

## Writing CSS

- Use tokens for every value: component tokens inside components, semantic tokens on pages, primitives only when no role fits. A literal colour, size, space, radius, shadow, duration or easing in `css/` is a bug.
- Pick the highest layer that fits: component token, then semantic, then primitive.
- Keep selectors shallow: one class, or a class plus a child. Avoid IDs for styling (the only ID hooks are for scripts).
- Use `!important` only where listed in `governance/exceptions.md` (reduced motion, section rhythm and eyebrow locks, mobile nav, a card hover). Do not add new ones.
- Scale with `clamp()` tokens; use media queries only to change layout.

## Writing JS

- Shared behaviour goes in `js/site.js` as a self-contained module that checks for its element before running.
- Page behaviour goes in `js/pages/{page}.js`.
- No inline scripts except JSON-LD structured data.

## Quality checks

Run before every commit that touches `css/`, `js/` or HTML:

```bash
python3 tools/snap.py . /tmp/after           # deterministic screenshots, 5 pages × 5 widths
python3 tools/diff.py /tmp/base /tmp/after   # expect: TOTAL differing: 0 (unless the change is approved)
python3 tools/functional.py /tmp/basesite .  # behaviour parity, expect 0 mismatches
python3 tools/states.py /tmp/basesite .      # hover and focus styles, expect 0 mismatches
python3 tools/css_usage.py                   # dead CSS report
python3 tools/prune_tokens.py                # remove tokens nothing references
python3 tools/format_tokens.py               # after token edits: re-sort and regenerate tokens.json
```

Make the baseline with `git worktree add /tmp/basesite <approved commit>` and `python3 tools/snap.py /tmp/basesite /tmp/base`. The current approved baseline is the tag `approved-2.0.0`. `snap.py` captures every animation at its end state and freezes the clock, timers and slideshow, so two runs of the same build always match. Requires Python 3 and Playwright with Chromium.

## Moving to Astro on Cloudflare

The planned production build maps one to one:
- `css/tokens.css`, `base.css`, `layout.css`, `motion.css` → global styles imported in the base layout.
- Each `css/components/*.css` → the `<style>` of an Astro component (`Header.astro`, `Button.astro`, `Footer.astro`…) or a global import.
- Each page HTML → `src/pages/*.astro`; shared markup (top bar, header, CTA, footer) becomes components.
- `js/site.js` modules → small client scripts on their components.
- `tokens/tokens.json` can feed Figma variables or Style Dictionary.

Re-run the screenshot suite against the Astro build before switching domains.
