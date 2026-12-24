# Migration record

How the approved prototype became a token-based system without changing a pixel. Each step is one commit on `main`.

| Step | Commit message (short) | What changed | Check |
|---|---|---|---|
| 0 | Baseline | Approved prototype committed as-is | Baseline screenshots, determinism 0/25 differing |
| 1 | Move inline styles into shared and page stylesheets | Inline `<style>` blocks split into shared, component and page files | 0/25 differing |
| 2 | Design tokens | 603 primitive and semantic tokens extracted; every CSS value routed through them | 0/25 differing |
| 3 | Remove dead CSS | 460 unused rules removed, mostly from the pre-redesign homepage | 0/25 differing |
| 4 | Component architecture | Topbar, header, button, eyebrow, typography, trust, project card, CTA, footer; layout and motion layers; duplicate copies removed | 0/25 differing, 574 hover/focus states identical |
| 5 | Shared JS runtime | `js/site.js` plus per-page modules; inline scripts removed | 44 behaviour checks identical |
| 6 | Token curation | Semantic type and rhythm roles, component tokens, canonical order, DTCG JSON, 139 unused primitives removed | 0/25 differing, all checks identical |
| 7 | Documentation | This folder, README, CLAUDE.md | n/a |

## Page status

| Page | Shared CSS | Page CSS | Page JS | Status |
|---|---|---|---|---|
| Home (`index.html`) | tokens, base, layout, motion, topbar, header, button, eyebrow, typography, trust, cta, footer | `pages/home.css` | `pages/home.js` | Migrated |
| Intro (`intro.html`) | core + trust, footer | `pages/intro.css` | `pages/intro.js` | Migrated |
| Contact (`contact.html`) | core + trust, footer | `pages/contact.css` | `pages/contact.js` | Migrated |
| Work (`work.html`) | core + trust, project-card, cta, footer | `pages/work.css` | `pages/work.js` | Migrated |
| Case study (`case-compound.html`) | core + project-card, cta, footer | `pages/case-study.css` | `pages/case-study.js` | Migrated |

## New pages
A new case study starts from `case-compound.html` and `pages/case-study.css`: replace content only. A new page type gets its own `pages/{name}.css` and reuses components; it must not copy component CSS.
