# Synq Design System

Version 4.0.0 · December 2026 · Source of truth: `css/tokens.css`

The Synq design system is the codified form of the **approved synq.design website**: the version Usman finalised between 17 and 24 December 2026, with the homepage "Design that turns attention into revenue." It was reverse-engineered from that site, not designed in advance, so every token, component and rule here describes something that already exists on a page. The system adapts to the approved design, never the other way round.

> **Claude design system:** the same system, browsable with live component previews, guidelines and assets: https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm (generated from this repository by `tools/ds_artifact/`).

> Version 1.0.0 was mistakenly built on the 24 December homepage redesign ("From first pixel to production code."). That version is superseded. 2.0.0 restores the approved site and rebuilds the system on it. The old state is kept in git under the tag `superseded-dec24-homepage` for reference only.

## Principles

1. **The approved site is the spec.** If the documentation and the pages disagree, the pages win and the documentation is fixed.
2. **Standardise, don't redesign.** Small inconsistencies (a near-duplicate font size, a 1px breakpoint gap) may be unified when there is a clear system reason. Layouts, copy, imagery and visual direction never change without Usman's approval.
3. **No raw values in stylesheets.** Every colour, size, space, radius, shadow, duration, easing, line length and grid template in `css/` comes from a token, and pages use colour roles, never the palette. `tools/lint_tokens.py` enforces it. The only literals left are icon rotation angles.
4. **Three token layers.** Primitives hold raw values, semantic tokens hold intent, component tokens hold one component's decisions.
5. **Black and white first, yellow as signal.** Black on white with Mist grey panels; Bright Yellow `#FFEB69` and Dark Gold `#3A341C` mark action, focus or emphasis only.
6. **One family, fluid everywhere.** Geist carries all text. Type, spacing and most sizes scale with `clamp()` between 320px and 1440px; the site holds down to 280px.
7. **Sentence case, plain eyebrows.** No all-caps labels. Eyebrows are plain text with a small square marker.
8. **Unique layouts stay unique.** Where a section is intentionally different (the hero image pills, the comparison table, the design-to-code panel), it keeps page-specific styles rather than being forced into a shared pattern.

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
| Every token, generated | [foundations/token-reference.md](foundations/token-reference.md) |
| Components: specs, variants, usage (19) | [components/README.md](components/README.md) |
| Interaction patterns and accessibility | [patterns-and-accessibility.md](patterns-and-accessibility.md) |
| Implementation guide | [implementation.md](implementation.md) |
| Changelog, migration, exceptions, contributing, roadmap | [governance/](governance/) |
| QA report | [qa-report.md](qa-report.md) |
| Machine-readable tokens (W3C DTCG) | [`/tokens/tokens.json`](../tokens/tokens.json) |

## Quick start

Start a new page from `templates/page.html` and `templates/PAGE.css`. The stylesheet order is fixed:

```html
<link rel="stylesheet" href="css/tokens.css">
<link rel="stylesheet" href="css/base.css">
<link rel="stylesheet" href="css/layout.css">
<link rel="stylesheet" href="css/motion.css">
<link rel="stylesheet" href="css/components/topbar.css">
<link rel="stylesheet" href="css/components/header.css">
<link rel="stylesheet" href="css/components/button.css">
<link rel="stylesheet" href="css/components/eyebrow.css">
<link rel="stylesheet" href="css/components/typography.css">
<link rel="stylesheet" href="css/components/trust.css">
<link rel="stylesheet" href="css/components/project-card.css"><!-- when the page lists projects -->
<link rel="stylesheet" href="css/components/badge.css">
<link rel="stylesheet" href="css/components/tag.css">
<link rel="stylesheet" href="css/components/toggle.css">
<link rel="stylesheet" href="css/components/accordion.css">
<link rel="stylesheet" href="css/components/link.css">
<link rel="stylesheet" href="css/components/section-head.css">
<link rel="stylesheet" href="css/components/card.css">
<link rel="stylesheet" href="css/components/field.css">
<link rel="stylesheet" href="css/components/choice.css">
<link rel="stylesheet" href="css/components/page-header.css"><!-- inner pages -->
<link rel="stylesheet" href="css/pages/PAGE.css">
<link rel="stylesheet" href="css/components/cta.css">
<link rel="stylesheet" href="css/components/footer.css">
...
<script src="js/site.js"></script>
<script src="js/pages/PAGE.js"></script><!-- only if the page has its own behaviour -->
```
