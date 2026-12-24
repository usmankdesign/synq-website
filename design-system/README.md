# Synq Design System

Version 1.0.0 · December 2026 · Source of truth: `css/tokens.css`

The Synq design system is the codified form of the approved synq.design website. It was reverse-engineered from the finished site, not designed in advance, so every token, component and rule here describes something that already exists on a page. The approved visual design is the reference; the system adapts to it, never the other way round.

## Principles

1. **The approved site is the spec.** If the documentation and the live pages disagree, the pages win and the documentation is fixed.
2. **No raw values in stylesheets.** Every colour, size, space, radius, shadow, duration and easing in `css/` comes from a token. The only literal numbers left are structural (grid `repeat()` counts, `calc()` offsets inside token definitions, `1px` vertical-align nudges).
3. **Three token layers.** Primitives hold raw values, semantic tokens hold intent, component tokens hold one component's decisions. Pages use the highest layer that fits.
4. **Black and white first, yellow as signal.** The UI is black on white with Mist grey panels. Bright Yellow `#FFEB69` and Dark Gold `#3A341C` are the only accents, and they mark action, focus or emphasis, never decoration.
5. **One family, fluid everywhere.** Geist carries all text. Type, spacing and most sizes scale fluidly with `clamp()` between 280px and 1440px viewports.
6. **Sentence case, plain eyebrows.** No all-caps labels. Eyebrows are plain text with a small square marker.
7. **Change is reviewed.** Visual changes need Usman's approval and a pixel-diff report (see `governance/`).

## What is in here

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
| Components and variants | [components/README.md](components/README.md) |
| Interaction patterns and accessibility | [patterns-and-accessibility.md](patterns-and-accessibility.md) |
| Implementation guide | [implementation.md](implementation.md) |
| Changelog, migration, exceptions, roadmap | [governance/](governance/) |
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
<!-- optional components the page uses: trust, project-card, cta -->
<link rel="stylesheet" href="css/components/footer.css">
<link rel="stylesheet" href="css/pages/PAGE.css">
...
<script src="js/site.js"></script>
<script src="js/pages/PAGE.js"></script>
```

Load order matters: tokens, base, layout, motion, components, then the page file. Page files may refine a component for that page; they never redefine a component globally.
