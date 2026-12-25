# synq.design

Website and design system for **Synq**, the design and engineering partner for fast-growing startups.

## Pages

| Page | Source | Built file |
|---|---|---|
| Home | `src/pages/index.astro` | `index.html` |
| Intro call (cal.com booking) | `src/pages/intro.astro` | `intro.html` |
| Contact (two-step enquiry) | `src/pages/contact.astro` | `contact.html` |
| Work | `src/pages/work.astro` | `work.html` |
| Case study: Compound | `src/pages/case-compound.astro` | `case-compound.html` |

## Build

```bash
npm ci
npm run build      # static site in dist/
npm run preview    # serve dist/
```

Astro, plain CSS and vanilla JS. Deploys to Cloudflare as static files (build command `npm run build`, output `dist`).

## Design system

The approved site is the 17–24 December 2026 version (homepage "Design that turns attention into revenue."). Everything visual is driven by tokens in [`css/tokens.css`](css/tokens.css) and documented in [`design-system/`](design-system/README.md).

- Black and white UI, Mist `#F4F4F4` panels, accents Bright Yellow `#FFEB69` and Dark Gold `#3A341C`
- Geist, sentence case, fluid from 1440px to 280px
- Three token layers: primitive → semantic → component
- 19 components, written once in `css/components/` and, for the shared ones, as Astro components in `src/components/`
- WCAG 2.2 AA, checked by `tools/a11y.py`
- Browsable with live previews in the Claude design system: https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm
- New pages start from `templates/page.astro`

## Checks

Python 3 + Playwright (Chromium):

```bash
python3 tools/check.py     # lint, build, screenshots, DOM, behaviour, states, accessibility vs the approved baseline
```

The same checks run on GitHub on every push. See [`design-system/governance/contributing.md`](design-system/governance/contributing.md) for branches, versioning and the change process.

Design system version: see [`VERSION`](VERSION) and [`CHANGELOG.md`](CHANGELOG.md).
