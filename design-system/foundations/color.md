# Colour
Synq is black and white. Mist panels carry content, Bright Yellow marks the one thing that matters in a view, and Dark Gold is the hover of every black control. Pages and components use **roles** (`--color-text-secondary`), never the palette (`--color-ink-350`); `tools/lint_tokens.py` enforces it.
## Brand palette
| Name | Token | Value |
|---|---|---|
| Black | `--color-black` | `#000` |
| White | `--color-white` | `#fff` |
| Mist | `--color-mist` | `#F4F4F4` |
| Bright Yellow | `--color-yellow-300` | `#FFEB69` |
| Dark Gold | `--color-gold-900` | `#3A341C` |
| Error red | `--color-red-600` | `#c4321e` |

Supporting neutrals: `--color-gray-050` #111111, `--color-gray-925` #e9e9e9. Use them only through roles.

## The tone grid
Colour has a grid, the way spacing has 4px. Every neutral sits on a **tone**: CIE L*, the lightness from 0 (black) to 100 (white) that Material uses in its HCT colour space, chosen because contrast follows it. Tones are multiples of 5, with half steps (2.5) above 90 and below 10, like the 2px steps below 16px in spacing. A token is named by the tone it renders: `ink-450` is transparent black that renders tone 45 on white; `chalk-550` is transparent white that renders tone 55 on black; `gray-925` is an opaque grey at tone 92.5. Ink and chalk are transparent, so one token renders right on white, on Mist and over photos.

**Tone distance predicts contrast.** 55 or more between text and its background passes WCAG AA for body text (4.5:1); 40 or more passes for large text and UI parts (3:1). So a designer can tell from the names alone: `ink-450` (tone 45) on white (100) is 55 apart, and passes. `tools/lint_tokens.py` checks that every neutral renders exactly the tone its name says and sits on the grid.

| Text role | Token | Tone | On white | On Mist | On black |
|---|---|---|---|---|---|
| `--color-text-primary` | `--color-black` | 0 | 21.0:1 | 19.1:1 |  |
| `--color-text-secondary` | `--color-ink-350` | 35 | 7.8:1 | 7.5:1 |  |
| `--color-text-tertiary` | `--color-ink-450` | 45 | 5.4:1 | 5.2:1 |  |
| `--color-text-disabled` | `--color-ink-750` | 75 | 2.0:1 | 2.0:1 |  |
| `--color-text-inverse` | `--color-white` | 100 |  |  | 21.0:1 |
| `--color-text-inverse-secondary` | `--color-chalk-750` | 75 |  |  | 10.7:1 |
| `--color-text-inverse-tertiary` | `--color-chalk-550` | 55 |  |  | 5.6:1 |

Mist (`#F4F4F4`, tone 96.2) is a brand colour and stays exact. Glass (the translucent header) and yellow tints are translucency, not tone: they sit on a 10% opacity grid.

## Every step has a job
Steps are only added for a job no step does, and neighbouring steps stay clearly apart: this follows how mature systems build colour (Radix designs each step for a use; Primer keeps base colours out of product code).

| Token | Value | Tone | Job |
|---|---|---|---|
| `--color-ink-975` | `rgba(0,0,0,.028)` | 97.5 | Hover tint on white (table rows) |
| `--color-ink-950` | `rgba(0,0,0,.057)` | 95 | Faint fills and hairlines: disabled fields, the nav pill, soft shadows |
| `--color-ink-900` | `rgba(0,0,0,.112)` | 90 | Borders, dividers, inactive dots, rules, hatching |
| `--color-ink-800` | `rgba(0,0,0,.222)` | 80 | Strong ornaments (carousel and chip dots), shadows |
| `--color-ink-750` | `rgba(0,0,0,.276)` | 75 | Separators, disabled text, the grey headline line, hover borders |
| `--color-ink-450` | `rgba(0,0,0,.583)` | 45 | Tertiary text (5.4:1), photo scrims, rings |
| `--color-ink-350` | `rgba(0,0,0,.677)` | 35 | Secondary text (7.8:1), strong scrims |
| `--color-ink-100` | `rgba(0,0,0,.892)` | 10 | The deepest scrim (bottom of the CTA photo) |
| `--color-chalk-750` | `rgba(255,255,255,.724)` | 75 | Secondary text on black |
| `--color-chalk-550` | `rgba(255,255,255,.516)` | 55 | Tertiary text on black (5.6:1) |
| `--color-chalk-400` | `rgba(255,255,255,.370)` | 40 | Progress bars and dots on black, outlines on photos |
| `--color-chalk-150` | `rgba(255,255,255,.148)` | 15 | Borders on black, frosted controls on media |
| `--color-chalk-075` | `rgba(255,255,255,.088)` | 7.5 | Raised tiles on black |
| `--color-gray-925` | `#e9e9e9` | 92.5 | One step darker than Mist: Mist hover, image placeholders |
| `--color-gray-050` | `#111111` | 5 | Behind video, dark media and the code sample |
| `--color-glass-90` | `rgba(255,255,255,.9)` |  | The header glass once scrolled |
| `--color-glass-80` | `rgba(255,255,255,.8)` |  | The header glass, chip hover on Mist |
| `--color-yellow-a70` | `rgba(255,235,105,.7)` |  | Strings in the code sample |
| `--color-yellow-a60` | `rgba(255,235,105,.6)` |  | Soft yellow tag fill, pulse rings |
| `--color-yellow-a20` | `rgba(255,235,105,.2)` |  | Soft glow around yellow dots |

