# Implementation guide

## File structure

```
src/
  layouts/Page.astro    the page shell: head and stylesheets, skip link, top bar, header,
                        mobile nav, <main>, footer, scripts
  components/           Astro components: TopBar, SiteHeader, MobileNav, SiteFooter, PageHeader,
                        Cta, TrustStrip, ProjectCard, Button, TextLink, Eyebrow, SectionHead,
                        Card, Tag, Icon
  pages/                index, work, intro, contact, and one
                        projects/<company> per case study (.astro)
  icons/                the icon set: one SVG per icon, rendered by <Icon name="...">
  data/case-studies.json  the full case studies, rendered by <CaseStudy>
  data/projects.json    the case studies shown on Work and under "More work"
css/
  tokens.css            all design tokens (source of truth)
  base.css              reset, body, headings, focus, skip link, .sr-only, reduced motion
  layout.css            .container, .grid, section rhythm locks
  motion.css            reveal (.reveal, .is-visible)
  components/           one stylesheet per component
  pages/                home, intro, contact, work, case-study: layout only
js/
  site.js               shared: header states, mobile nav, reveal, nav indicator
                        and scroll spy (data-spy), CTA parallax, location clocks, accordion
  pages/                home, intro, contact, work, case-study
dist/                   the built site (npm run build); never edit
tokens/tokens.json      DTCG export (generated)
templates/              page.astro and PAGE.css: the starting point for a new page
tools/                  lint, accessibility, QA, docs generators, migration scripts
design-system/          this documentation
.github/workflows/      CI: the checks on every push
```

`npm run build` writes the static site to `dist/` (flat files: `projects.html`) and copies `css/`, `js/`, `img/` and `llms.txt` into it. `npm run preview` serves it.

## Cascade order

`tokens → base → layout → motion → topbar, header, button, eyebrow, typography, trust (+ project-card), badge, tag, toggle, accordion, link, section-head, card, field, choice, page-header → page → cta → footer`. This mirrors the approved cascade, where the CTA and footer styles came after page styles. `src/layouts/Page.astro` writes the links in this order; a page passes its stylesheet (`css`) and switches (`projectCard`, `pageHeader`, `cta`). Components never depend on a page file. A page file may only refine components inside that page's own sections.

## How the CSS is built

The site follows CUBE CSS (Composition, Utility, Block, Exception) in native cascade layers, declared once at the top of `css/tokens.css`:

```css
@layer tokens, base, composition, components, pages, utilities;
```

| Layer | Files | Holds |
|---|---|---|
| `tokens` | `tokens.css` | custom properties only |
| `base` | `base.css`, `motion.css` | reset, elements, focus, reduced motion |
| `composition` | `layout.css`, `composition.css` | `.container`, `.grid`, `.section`, `.stack`, `.cluster`, `.row`, `.grid-auto`, `.switcher`, `.flow` |
| `components` | `components/*.css` | every block (`.button`, `.card`, `.project-card`...) |
| `pages` | `pages/*.css` | page compositions that the primitives cannot express |
| `utilities` | `utilities.css` | single-purpose helpers (`.sr-only`, `.text-secondary`) |

