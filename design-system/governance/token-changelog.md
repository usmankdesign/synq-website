# Token changelog

Every change to `css/tokens.css` is logged here, newest first. Format: version, date, added / changed / removed, visual impact.

## 1.0.0 · 2026-12-25

**Added**
- Primitive layer: colours (neutrals, alpha scales, yellow, gold, red), font sizes, weights, line heights, letter spacing, spacing, sizing, offsets, radius, border widths, focus and underline offsets, shadows, z-index, opacity, duration, easing, font family, layout.
- Semantic layer: 16 colour roles, 10 typography roles, 4 rhythm roles.
- Component layer: button (7), card (4), top bar (2), header and nav (8), footer (2), home hero (1).
- `tokens/tokens.json` in DTCG format.

**Removed**
- 139 primitives that no rule referenced after dead CSS removal.
- Legacy aliases `--ink`, `--ink-2`, `--ink-3`, `--rule`, `--paper`, `--mist`, `--yellow`, `--gold`, `--font`, `--gut`, `--max`, `--r`, `--ease`, `--ov` (no remaining references).

**Visual impact:** none (0 of 25 screenshots differ from the approved baseline).
