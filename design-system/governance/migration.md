# Migration record

How the approved website became a token-based system. Each step is one commit on `main`, checked against screenshots of the approved baseline.

## 2.0.0 (current)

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
| Work (`work.html`) | `pages/work.css` | `pages/work.js` | Migrated |
| Case study (`case-compound.html`) | `pages/case-study.css` | `pages/case-study.js` | Migrated |

## 1.0.0 (superseded)

1.0.0 applied the same steps to the 24 December homepage redesign by mistake. It is kept under the tag `superseded-dec24-homepage` and must not be used as a baseline.

## New pages
A new case study starts from `case-compound.html` and `pages/case-study.css`: replace content only. A new page type gets its own `pages/{name}.css` and reuses components; it must not copy component CSS.