Adding a tint needs a job no step does. Check the table first; most needs are a role on an existing step.

## Text
| Token | Value | Use |
|---|---|---|
| `--color-text-accent-on-dark` | `#FFEB69` | Yellow highlights on black |
| `--color-text-accent-strong` | `#3A341C` | Dark Gold text on soft yellow |
| `--color-text-code-string` | `rgba(255,235,105,.7)` | Strings in the code sample |
| `--color-text-danger` | `#c4321e` | Form errors only |
| `--color-text-disabled` | `rgba(0,0,0,.276)` | The grey second line of a headline; disabled text |
| `--color-text-inverse` | `#fff` | Text on black |
| `--color-text-inverse-secondary` | `rgba(255,255,255,.724)` | Secondary text on black |
| `--color-text-inverse-tertiary` | `rgba(255,255,255,.516)` | Meta text on black |
| `--color-text-on-accent` | `#000` | Text on a yellow fill |
| `--color-text-primary` | `#000` | Headlines, body, icons |
| `--color-text-secondary` | `rgba(0,0,0,.677)` | Ledes, descriptions, secondary copy |
| `--color-text-tertiary` | `rgba(0,0,0,.583)` | Meta lines, counts, timestamps |

## Links
| Token | Value | Use |
|---|---|---|
| `--color-link` | `#000` | Text links |
| `--color-link-hover` | `#3A341C` | Link hover: Dark Gold, the same as the black button hover |
| `--color-link-inverse-hover` | `#FFEB69` | Link hover on black: yellow |

## Surfaces
| Token | Value | Use |
|---|---|---|
| `--color-bg-page` | `#fff` | Page background |
| `--color-surface-disabled` | `rgba(0,0,0,.057)` | Disabled field fill |
| `--color-surface-glass` | `rgba(255,255,255,.148)` | Frosted controls on video and photos |
| `--color-surface-hover-subtle` | `rgba(0,0,0,.028)` | Row hover in tables |
| `--color-surface-inverse` | `#000` | Black sections, top bar, footer |
| `--color-surface-inverse-raised` | `rgba(255,255,255,.088)` | Raised card on black |
| `--color-surface-media` | `#111111` | Behind video, dark media and the code sample |
| `--color-surface-muted` | `#F4F4F4` | Mist panels and cards |
| `--color-surface-muted-hover` | `#e9e9e9` | Mist panel hover |
| `--color-surface-placeholder` | `#e9e9e9` | Image placeholder while a photo loads |
| `--color-surface-raised` | `#fff` | White card on a Mist panel (one grey per panel) |
| `--color-surface-translucent-hover` | `rgba(255,255,255,.8)` | Chip hover on Mist |

## Borders
| Token | Value | Use |
|---|---|---|
| `--color-border-default` | `rgba(0,0,0,.112)` | Dividers, card outlines |
| `--color-border-hover` | `rgba(0,0,0,.276)` | Outline hover |
| `--color-border-inverse` | `#fff` | Strong outline on black |
| `--color-border-inverse-default` | `rgba(255,255,255,.148)` | Outline on black |
| `--color-border-inverse-strong` | `rgba(255,255,255,.370)` | Outline button on a photo |
| `--color-border-strong` | `#000` | Outline button hover, selected |
| `--color-border-subtle` | `rgba(0,0,0,.057)` | Faint dividers inside cards |

## Icons, ornaments and masks
| Token | Value | Use |
|---|---|---|
| `--color-icon-primary` | `#000` | Icons, star outlines |
| `--color-mask-opaque` | `#000` | The opaque stop of a CSS mask |
| `--color-ornament` | `rgba(0,0,0,.112)` | Rules, hatching, inactive dots, table-of-contents ticks |
| `--color-ornament-inverse` | `rgba(255,255,255,.370)` | Progress bars and dots on black |
| `--color-ornament-separator` | `rgba(0,0,0,.276)` | Breadcrumb slashes, meta-line dots |
| `--color-ornament-strong` | `rgba(0,0,0,.222)` | Carousel dots, chip markers |

## Accent and focus
| Token | Value | Use |
|---|---|---|
| `--color-accent` | `#FFEB69` | Bright Yellow: status dots, highlights, the one accent per view |
| `--color-accent-soft` | `rgba(255,235,105,.6)` | Soft yellow fill behind Dark Gold text |
| `--color-accent-strong` | `#3A341C` | Dark Gold: hover of black buttons and links |
| `--color-focus-ring` | `#000` | Keyboard focus ring |

## Rules
- **One grey per panel.** Never put Mist on Mist: a card on a Mist panel is white (`--color-surface-raised`).
- **Yellow is a signal**, not a fill: dots, a highlighted tag, a funding stage. One accent per view; never a yellow button or section.
- **Hover matches.** A text link hovers to the same colour as the black button hover (`--color-link-hover` = `--color-accent-strong`); on black, links hover yellow.
- **Roles, not tints.** Pages and components use roles (`--color-text-tertiary`), never a tint (`--color-ink-450`); `tools/lint_tokens.py` fails on a tint outside `tokens.css`.
- **Contrast.** Body, secondary (70% black, about 7:1) and tertiary text (55% black, 4.7:1 on white and Mist) meet WCAG AA. Tertiary on black is 50% white (5.3:1). Disabled (30%) is for disabled controls and the grey second line of headlines, an accepted exception.
- **Error red** appears only on form errors, always with a text message.

---
Generated by `tools/foundation_docs.py` from `css/tokens.css`. Edit the guidance in that script; values come from the tokens.
