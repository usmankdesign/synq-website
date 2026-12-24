# Changelog

All notable changes to the Synq website and design system. Versions follow `design-system/governance/contributing.md`.

## 1.0.0 · 2026-12-25

Design system extracted from the approved site. No visual change (0 of 25 screenshots differ from the approved baseline; 44 behaviour checks and 574 hover/focus states identical).

- Inline styles moved into `css/` with a tokens → base → layout → motion → components → pages cascade.
- 522 design tokens in three layers (468 primitive, 30 semantic, 24 component); DTCG export in `tokens/tokens.json`.
- Nine shared components: top bar, header, button, eyebrow, text styles, trust strip, project card, CTA, footer.
- 460 dead CSS rules and 139 unused tokens removed; CSS down from 194.7 KB inline to 119.4 KB in cacheable files.
- Shared JS runtime `js/site.js` with per-page modules; no inline scripts.
- Documentation in `design-system/`, contributor rules in `CLAUDE.md`, QA tooling in `tools/`.
