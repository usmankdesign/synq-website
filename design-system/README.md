# Synq Design System

Version 5.0.0 · December 2026 · Source of truth: `css/tokens.css`

The Synq design system is the codified form of the **approved synq.design website**: the version Usman finalised between 17 and 24 December 2026, with the homepage "Design that turns attention into revenue." Its scales were redesigned in 9.16.0, and since then the pages follow the system, not the other way round.

> **Claude design system:** the same system, browsable with live component previews, guidelines and assets: https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm (generated from this repository by `tools/ds_artifact/`).

> Version 1.0.0 was mistakenly built on the 24 December homepage redesign ("From first pixel to production code."). That version is superseded. 2.0.0 restores the approved site and rebuilds the system on it. The old state is kept in git under the tag `superseded-dec24-homepage` for reference only.

## Principles

1. **The system is the spec.** Scales and rhythm are designed first and every page follows them; a page that disagrees is a bug, and the checks measure the rendered page, not only the tokens.
2. **Standardise, don't redesign.** Small inconsistencies (a near-duplicate font size, a 1px breakpoint gap) may be unified when there is a clear system reason. Layouts, copy, imagery and visual direction never change without Usman's approval.
3. **No raw values in stylesheets.** Every colour, size, space, radius, shadow, duration, easing, line length and grid template in `css/` comes from a token, and pages use colour roles, never the palette. `tools/lint_tokens.py` enforces it. The only literals left are icon rotation angles.
4. **Three token layers.** Primitives hold raw values, semantic tokens hold intent, component tokens hold one component's decisions.
5. **Black and white first, orange as signal.** Black on white with Mist grey panels; Signal Orange `#F55C35` and Dark Ember `#4A1B0E` mark action, focus or emphasis only.
6. **One family, fluid everywhere.** Messina Sans carries all text. Type, spacing and most sizes scale with `clamp()` between 320px and 1440px; the site holds down to 280px.
7. **Sentence case, plain eyebrows.** No all-caps labels. Eyebrows are plain text with a small square marker.
8. **Components are code.** Shared pieces are Astro components (`src/components/`) styled by their stylesheet in `css/components/`; a page composes them and never copies their markup.
9. **Accessible by default.** WCAG 2.2 AA, checked on every push.
10. **Unique layouts stay unique.** Where a section is intentionally different (the hero image pills, the comparison table, the design-to-code panel), it keeps page-specific styles rather than being forced into a shared pattern.

## Contents

| Area | File |
|---|---|
| Audit of the approved site | [audit.md](audit.md) |
| Foundations overview: layers, naming, workflow | [foundations/tokens.md](foundations/tokens.md) |
| Colour | [foundations/color.md](foundations/color.md) |
| Typography | [foundations/typography.md](foundations/typography.md) |
| Spacing and sizing | [foundations/spacing-and-sizing.md](foundations/spacing-and-sizing.md) |
| Layout: containers, grid, sections | [foundations/layout.md](foundations/layout.md) |
| Responsive: breakpoints and fluid scaling | [foundations/responsive.md](foundations/responsive.md) |
| Shape, borders and elevation | [foundations/shape-and-elevation.md](foundations/shape-and-elevation.md) |
| Motion | [foundations/motion.md](foundations/motion.md) |
| Pictures: frame, language, color, checklist | [foundations/pictures.md](foundations/pictures.md) |
| Every token, generated | [foundations/token-reference.md](foundations/token-reference.md) |
| Components: specs, variants, usage (24) | [components/README.md](components/README.md) |
| Interaction patterns and accessibility | [patterns-and-accessibility.md](patterns-and-accessibility.md) |
| Implementation guide | [implementation.md](implementation.md) |
| Changelog, migration, exceptions, contributing, roadmap | [governance/](governance/) |
| QA report | [qa-report.md](qa-report.md) |
| Machine-readable tokens (W3C DTCG) | [`/tokens/tokens.json`](../tokens/tokens.json) |

## Quick start

Start a new page from `templates/page.astro` (copy it to `src/pages/<name>.astro`) and `templates/PAGE.css`. The layout `src/layouts/Page.astro` writes the head, the stylesheets in their fixed cascade order, the top bar, header, mobile nav, footer and scripts:

```astro
---
import Page from '../layouts/Page.astro';
import PageHeader from '../components/PageHeader.astro';
import SectionHead from '../components/SectionHead.astro';
import Card from '../components/Card.astro';
import Button from '../components/Button.astro';
import Cta from '../components/Cta.astro';
---
<Page css="pages/services" current="services" pageHeader>
  <Fragment slot="head"><title>Services | Synq</title>...</Fragment>
  <PageHeader variant="center" labelledby="pg-h">...</PageHeader>
  <section class="pg" aria-labelledby="s1"><div class="container">
    <SectionHead id="s1" eyebrow="What we do" title="Services." titleGrey="One senior team." />
    <Card>...<Button href="intro.html" variant="primary" dot>Book a call</Button></Card>
  </div></section>
  <Cta />
</Page>
```

Then `npm run build` and `python3 tools/check.py`. Full steps: [implementation.md](implementation.md).
