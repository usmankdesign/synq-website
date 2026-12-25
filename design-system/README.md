# Synq Design System

Version 2.0.0 · December 2026 · Source of truth: `css/tokens.css`

The Synq design system is the codified form of the **approved synq.design website**: the version Usman finalised between 17 and 24 December 2026, with the homepage "Design that turns attention into revenue." It was reverse-engineered from that site, not designed in advance, so every token, component and rule here describes something that already exists on a page. The system adapts to the approved design, never the other way round.

> Version 1.0.0 was mistakenly built on the 24 December homepage redesign ("From first pixel to production code."). That version is superseded. 2.0.0 restores the approved site and rebuilds the system on it. The old state is kept in git under the tag `superseded-dec24-homepage` for reference only.

## Principles

1. **The approved site is the spec.** If the documentation and the pages disagree, the pages win and the documentation is fixed.
2. **Standardise, don't redesign.** Small inconsistencies (a near-duplicate font size, a 1px breakpoint gap) may be unified when there is a clear system reason. Layouts, copy, imagery and visual direction never change without Usman's approval.
3. **No raw values in stylesheets.** Every colour, size, space, radius, shadow, duration and easing in `css/` comes from a token. The only literals left are structural (grid `repeat()` counts, `1px` vertical-align nudges, stripe patterns).
4. **Three token layers.** Primitives hold raw values, semantic tokens hold intent, component tokens hold one component's decisions.
5. **Black and white first, yellow as signal.** Black on white with Mist grey panels; Bright Yellow `#FFEB69` and Dark Gold `#3A341C` mark action, focus or emphasis only.
6. **One family, fluid everywhere.** Geist carries all text. Type, spacing and most sizes scale with `clamp()` between 320px and 1440px; the site holds down to 280px.
7. **Sentence case, plain eyebrows.** No all-caps labels. Eyebrows are plain text with a small square marker.
8. **Unique layouts stay unique.** Where a section is intentionally different (the hero image pills, the comparison table, the design-to-code panel), it keeps page-specific styles rather than being forced into a shared pattern.

## Contents

| Area | File |
|---|---|
| Audit of the approved site | [audit.md](audit.md) |
| Token architecture and naming | [foundations/tokens.md](foundations/tokens.md) |
| Colour | [foundations/color.md](foundations/color.md) |
| Typography | [foundations/typography.md](foundations/typography.md) |
| Spacing and sizing | [foundations/spacing.md](foundations/spacing.md) |
| Layout, grid and breakpoints | [foundations/layout-and-breakpoints.md](foundations/layout-and-breakpoints.md) |
| Radius, borders, shadows, z-index | [foundations/surfaces.md](foundations/surfaces.md) |
| Motion | [foundations/motion.md](foundations/motion.md) |
| Components, variants and homepage sections | [components/README.md](components/README.md) |
| Interaction patterns and accessibility | [patterns-and-accessibility.md](patterns-and-accessibility.md) |
| Implementation guide | [implementation.md](implementation.md) |
| Changelog, migration, exceptions, contributing, roadmap | [governance/](governance/) |
| QA report | [qa-report.md](qa-report.md) |
| Machine-readable tokens (W3C DTCG) | [`/tokens/tokens.json`](../tokens/tokens.json) |

## Quick start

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
<!-- css/components/project-card.css on Work and case-study pages -->
<link rel="stylesheet" href="css/pages/PAGE.css">
<!-- css/components/cta.css on Home, Work and case-study pages -->
<link rel="stylesheet" href="css/components/footer.css">
...
<script src="js/site.js"></script>
<script src="js/pages/PAGE.js"></script>
```

Load order matters and mirrors the approved cascade: tokens, base, layout, motion, shared components, page file, then CTA and footer.
