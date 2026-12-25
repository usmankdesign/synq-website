# Colour
Synq is black and white. Mist panels carry content, Bright Yellow marks the one thing that matters in a view, and Dark Gold is the hover of every black control. Pages and components use **roles** (`--color-text-secondary`), never the palette (`--color-black-a700`); `tools/lint_tokens.py` enforces it.
## Brand palette
| Name | Token | Value |
|---|---|---|
| Black | `--color-black` | `#000` |
| White | `--color-white` | `#fff` |
| Mist | `--color-gray-50` | `#F4F4F4` |
| Bright Yellow | `--color-yellow-300` | `#FFEB69` |
| Dark Gold | `--color-gold-900` | `#3A341C` |
| Error red | `--color-red-600` | `#c4321e` |

Supporting neutrals: `--color-gray-100` #ebebeb, `--color-gray-950` #111. Use them only through roles.

## Tints: every step has a job
Transparent black, white and yellow carry the greys, borders and overlays, so one value works on white, on Mist and over photos. Each scale is short, and neighbouring steps are clearly different: they roughly double at the light end (3, 6, 12, 20, 30%), where the eye is most sensitive, and move 15 points or more above that (55, 70, 90%). Two steps that look the same in use are one step. This follows how mature systems build colour: Radix designs each of its 12 steps for a specific use, and Primer keeps base colours out of product code, using only functional roles.

| Token | Value | Job |
|---|---|---|
| `--color-black-a030` | `rgba(0,0,0,.03)` | Hover tint on white (table rows) |
| `--color-black-a060` | `rgba(0,0,0,.06)` | Faint fills and hairlines: disabled fields, the nav pill, soft shadows |
| `--color-black-a120` | `rgba(0,0,0,.12)` | Borders, dividers, inactive dots, rules, hatching |
| `--color-black-a200` | `rgba(0,0,0,.2)` | Strong ornaments (carousel and chip dots), shadows |
| `--color-black-a300` | `rgba(0,0,0,.3)` | Separators, disabled text, the grey headline line, hover borders |
| `--color-black-a550` | `rgba(0,0,0,.55)` | Tertiary text (4.7:1), photo scrims, rings |
| `--color-black-a700` | `rgba(0,0,0,.7)` | Secondary text (about 7:1), strong scrims |
| `--color-black-a900` | `rgba(0,0,0,.9)` | The deepest scrim (bottom of the CTA photo) |
| `--color-gray-100` | `#ebebeb` | One step darker than Mist: Mist hover, image placeholders |
| `--color-gray-950` | `#111` | Behind video, dark media and the code sample |
| `--color-white-a080` | `rgba(255,255,255,.08)` | Raised tiles on black |
| `--color-white-a150` | `rgba(255,255,255,.15)` | Borders on black, frosted controls on media |
| `--color-white-a350` | `rgba(255,255,255,.35)` | Progress bars and dots on black, outlines on photos |
| `--color-white-a500` | `rgba(255,255,255,.5)` | Tertiary text on black (5.3:1) |
| `--color-white-a700` | `rgba(255,255,255,.7)` | Secondary text on black |
| `--color-white-a800` | `rgba(255,255,255,.8)` | The header glass, chip hover on Mist |
| `--color-white-a900` | `rgba(255,255,255,.9)` | The header glass once scrolled |
| `--color-yellow-300-a200` | `rgba(255,235,105,.2)` | Soft glow around yellow dots |
| `--color-yellow-300-a550` | `rgba(255,235,105,.55)` | Soft yellow tag fill, pulse rings |
| `--color-yellow-300-a700` | `rgba(255,235,105,.7)` | Strings in the code sample |

Adding a tint needs a job no step does. Check the table first; most needs are a role on an existing step.

