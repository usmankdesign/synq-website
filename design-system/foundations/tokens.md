# Token architecture

All tokens are CSS custom properties on `:root` in `css/tokens.css`. `tokens/tokens.json` is generated from that file in W3C Design Tokens (DTCG) format by `tools/format_tokens.py`.

## Layers

| Layer | Count | Holds | Example | Use it for |
|---|---|---|---|---|
| 1. Primitive | 502 | Raw values on a scale | `--color-gray-50: #F4F4F4` | One-off tints and values no role covers yet |
| 2. Semantic | 31 | Intent | `--color-surface-muted: var(--color-gray-50)` | Text, surfaces, borders, accents, type roles, section rhythm |
| 3. Component | 24 | One component's decisions | `--button-height: var(--size-50)` | Inside that component's stylesheet |

Rule of thumb: reach for a component token inside a component, a semantic token everywhere else, and a primitive only when nothing above it describes the intent. If you use the same primitive for the same reason three times, promote it to a semantic token.

## Naming

```
--{category}-{scale step or role}[-{variant}]
```

| Category | Pattern | Examples |
|---|---|---|
| Colour primitive | `--color-{hue}-{step}` | `--color-black`, `--color-gray-50`, `--color-yellow-300`, `--color-gold-900` |
| Colour alpha | `--color-{hue}-a{per-mille}` | `--color-black-a120` = black at 12% |
| Font size | `--font-size-{px}` static, `--font-size-{min}-{max}` fluid | `--font-size-17`, `--font-size-44-120` |
| Space | `--space-{px}` or `--space-{min}-{max}` | `--space-16`, `--space-56-96` |
| Size | `--size-{px}` or `--size-{min}-{max}` | `--size-50` |
| Offset | `--offset-{px}` | positional `top/left/right/bottom` values |
| Radius | `--radius-{px}`, `-card`, `-pill`, `-round` | `--radius-18`, `--radius-card` |
| Line height / tracking | `--line-height-{value}`, `--letter-spacing-{value}` | `--letter-spacing-n0p012` |
| Shadow | `--shadow-elevation-N`, `--shadow-ring-N`, `--shadow-N` | |
| Motion | `--duration-{ms}`, `--ease-{name}` | `--duration-300`, `--ease-standard` |
| Layering | `--z-{role}` | `--z-header`, `--z-skip-link` |
| Semantic colour | `--color-{text|bg|surface|border|accent|focus}-{role}` | `--color-text-secondary` |
| Semantic type | `--text-{role}-{property}` | `--text-display-size`, `--text-body-line-height` |
| Rhythm | `--space-{role}` | `--space-section` |
| Component | `--{component}-{property}[-{state}]` | `--header-height-scrolled` |

Number encoding inside names: `p` is a decimal point and a leading `n` is a minus sign, so `--letter-spacing-n0p012` is `-0.012em` and `--font-size-14p5` is `14.5px`. When two fluid values share the same min and max but scale differently, the later one carries `-v2` or `-v3`.

## Semantic tokens

| Token | Resolves to | Role |
|---|---|---|
| `--color-text-primary` | black | Body and headings |
| `--color-text-secondary` | black 68% | Supporting copy |
| `--color-text-tertiary` | black 46% | Meta, captions |
| `--color-text-inverse` | white | Text on black |
| `--color-text-accent-on-dark` | yellow | Highlights on black |
| `--color-text-danger` | red 600 | Form errors |
| `--color-bg-page` | white | Page background |
| `--color-surface-muted` | Mist `#F4F4F4` | Grey panels and cards |
| `--color-surface-inverse` | black | Footer, top bar, dark sections |
| `--color-surface-raised` | white | Cards on Mist, white buttons |
| `--color-border-default` | black 12% | Hairlines, outlined controls |
| `--color-border-strong` | black | Hover and selected borders |
| `--color-border-inverse` | white | Borders on dark |
| `--color-accent` | Bright Yellow | Action, focus marker, emphasis |
| `--color-accent-strong` | Dark Gold | Hover of black buttons, gold text on yellow |
| `--color-focus-ring` | black | Keyboard focus outline |
| `--text-display-size` | `--font-size-40-116` | Homepage hero headline |
| `--text-heading-1-size` | `--font-size-42-76` | Intro h1 |
| `--text-heading-1-wide-size` | `--font-size-42-80` | Contact h1 |
| `--text-heading-1-compact-size` | `--font-size-34-76` | Work h1; Intro and Contact h1 below 900px |
| `--text-heading-2-size` | `--font-size-36-76` | Section heading `.h2` |
| `--text-body-size` / `-line-height` / `-letter-spacing` | 17px / 1.55 / -0.012em | Body copy |
| `--text-label-size` | `--font-size-13-14p5` | Eyebrows |
| `--text-caption-size` | `--font-size-13-14` | `.k` captions |
| `--text-button-size` | 15.5px | Buttons |
| `--space-section` | 56→96px | Section top and bottom padding |
| `--space-section-footer` | 56→88px | Footer padding |
| `--space-grid-column-gap` | 14→24px | 12-column grid gap |
| `--space-eyebrow-gap` | 13→18px | Eyebrow to heading |

## Updating tokens

1. Edit `css/tokens.css` (never `tokens.json` by hand).
2. Run `python3 tools/format_tokens.py` to re-sort the file and regenerate `tokens/tokens.json`.
3. Run the QA suite (see [../implementation.md](../implementation.md)).
4. Log the change in [../governance/token-changelog.md](../governance/token-changelog.md).

Unused primitives are removed, not kept "just in case" (`python3 tools/prune_tokens.py`).
