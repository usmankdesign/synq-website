# Migration record

How the approved website became a token-based system. Each step is one commit on `main`, checked against screenshots of the approved baseline.

## 3.0.0 (current): the site rebuilt on the unified system

| Step | Commit (short) | What changed |
|---|---|---|
| 1 | Curated scales | 380 raw primitives mapped onto a 35-step fluid type ramp, a 4px space grid with fluid pairs, size, radius, line-height, tracking and duration scales |
| 2 | Breakpoints | 22 media-query values folded onto 9 tiers |
| 3 | Semantic layer | 91 roles (text, links, surfaces, borders, accent, radius, elevation, focus, motion, 15 typography roles); page CSS routed through them |
| 4 | Tag and badge | Every label on every page moved onto `.tag` / `.badge` |
| 5 | Toggle | Service rows and FAQ share one plus-to-close toggle |
| 6 | Accordion | FAQ on `.accordion`, behaviour in `js/site.js` |
| 7 | Link | Every text call to action on `.link` / `.link-inline` |
| 8 | Section head and text styles | Section openings on `.section-head`; `.text-<role>` classes |
| 9 | Card | Every surface panel on `.card` |
| 10 | Field and choice | The contact form on `.field` / `.choice-group` |
| 11 | Page template | `templates/page.html` and `templates/PAGE.css` |
| 12 | Claude design system | Tokens, 18 components with live previews, assets, brand book |

Each step was checked with full-page screenshots against the approved site (largest page-height change 1.9%), the 44 behaviour checks (0 mismatches) and a visual review.

## 2.0.0

| Step | Commit (short) | What changed | Check |
|---|---|---|---|
| 0 | Restore approved website | Homepage restored from the pre-24-December snapshot; nav order on Intro, Contact, Work and case study put back to Work, Services, Testimonials, Why Synq, Process, FAQ, Contact | Baseline screenshots; two runs identical (0/25) |
| 1 | QA capture fixes | `snap.py` captures end states of entrance animations and freezes timers and the slideshow | Determinism 0/25 differing |
| 2 | Move inline styles | Inline `<style>` blocks split into shared, component and page files | 0/25 differing |
| 3 | Design tokens | Every CSS value routed through primitive tokens | 0/25 differing |
| 4 | Remove dead CSS | 186 unused rules removed | 0/25, 589 hover/focus states, 44 behaviour checks identical |
| 5 | Component architecture | Top bar, header, button, eyebrow, typography, trust, project card, CTA, footer; layout and motion layers | 0/25, all checks identical |
| 6 | Shared JS | `js/site.js` plus per-page modules; inline scripts removed; reveal timing unified | 0/25, all checks identical, homepage interactions identical |
| 7 | Token curation | Semantic type and rhythm roles, component tokens, DTCG export, unused tokens removed | 0/25, all checks identical |
| 8 | Standardisation | 7 near-duplicate type tokens and the 99px pill merged, 359px breakpoint aligned to 360px, reduced-motion hero headline fixed | 9 captures changed by small amounts, listed in the QA report |
| 9 | Documentation | This folder, README, CLAUDE.md, changelog | n/a |

Baseline tag for future work: `approved-2.0.0`.

## Page status

| Page | Page CSS | Page JS | Status |
|---|---|---|---|
| Home (`index.html`) | `pages/home.css` | `pages/home.js` | Migrated |
| Intro (`intro.html`) | `pages/intro.css` | `pages/intro.js` | Migrated |
| Contact (`contact.html`) | `pages/contact.css` | `pages/contact.js` | Migrated |
| Work (`projects.html`) | `pages/work.css` | `pages/work.js` | Migrated |
| Case study (`case-compound.html`) | `pages/case-study.css` | `pages/case-study.js` | Migrated |

## 1.0.0 (superseded)

1.0.0 applied the same steps to the 24 December homepage redesign by mistake. It is kept under the tag `superseded-dec24-homepage` and must not be used as a baseline.

## New pages
A new case study is an entry in `src/data/case-studies.json` plus a page that passes it to `<CaseStudy>` (copy `src/pages/projects/workwize.astro`; the file name is the company name, so the address is `/projects/<company>`), with photos in `img/` (no subfolders: the build resizes flat names only). Add the page to `PAGES` in `tools/a11y.py`, `image_plan.py`, `perf.py` and `sweep.py`, then rerun `image_plan.py`. Client quotes are verbatim excerpts. A new page type gets its own `pages/{name}.css` and reuses components; it must not copy component CSS.