## Text
| Token | Value | Use |
|---|---|---|
| `--color-text-accent-on-dark` | `#FFEB69` | Yellow highlights on black |
| `--color-text-accent-strong` | `#3A341C` | Dark Gold text on soft yellow |
| `--color-text-code-string` | `rgba(255,235,105,.7)` | Strings in the code sample |
| `--color-text-danger` | `#c4321e` | Form errors only |
| `--color-text-disabled` | `rgba(0,0,0,.3)` | The grey second line of a headline; disabled text |
| `--color-text-inverse` | `#fff` | Text on black |
| `--color-text-inverse-secondary` | `rgba(255,255,255,.7)` | Secondary text on black |
| `--color-text-inverse-tertiary` | `rgba(255,255,255,.5)` | Meta text on black |
| `--color-text-on-accent` | `#000` | Text on a yellow fill |
| `--color-text-primary` | `#000` | Headlines, body, icons |
| `--color-text-secondary` | `rgba(0,0,0,.7)` | Ledes, descriptions, secondary copy |
| `--color-text-tertiary` | `rgba(0,0,0,.55)` | Meta lines, counts, timestamps |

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
| `--color-surface-disabled` | `rgba(0,0,0,.06)` | Disabled field fill |
| `--color-surface-glass` | `rgba(255,255,255,.15)` | Frosted controls on video and photos |
| `--color-surface-hover-subtle` | `rgba(0,0,0,.03)` | Row hover in tables |
| `--color-surface-inverse` | `#000` | Black sections, top bar, footer |
| `--color-surface-inverse-raised` | `rgba(255,255,255,.08)` | Raised card on black |
| `--color-surface-media` | `#111` | Behind video, dark media and the code sample |
| `--color-surface-muted` | `#F4F4F4` | Mist panels and cards |
| `--color-surface-muted-hover` | `#ebebeb` | Mist panel hover |
| `--color-surface-placeholder` | `#ebebeb` | Image placeholder while a photo loads |
| `--color-surface-raised` | `#fff` | White card on a Mist panel (one grey per panel) |
| `--color-surface-translucent-hover` | `rgba(255,255,255,.8)` | Chip hover on Mist |

## Borders
| Token | Value | Use |
|---|---|---|
| `--color-border-default` | `rgba(0,0,0,.12)` | Dividers, card outlines |
| `--color-border-hover` | `rgba(0,0,0,.3)` | Outline hover |
| `--color-border-inverse` | `#fff` | Strong outline on black |
| `--color-border-inverse-default` | `rgba(255,255,255,.15)` | Outline on black |
| `--color-border-inverse-strong` | `rgba(255,255,255,.35)` | Outline button on a photo |
| `--color-border-strong` | `#000` | Outline button hover, selected |
| `--color-border-subtle` | `rgba(0,0,0,.06)` | Faint dividers inside cards |

## Icons, ornaments and masks
| Token | Value | Use |
|---|---|---|
| `--color-icon-primary` | `#000` | Icons, star outlines |
| `--color-mask-opaque` | `#000` | The opaque stop of a CSS mask |
| `--color-ornament` | `rgba(0,0,0,.12)` | Rules, hatching, inactive dots, table-of-contents ticks |
| `--color-ornament-inverse` | `rgba(255,255,255,.35)` | Progress bars and dots on black |
| `--color-ornament-separator` | `rgba(0,0,0,.3)` | Breadcrumb slashes, meta-line dots |
| `--color-ornament-strong` | `rgba(0,0,0,.2)` | Carousel dots, chip markers |

## Accent and focus
| Token | Value | Use |
|---|---|---|
| `--color-accent` | `#FFEB69` | Bright Yellow: status dots, highlights, the one accent per view |
| `--color-accent-soft` | `rgba(255,235,105,.55)` | Soft yellow fill behind Dark Gold text |
| `--color-accent-strong` | `#3A341C` | Dark Gold: hover of black buttons and links |
| `--color-focus-ring` | `#000` | Keyboard focus ring |

## Rules
- **One grey per panel.** Never put Mist on Mist: a card on a Mist panel is white (`--color-surface-raised`).
- **Yellow is a signal**, not a fill: dots, a highlighted tag, a funding stage. One accent per view; never a yellow button or section.
- **Hover matches.** A text link hovers to the same colour as the black button hover (`--color-link-hover` = `--color-accent-strong`); on black, links hover yellow.
- **Roles, not tints.** Pages and components use roles (`--color-text-tertiary`), never a tint (`--color-black-a550`); `tools/lint_tokens.py` fails on a tint outside `tokens.css`.
- **Contrast.** Body, secondary (70% black, about 7:1) and tertiary text (55% black, 4.7:1 on white and Mist) meet WCAG AA. Tertiary on black is 50% white (5.3:1). Disabled (30%) is for disabled controls and the grey second line of headlines, an accepted exception.
- **Error red** appears only on form errors, always with a text message.

---
Generated by `tools/foundation_docs.py` from `css/tokens.css`. Edit the guidance in that script; values come from the tokens.
