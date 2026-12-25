# Foundations and tokens

All design values live in `css/tokens.css` (the source of truth). `tokens/tokens.json` (W3C DTCG) and the Claude design system's `tokens.json` are generated from it. The full list is in [token-reference.md](token-reference.md).

## Three layers

| Layer | Count | What it holds | Who uses it |
|---|---|---|---|
| 1. Primitive | 345 | Raw scales: colours, the type ramp, the 4px space grid, sizes, radii, shadows, durations | Semantic and component tokens; page CSS only when no role fits |
| 2. Semantic | 129 | Intent: text, link, surface, border and accent colours, 15 typography roles, layout and rhythm, radius roles, elevation, focus, motion, layering | Pages and components |
| 3. Component | 61 | One component's decisions (`--button-height`, `--tag-radius`, `--accordion-bg`...) | Inside that component's stylesheet |

## Colour
Brand: black `#000`, white `#fff`, Mist `#F4F4F4` (`--color-gray-50`), Bright Yellow `#FFEB69` (`--color-yellow-300`), Dark Gold `#3A341C` (`--color-gold-900`), error red `#C4321E`. Transparency comes from alpha primitives named by per-mille opacity (`--color-black-a120` = black at 12%).

| Role | Token |
|---|---|
| Text | `--color-text-primary`, `-secondary` (68%), `-tertiary` (46%), `-disabled` (32%, the grey second line of headlines), `-inverse`, `-inverse-secondary`, `-inverse-tertiary`, `-accent-on-dark`, `-on-accent`, `-accent-strong`, `-danger` |
| Links | `--color-link`, `--color-link-hover` (Dark Gold, same as the black button hover), `--color-link-inverse-hover` (yellow) |
| Surfaces | `--color-bg-page`, `--color-surface-muted` (Mist), `-muted-hover`, `-raised` (white on Mist), `-inverse` (black), `-inverse-raised`, `-overlay` |
| Borders | `--color-border-default`, `-subtle`, `-hover`, `-strong`, `-inverse`, `-inverse-subtle`, `-inverse-default` |
| Accent | `--color-accent`, `--color-accent-strong`, `--color-accent-soft`, `--color-focus-ring` |

Rules: one grey per panel (never Mist on Mist; use raised white); yellow is a signal, never a large fill; error red only on form errors.

## Typography
Geist only, weights 300, 400 and 500.

- **Type ramp** `--font-size-1` (13 to 13.5px) ... `--font-size-35` (46 to 140px), plus `--font-size-body` (17px). Each step is fluid: its minimum on phones, its maximum by 1440px. The ramp came from clustering the 70 sizes the approved site used (within 10% for text, 4.5% for display sizes).
- **Roles** (`--text-<role>-size`, `-line-height`, `-letter-spacing`, `-weight`), with a class `.text-<role>` each:

| Role | Step | Use |
|---|---|---|
| display-xl | 35 | Wordmark-scale line, one per page at most |
| display | 34 | Homepage hero |
| display-sm | 33 | Big statements on dark |
| heading-1 | 29 | Inner page h1 (compact: step 28) |
| heading-2 | 25 | Section headings (`.h2`); a `<span>` sets the grey second line |
| heading-3 | 18 | Sub-sections, statement copy |
| heading-4 | 12 | Card and block titles |
| heading-5 | 9 | Small card titles |
| lead | 7 | Ledes, FAQ questions |
| body-lg | 6 | Long-form reading |
| body | body | Default text, 17px |
| body-sm | 3 | Card descriptions |
| label | 2 | Eyebrows, nav, form labels |
| caption | 2 | Meta lines |
| micro | 1 | Tags, badges |

Line heights: 0.6, 0.92, 0.96, 1, 1.1, 1.2, 1.35, 1.45, 1.55. Tracking: -0.06em to 0 in 0.01em steps.

## Space and size
- **Grid** 4px steps: `--space-0` ... `--space-96` (2px below 16).
- **Fluid pairs** `--space-<phone>-<desktop>`, both ends on the grid: `--space-24-32` is 24px at 390px and 32px at 1440px.
- **Rhythm roles** `--space-section` (56 to 96px), `--space-section-footer`, `--space-grid-column-gap`, `--space-eyebrow-gap` (locked 18px).
- **Sizes** `--size-*`: the same grid to 64px, then 4px steps to 200px and 10px steps above.
- **Layout** `--layout-max-width` 1560px, `--layout-gutter` 20 to 48px, 12-column `.grid`.

## Breakpoints
Nine tiers, `max-width`: **1360, 1200, 1080** (navigation collapses), **1000, 900** (grids stack), **760, 620, 480, 360**. Media queries only change layout; sizes come from fluid tokens. CSS custom properties cannot be used in media queries, so the tiers are a rule: never write another value.

## Shape and depth
- Radius roles: `--radius-surface` (26px cards), `--radius-surface-sm` (18px), `--radius-control` (18px buttons, nav), `--radius-control-sm` (14px), `--radius-chip` (12px), `--radius-badge` (8px), plus `--radius-pill` and `--radius-round`. Nested corners: `--card-radius-inner` (card minus 8px), `--card-radius-inset` (minus 6px).
- Elevation: `--elevation-hairline`, `-raised`, `-overlay`, `-float`; outlined controls use `--ring-control` / `--ring-control-active` (inset rings that never shift layout). The site is flat: shadows only on floating things.
- Focus: `--focus-ring-width` 2px, `--focus-ring-color` black (yellow on black), `--focus-ring-offset` 3px.

## Motion
`--motion-ease` cubic-bezier(.16,1,.3,1) everywhere. `--motion-fast` 200ms, `--motion-base` 300ms (hovers), `--motion-moderate` 400ms, `--motion-slow` 500ms (accordions), `--motion-slower` 800ms (layout changes), `--motion-entrance` 1200ms. Under reduced motion everything sits at its end state.

## Naming
`--{category}-{step or role}[-{variant}]`. In numbers `p` is a decimal point and a leading `n` a minus sign (`--letter-spacing-n0p05` = -0.05em). Component tokens are `--{component}-{property}`.

## Changing tokens
1. Edit `css/tokens.css`. 2. `python3 tools/prune_tokens.py`, `python3 tools/format_tokens.py`, `python3 tools/token_reference.py`. 3. Run the QA suite. 4. Log it in `governance/token-changelog.md`. 5. Re-sync the Claude design system (`tools/ds_artifact/`).
