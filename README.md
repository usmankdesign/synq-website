# synq.design

Website and design system for **Synq**, the design, engineering and growth partner for fast-growing startups. Astro + strict TypeScript, static output, deployed on Cloudflare Pages.

## Quick start

```bash
npm ci                   # Node 22+
npm run dev              # local dev server
npm run build            # production build in dist/ (clean URLs)
npm run build:artifact   # build for the Claude artifact (.html links, relative assets)
npm run check            # every quality gate (needs Python 3 with Playwright and Pillow)
```

## Pages

| URL | Source |
|---|---|
| `/` | `src/pages/index.astro` |
| `/work` | `src/pages/work.astro` |
| `/projects/compound` | `src/pages/projects/compound.astro` |
| `/projects/workwize`, `/projects/ai-penguin` | `src/pages/projects/*.astro` on `src/components/CaseStudy.astro`, content in `src/data/case-studies.json` |
| `/intro` (cal.com booking) | `src/pages/intro.astro` |
| `/contact` (two-step enquiry, posts to `/api/contact`) | `src/pages/contact.astro`, `functions/api/contact.ts` |
| 404 | `src/pages/404.astro` |

A new page starts from [`templates/page.astro`](templates/page.astro); see "Building a new page" in [design-system/implementation.md](design-system/implementation.md).

## Documentation

- [Architecture](docs/architecture.md): stack decision, structure, CSS, responsive, scripts, images, SEO, security, quality gates
- [Deployment](docs/deployment.md): Cloudflare Pages settings, environment variables, domain, rollback
- [Design system](design-system/README.md): tokens, colour scales, type, space, components, governance
- [Content and voice](design-system/content.md)
- Browsable design system with live previews: the Claude design system "Synq"

## Commands

| Command | Does |
|---|---|
| `npm run typecheck` | strict TypeScript check |
| `npm run lint` | design system rules (tokens, colour scales, layers, breakpoints) |
| `npm run a11y` | axe WCAG 2.2 AA and keyboard focus on every page |
| `npm run sweep` | no sideways scroll or overflow at any width from 280 to 1920px |
| `npm run perf` | page weight and lab Core Web Vitals within `tools/budget.json` |
| `npm run images` | re-measure photo widths after a layout change (`src/data/image-plan.json`) |
| `npm run tokens:export` | write `tokens/synq.tokens.json` (W3C Design Tokens format) |
| `npm run check` | all of the above plus visual, DOM, behaviour and state regression against the approved baseline |

## Rules

The approved design (17–24 December 2026, "Design that turns attention into revenue.") is final. Every change goes through the design system: tokens in `css/tokens.css`, components in `src/components/` and `css/components/`, documented in `design-system/`. Details in [CLAUDE.md](CLAUDE.md).
