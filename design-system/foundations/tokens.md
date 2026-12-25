# Foundations and tokens

All design values live in `css/tokens.css`, the single source of truth. `tokens/tokens.json` (W3C DTCG format) and the Claude design system's tokens are generated from it. Every value in every stylesheet is a token; `tools/lint_tokens.py` fails the build otherwise.

## Foundation docs

| Foundation | Doc | Covers |
|---|---|---|
| Colour | [color.md](color.md) | Brand palette, transparency scale, text, link, surface, border, ornament and accent roles, contrast rules |
| Typography | [typography.md](typography.md) | Geist, weights, 15 text styles, the fluid type ramp, line heights, tracking, text measures |
| Spacing and sizing | [spacing-and-sizing.md](spacing-and-sizing.md) | 4px grid, fluid pairs, rhythm roles, sizes, offsets |
| Layout | [layout.md](layout.md) | Page container, containers, 12-column grid templates, section anatomy, layering, intentional compositions |
| Responsive | [responsive.md](responsive.md) | Nine breakpoint tiers and what changes at each, fluid tokens, testing widths |
| Shape and elevation | [shape-and-elevation.md](shape-and-elevation.md) | Radius roles, borders, rings, elevation, focus, effects (masks, scrims, blur), opacity |
| Motion | [motion.md](motion.md) | Durations, easing, distances, reveal and stagger patterns, reduced motion |
| Every token | [token-reference.md](token-reference.md) | Generated list of all tokens with values |

The foundation docs and the token reference are generated (`tools/foundation_docs.py`, `tools/token_reference.py`), so their values are always the shipped values.

## Three layers

| Layer | What it holds | Who uses it |
|---|---|---|
| 1. Primitive | Raw scales: palette and transparency steps, the type ramp, the 4px space grid, sizes, radii, shadows, durations | Semantic and component tokens. Pages use spacing, size and radius scales directly; never palette colours |
| 2. Semantic | Intent: colour roles, typography roles, measures, containers, grid templates, rhythm, radius roles, elevation, focus, effects, motion, layering | Pages and components |
| 3. Component | One component's decisions (`--button-height`, `--page-header-lede-gap`, `--cta-scrim`) | That component's stylesheet, and pages that set a component variant |

References only point down a layer (component → semantic → primitive), and a component never reads another component's tokens. The lint checks both.

## Naming

`--{category}-{role or step}[-{variant}]`.
- Scales use the value: `--space-24`, `--size-120`, `--radius-18`, `--duration-300`. Fluid pairs give both ends: `--space-24-32` is 24px at 390px and 32px from 1440px.
- Neutrals are named by the tone they render, CIE L* x10 on a grid of 5 (2.5 near black and white): `--color-ink-900` is black alpha that renders tone 90 on white, `--color-chalk-550` white alpha that renders tone 55 on black, `--color-gray-925` an opaque grey at tone 92.5. Glass and yellow tints use opacity in tens: `--color-glass-80`, `--color-yellow-a60`.
- In numbers `p` is a decimal point and a leading `n` a minus sign: `--letter-spacing-n0p05` is -0.05em.
- Roles say what, not how: `--color-text-secondary`, `--color-surface-placeholder`, `--measure-sm`, `--grid-split-7-4`.
- Component tokens are `--{component}-{part}-{property}`: `--page-header-title-weight`.

## Changing or adding tokens

1. Edit `css/tokens.css`, in the right layer. Prefer an existing token; add a new one only when no role fits, on the existing scale.
2. Run `python3 tools/prune_tokens.py`, `python3 tools/format_tokens.py`, `python3 tools/foundation_docs.py`, `python3 tools/token_reference.py`.
3. Run `python3 tools/check.py` and review any screenshot difference.
4. Log it in [../governance/token-changelog.md](../governance/token-changelog.md).
5. Regenerate and update the Claude design system (`tools/ds_artifact/gen_tokens.py`, `gen_components.py`).
