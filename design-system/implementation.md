# Implementation guide

## File structure

```
index.html  intro.html  contact.html  work.html  case-compound.html
css/
  tokens.css            all design tokens (source of truth)
  base.css              reset, body, headings, focus, skip link, reduced motion
  layout.css            .wrap container, .grid, section rhythm locks
  motion.css            reveal (.rv)
  components/           topbar, header, page-header, button, link, toggle, eyebrow,
                        typography, section-head, card, tag, badge, accordion, field,
                        choice, trust, project-card, cta, footer
  pages/                home, intro, contact, work, case-study
js/
  site.js               shared: header states, mobile nav, reveal, nav indicator
                        and scroll spy (data-spy), CTA parallax, location clocks
  pages/                home, intro, contact, work, case-study
tokens/tokens.json      DTCG export (generated)
templates/              page.html and PAGE.css: the starting point for a new page
tools/                  lint, QA, docs generators, migration scripts
design-system/          this documentation
```

## Cascade order

`tokens → base → layout → motion → topbar, header, button, eyebrow, typography, trust (+ project-card), badge, tag, toggle, accordion, link, section-head, card, field, choice, page-header → page → cta → footer`. This mirrors the approved cascade, where the CTA and footer styles came after page styles. Components never depend on a page file. A page file may only refine components inside that page's own sections.

## Building a new page

1. Copy `templates/page.html` to `<name>.html` and `templates/PAGE.css` to `css/pages/<name>.css`; fix the stylesheet link, title, meta and canonical URL.
2. Keep the top bar, header (seven nav items, `.is-active` on the current one), CTA and footer exactly as they are.
3. Open `<main>` with the page header (`.page-header`, `--center` for a standalone header, `--tall` when content follows inside it). Set the title size with a heading role and its width with `--measure-title-*`.
4. Compose the rest from components only: `.section-head` + `.eyebrow` to open each section, `.card` surfaces, `.button`, `.link`, `.tag`, `.accordion`, `.field`, `.choice-group`, text-style classes. Copy the markup from the component specs (`components/*.md`) or the Claude design system.
5. Page CSS may only lay things out, with tokens: grid templates (`--grid-cols-*`, `--grid-split-*`), containers (`--container-*`), measures (`--measure-*`), gaps (`--space-*`). A pattern needed twice becomes a component in `css/components/` with component tokens, a spec and a Claude design system card.
6. Add the page to `PAGES` in `tools/snap.py` (and to `functional.py` and `states.py` if it has behaviour), then run `python3 tools/check.py`. Check 280px, keyboard focus and reduced motion by hand.

## Writing CSS

- Use tokens for every value: component tokens inside components, semantic tokens on pages, primitives only when no role fits. A literal colour, size, space, radius, shadow, duration, easing, line length or grid template in `css/` is a bug, and so is a palette colour (`--color-black-a150`) outside `tokens.css`: use a role (`--color-ornament`). `tools/lint_tokens.py` catches both.
- Pick the highest layer that fits: component token, then semantic, then primitive.
- Keep selectors shallow: one class, or a class plus a child. Avoid IDs for styling (the only ID hooks are for scripts).
- Use `!important` only where listed in `governance/exceptions.md` (reduced motion, section rhythm and eyebrow locks, mobile nav, a card hover). Do not add new ones.
- Scale with `clamp()` tokens; use media queries only to change layout.

## Writing JS

- Shared behaviour goes in `js/site.js` as a self-contained module that checks for its element before running.
- Page behaviour goes in `js/pages/{page}.js`.
- No inline scripts except JSON-LD structured data.

## Quality checks

One command runs everything against the latest approved baseline:

```bash
python3 tools/check.py            # or: python3 tools/check.py approved-3.0.0
```

It runs, in order: `lint_tokens.py` (system rules), `snap.py` + `diff.py` (5 pages x 5 widths against the baseline), `functional.py` (44 behaviour checks) and `states.py` (589 hover and focus states). It passes when the lint is clean and behaviour is unchanged; review every screenshot and state difference. When something moved, `python3 tools/layout_diff.py /tmp/basesite . <page> <width>` names the elements that changed size.

`snap.py` captures every animation at its end state and freezes the clock, timers and slideshow, so two runs of the same build match. Requires Python 3 and Playwright with Chromium.

After token edits also run `prune_tokens.py`, `format_tokens.py`, `foundation_docs.py` and `token_reference.py` (see [foundations/tokens.md](foundations/tokens.md)).

## Moving to Astro on Cloudflare

The planned production build maps one to one:
- `css/tokens.css`, `base.css`, `layout.css`, `motion.css` → global styles imported in the base layout.
- Each `css/components/*.css` → the `<style>` of an Astro component (`Header.astro`, `Button.astro`, `Footer.astro`…) or a global import.
- Each page HTML → `src/pages/*.astro`; shared markup (top bar, header, CTA, footer) becomes components.
- `js/site.js` modules → small client scripts on their components.
- `tokens/tokens.json` can feed Figma variables or Style Dictionary.

Re-run the screenshot suite against the Astro build before switching domains.