A later layer always wins over an earlier one whatever the selector's specificity, so a page can place a component and a utility can override both without specificity tricks. Exceptions (one state or variant of a block) are `block--modifier` and `is-state` classes inside the block's own file. Every stylesheet is wrapped by `tools/apply_layers.py`; a new file gets its layer from its folder. Inside layers `!important` reverses (an earlier layer's `!important` wins), which is one more reason not to add any.

The primitives are tokenised and tuned by custom property, not by new classes: `.case-list{--grid-auto-min:var(--size-240)}`. Spec: [components/composition.md](components/composition.md).

## Building a new page

1. Copy `templates/page.astro` to `src/pages/<name>.astro`. Set the title, description and canonical URL in the head slot, and `current` if the page belongs to a nav item. The sitemap is generated from the built pages.
2. The layout supplies the top bar, header, mobile nav and footer; never copy them. End with `<Cta />` unless the page is itself the call to action.
3. Open with `<PageHeader>` (`variant="center"` for a standalone header, `"tall"` when content follows inside it). Set the title size with a heading role and its width with `--measure-title-*`.
4. Compose every section with `<Section>` and the layout primitives (`<Stack>`, `<Cluster>`, `<AutoGrid>`, `<Switcher>`, `.grid` with `--grid-cols-*`), and fill them with components: `<SectionHead>`, `<Card>`, `<Button>`, `<TextLink>`, `<Tag>`, `<Eyebrow>`, `<Icon>`, `<ProjectCard>`, `<QaList>`, `<Prose>`, `<Service>`, `<ContactCard>`, and the class-based components (accordion, field, choice group, text styles) as in their specs.
5. Most pages need no page CSS. Only when the composition needs something the primitives cannot express, copy `templates/PAGE.css` to `css/pages/<name>.css`, import it from the page (`import '../../css/pages/<name>.css';`), run `python3 tools/apply_layers.py`, and lay things out there with tokens. A pattern needed twice becomes a primitive or a component: an Astro component in `src/components/`, its stylesheet in `css/components/` with component tokens, a spec and a Claude design system card.
6. Add the page to `PAGES` in `tools/a11y.py`, `tools/sweep.py`, `tools/perf.py` and `tools/image_plan.py` (and `tools/snap.py` once Usman approves it; `functional.py` and `states.py` if it has behaviour). Heading ids end in `-h`, then run `python3 tools/check.py`. Check 280px, keyboard focus and reduced motion by hand.

## Class names

One convention for every component: `block` (`.project-card`), `block-element` (`.project-card-title`), `block--modifier` (`.button--primary`) and `is-state` for states that scripts or interactions set (`.is-active`, `.is-open`, `.is-visible`, `.is-scrolled`, `.is-invalid`). Page compositions inside `css/pages/` keep short, page-scoped names; when one becomes a component it takes a full name.

## Writing CSS

- Use tokens for every value: component tokens inside components, semantic tokens on pages, primitives only when no role fits. A literal colour, size, space, radius, shadow, duration, easing, line length or grid template in `css/` is a bug, and so is a palette colour (`--color-ink-900`) outside `tokens.css`: use a role (`--color-ornament`). `tools/lint_tokens.py` catches both.
- Pick the highest layer that fits: component token, then semantic, then primitive.
- Keep selectors shallow: one class, or a class plus a child. Avoid IDs for styling (the only ID hooks are for scripts).
- Use `!important` only where listed in `governance/exceptions.md` (reduced motion, section rhythm and eyebrow locks, mobile nav, a card hover). Do not add new ones.
- Scale with `clamp()` tokens; use media queries only to change layout.

## Writing scripts

- Strict TypeScript (`tsconfig.json` extends `astro/tsconfigs/strict`); `npx tsc --noEmit` must pass.
- Shared behaviour goes in `src/scripts/site.ts` as a self-contained block that checks for its markup before running; page behaviour in `src/scripts/pages/<page>.ts`, imported at the end of the page: `<script>import '../scripts/pages/work.ts';</script>`. Astro bundles each into a deferred module.
- Query the DOM with `$`, `$$` and `byId` from `src/scripts/lib/dom.ts`; read motion preferences with `reducedMotion()` and `finePointer()`.
- States are classes (`is-open`, `is-active`, `is-visible`) plus the matching ARIA attribute; never inline styles for state.
- Third-party snippets go in `src/scripts/vendor/` verbatim, typed through `src/env.d.ts`.
- No inline scripts except JSON-LD and the cascade-layer statement in the layout head.

## Quality checks

One command runs everything against the latest approved baseline:

```bash
python3 tools/check.py            # or: python3 tools/check.py approved-3.0.0
```

It includes `consistency.py`, which compares every repeated block with its siblings in the browser (type, padding, corners, gaps, text widths, picture insets, section heads and edges) on every page at five widths; a deliberate difference is listed there with its reason. It also includes `rhythm.py`, which measures every eyebrow on every page in the browser: its size and its gap to the heading, so a page rule cannot override the system unnoticed. It runs, in order: `lint_tokens.py` (system rules), the Astro build, `snap.py` + `diff.py` (5 pages x 5 widths against the baseline), `dom_compare.py` (the DOM the browser builds), `functional.py` (44 behaviour checks), `states.py` (589 hover and focus states) `a11y.py` (axe, WCAG 2.2 AA, plus keyboard focus on every control), `tsc` (strict types), `sweep.py` (no overflow at any width from 280 to 1920px) and `perf.py` (page weight and lab Core Web Vitals within `tools/budget.json`). The same checks run on GitHub on every push (`.github/workflows/design-system.yml`). It passes when the lint and accessibility are clean and behaviour is unchanged; review every screenshot and state difference. When something moved, `python3 tools/layout_diff.py /tmp/basesite . <page> <width>` names the elements that changed size.

`snap.py` captures every animation at its end state and freezes the clock, timers and slideshow, so two runs of the same build match. Requires Python 3 and Playwright with Chromium.

After token edits also run `prune_tokens.py`, `format_tokens.py`, `foundation_docs.py` and `token_reference.py` (see [foundations/tokens.md](foundations/tokens.md)).

## Deploying to Cloudflare

The site is a static Astro build. On Cloudflare Pages (or Workers static assets): build command `npm run build`, output directory `dist`. Flat files (`work.html`) keep the current URLs; add redirects from `/work` to `/work.html` or switch `build.format` to `directory` and update internal links in one place (`src/components/SiteHeader.astro`, `MobileNav.astro`, `SiteFooter.astro`). Re-run `python3 tools/check.py` against the deployed build before switching domains.
