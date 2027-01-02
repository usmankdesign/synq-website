# Colour
Synq is black and white. Mist panels carry content, Bright Yellow marks the one thing that matters in a view, and Dark Gold is the hover of every black control. Pages and components use **roles** (`--color-text-secondary`), never a scale step (`--color-gray-a11`); `tools/lint_tokens.py` enforces it.
## Brand palette
| Name | Token | Value |
|---|---|---|
| Black | `--color-black` | `#000` |
| White | `--color-white` | `#fff` |
| Mist | `--color-gray-3` | `#F4F4F4` |
| Bright Yellow | `--color-yellow-9` | `#FFEB69` |
| Dark Gold | `--color-yellow-12` | `#3A341C` |
| Error red | `--color-red-11` | `#c4321e` |
| Yellow light | `--color-yellow-4` | `#FFF7C7` |
| Yellow hover | `--color-yellow-10` | `#F5DA3D` |
| Gold black | `--color-gold-black` | `#14120A` |

## Scales
Colour follows the structure Radix Colors and Vercel's Geist use: complete scales of **12 steps**, the same steps for every hue, and **each step designed for a job**. Steps 1 and 2 are backgrounds, 3 to 5 component backgrounds, 6 to 8 borders, 9 and 10 solid colour, 11 and 12 text. Choosing a colour means choosing a job, not a percentage.

- `gray-1` to `gray-12`: the neutral scale, from the white page (1) and Mist (3) to near-black text (12).
- `gray-a1` to `gray-a12`: the same steps as transparent black. They render exactly the solid step on white and stay right on Mist and over photos. Borders, text and hovers use these.
- `yellow-1` to `yellow-12`: Bright Yellow is step 9, Dark Gold step 12; steps 1 to 8 are its tints. `yellow-a1` to `yellow-a12` are the alpha twins.
- `red-1` to `red-12`, `red-a1` to `red-a12`: feedback. The error red is step 11; the other steps follow the Radix red scale.
- `black-a1` to `black-a12`, `white-a1` to `white-a12`: overlays at fixed opacities (5, 10, 15, 20, 30, 40, 50, 60, 70, 80, 90, 95%), for scrims, shadows and everything on black, exactly as in Radix.

**Contrast is built in.** Steps 11 and 12 pass 4.5:1 on steps 1 to 3 of the same scale; `tools/lint_tokens.py` checks every scale is complete, every step is a clear step from the last, every alpha twin matches its solid step, and the brand anchors stay exact.


## Extended palette
Chosen by Usman on 2027-01-01. It replaces the orange, blue and pink pairs.

**Soft colors** carry near-black text. Each has a light tint, halfway to white. They also run together as one gradient, `--effect-soft-flow`. A color keeps its meaning everywhere.

| Name | Token | Value | Light tint | Stands for |
|---|---|---|---|---|
| Butter | `--color-yellow-6` | `#FFF1A3` | `#FFF7C7` | AI |
| Peach | `--color-peach` | `#FFD9BF` | `#FFECDF` | Design |
| Rose | `--color-rose` | `#FFC9DC` | `#FFE4EE` | Removed, missing or wrong |
| Lavender | `--color-lavender` | `#DCD0FF` | `#EEE8FF` | Strategy |
| Sky | `--color-sky` | `#B5DCFF` | `#DAEEFF` | Build |
| Mint | `--color-mint` | `#C0F0DA` | `#E0F8ED` | Growth; added, passed or live |

**Deep gradients** carry white text; every stop passes 4.5:1. They run from "from" to "to" at 160 degrees, with "turn" as a glow at the top right.

| Name | Token | From | To | Turn |
|---|---|---|---|---|
| Gold | `--effect-deep-gold` | `#8A6508` | `#2A1E04` | `#A3520A` |
| Violet | `--effect-deep-violet` | `#6A45DB` | `#211152` | `#9A35A8` |
| Cobalt | `--effect-deep-cobalt` | `#2A5BE0` | `#0E1D5C` | `#5A45CF` |
| Ember | `--effect-deep-ember` | `#C4441C` | `#5A1A0A` | `#B0285A` |
| Forest | `--effect-deep-forest` | `#167A52` | `#06301F` | `#3F7414` |
| Midnight | `--effect-deep-midnight` | `#123A66` | `#050E1C` | `#3A2A70` |

## What each step is for
| Step | Job | At Synq | gray | gray-a | yellow |
|---|---|---|---|---|---|
| 1 | Page background | White page, white card on Mist | `#fff` | `rgba(0,0,0,0)` | `#fffef9` |
| 2 | Subtle background | The faintest panel | `#FAFAFA` | `rgba(0,0,0,.02)` | `#fffdf0` |
| 3 | UI element background | Mist panels and cards; hover tint on white, disabled field fill | `#F4F4F4` | `rgba(0,0,0,.043)` | `#fffbe1` |
| 4 | Hovered element | Hairlines inside cards | `#ededed` | `rgba(0,0,0,.071)` | `#FFF7C7` |
| 5 | Selected or pressed element | Mist hover, image placeholder, card outlines | `#E6E6E6` | `rgba(0,0,0,.098)` | `#fff6bc` |
| 6 | Subtle borders | Dividers, rules, inactive dots | `#dedede` | `rgba(0,0,0,.129)` | `#FFF1A3` |
| 7 | UI borders | Carousel and chip dots, strong ornaments | `#D2D2D2` | `rgba(0,0,0,.176)` | `#fff196` |
| 8 | Strong borders | Hover outlines, separators, disabled text, the grey headline line | `#bababa` | `rgba(0,0,0,.27)` | `#ffee80` |
| 9 | Solid colour | Bright Yellow (the accent) on the yellow scale | `#A1A1A1` | `rgba(0,0,0,.369)` | `#FFEB69` |
| 10 | Hovered solid; meta text on gray | Tertiary text (gray), yellow hover | `#717171` | `rgba(0,0,0,.557)` | `#F5DA3D` |
| 11 | Low-contrast text | Secondary text (gray), dark yellow text | `#3F3F3F` | `rgba(0,0,0,.753)` | `#7A6200` |
| 12 | High-contrast text | Body text: near-black (gray), Dark Gold (yellow) | `#141414` | `rgba(0,0,0,.922)` | `#3A341C` |

## Text contrast
| Text role | Token | L* | On white | On Mist | On black |
|---|---|---|---|---|---|
| `--color-text-primary` | `--color-gray-12` | 6 | 18.4:1 | 16.7:1 |  |
| `--color-text-secondary` | `--color-gray-a11` | 27 | 10.5:1 | 10.0:1 |  |
| `--color-text-tertiary` | `--color-gray-a10` | 48 | 4.9:1 | 4.8:1 |  |
| `--color-text-disabled` | `--color-gray-a8` | 76 | 1.9:1 | 1.9:1 |  |
| `--color-text-inverse` | `--color-white` | 100 |  |  | 21.0:1 |
| `--color-text-inverse-secondary` | `--color-white-a9` | 73 |  |  | 10.0:1 |
| `--color-text-inverse-tertiary` | `--color-white-a7` | 53 |  |  | 5.3:1 |

On black, text uses the white overlays: secondary `white-a9` (70%), tertiary `white-a7` (50%).

## Text
| Token | Value | Use |
|---|---|---|
| `--color-text-accent-on-dark` | `#FFEB69` | Yellow highlights on black |
| `--color-text-accent-strong` | `#3A341C` | Dark Gold text on soft yellow |
| `--color-text-code-string` | `rgba(255,235,105,.7)` | Strings in the code sample |
| `--color-text-danger` | `#c4321e` | Form errors only |
| `--color-text-disabled` | `rgba(0,0,0,.27)` | The grey second line of a headline; disabled text |
| `--color-text-inverse` | `#fff` | Text on black |
| `--color-text-inverse-secondary` | `rgba(255,255,255,.7)` | Secondary text on black |
| `--color-text-inverse-tertiary` | `rgba(255,255,255,.5)` | Meta text on black |
| `--color-text-on-accent` | `#141414` | Text on a yellow fill |
| `--color-text-primary` | `#141414` | Headlines, body, icons |
| `--color-text-secondary` | `rgba(0,0,0,.753)` | Ledes, descriptions, secondary copy |
| `--color-text-tertiary` | `rgba(0,0,0,.557)` | Meta lines, counts, timestamps |

## Links
| Token | Value | Use |
|---|---|---|
| `--color-link` | `#141414` | Text links |
| `--color-link-hover` | `#3A341C` | Link hover: Dark Gold, the same as the black button hover |
| `--color-link-inverse-hover` | `#FFEB69` | Link hover on black: yellow |

## Surfaces
| Token | Value | Use |
|---|---|---|
| `--color-bg-page` | `#fff` | Page background |
| `--color-surface-disabled` | `rgba(0,0,0,.043)` | Disabled field fill |
| `--color-surface-glass` | `rgba(255,255,255,.15)` | Frosted controls on video and photos |
| `--color-surface-glow` | `rgba(255,235,105,.2)` |  |
| `--color-surface-gold-black` | `#14120A` |  |
| `--color-surface-hover-subtle` | `rgba(0,0,0,.043)` | Row hover in tables |
| `--color-surface-inverse` | `#000` | Black sections, top bar, footer |
| `--color-surface-inverse-panel` | `color-mix(in srgb,#fff 12%,#000)` |  |
| `--color-surface-inverse-raised` | `rgba(255,255,255,.1)` | Raised card on black |
| `--color-surface-media` | `rgba(0,0,0,.95)` | Behind video, dark media and the code sample |
| `--color-surface-muted` | `#F4F4F4` | Mist panels and cards |
| `--color-surface-muted-hover` | `#E6E6E6` | Mist panel hover |
| `--color-surface-muted-strong` | `#E6E6E6` | Header bar on a Mist table |
| `--color-surface-placeholder` | `#E6E6E6` | Image placeholder while a photo loads |
| `--color-surface-raised` | `#fff` | White card on a Mist panel (one grey per panel) |
| `--color-surface-subtle` | `#FAFAFA` |  |
| `--color-surface-translucent-hover` | `rgba(255,255,255,.8)` | Chip hover on Mist |

## Borders
| Token | Value | Use |
|---|---|---|
| `--color-border-card` | `#E6E6E6` |  |
| `--color-border-control` | `rgba(0,0,0,.098)` |  |
| `--color-border-default` | `rgba(0,0,0,.129)` | Dividers, card outlines |
| `--color-border-hover` | `rgba(0,0,0,.27)` | Outline hover |
| `--color-border-inverse` | `#fff` | Strong outline on black |
| `--color-border-inverse-default` | `rgba(255,255,255,.15)` | Outline on black |
| `--color-border-inverse-strong` | `rgba(255,255,255,.4)` | Outline button on a photo |
| `--color-border-strong` | `#141414` | Outline button hover, selected |
| `--color-border-subtle` | `rgba(0,0,0,.071)` | Faint dividers inside cards |

## Icons, ornaments and masks
| Token | Value | Use |
|---|---|---|
| `--color-icon-primary` | `#141414` | Icons, star outlines |
| `--color-mask-opaque` | `#000` | The opaque stop of a CSS mask |
| `--color-ornament` | `rgba(0,0,0,.129)` | Rules, hatching, inactive dots, table-of-contents ticks |
| `--color-ornament-inverse` | `rgba(255,255,255,.4)` | Progress bars and dots on black |
| `--color-ornament-separator` | `rgba(0,0,0,.27)` | Breadcrumb slashes, meta-line dots |
| `--color-ornament-strong` | `rgba(0,0,0,.176)` | Carousel dots, chip markers |

## Accent and focus
| Token | Value | Use |
|---|---|---|
| `--color-accent` | `#FFEB69` | Bright Yellow: status dots, highlights, the one accent per view |
| `--color-accent-butter` | `#FFF1A3` |  |
| `--color-accent-faint` | `#FFF7C7` |  |
| `--color-accent-flame` | `#F55C35` |  |
| `--color-accent-flame-soft` | `#FFC3B1` |  |
| `--color-accent-lavender` | `#DCD0FF` |  |
| `--color-accent-lavender-soft` | `#EEE8FF` |  |
| `--color-accent-mint` | `#C0F0DA` |  |
| `--color-accent-mint-soft` | `#E0F8ED` |  |
| `--color-accent-peach` | `#FFD9BF` |  |
| `--color-accent-peach-soft` | `#FFECDF` |  |
| `--color-accent-rose` | `#FFC9DC` |  |
| `--color-accent-rose-soft` | `#FFE4EE` |  |
| `--color-accent-sky` | `#B5DCFF` |  |
| `--color-accent-sky-soft` | `#DAEEFF` |  |
| `--color-accent-soft` | `#FFF1A3` | Soft yellow fill behind Dark Gold text |
| `--color-accent-strong` | `#3A341C` | Dark Gold: hover of black buttons and links |
| `--color-focus-ring` | `#141414` | Keyboard focus ring |

## Rules
- **One grey per panel.** Never put Mist on Mist: a card on a Mist panel is white (`--color-surface-raised`).
- **Yellow is a signal**, not a fill: dots, a highlighted tag, a funding stage. One accent per view; never a yellow button or section.
- **The extended palette is only for the lanes of a schedule with their cards, the service pills of `<TeamPlan>`, the left edge of the cards of `<SelfCheck>` and `<AuditReport>`, and the pictures (`foundations/pictures.md`)**, in light tints, never for icons elsewhere. In a picture they take about 30%, beside 70% black, white, gray and yellow. Text and icons on a soft color are near-black, always with a label, never as the only signal. Deep gradients are in the system but on no page yet: Usman decides where they go. Buttons, links and section backgrounds stay black, white and Mist.
- **Hover matches.** A text link hovers to the same colour as the black button hover (`--color-link-hover` = `--color-accent-strong`); on black, links hover yellow.
- **Roles, not tints.** Pages and components use roles (`--color-text-tertiary`), never a scale step (`--color-gray-a10`); `tools/lint_tokens.py` fails on a step outside `tokens.css`. A new need maps to a step by its job; scales never grow past 12.
- **Contrast.** Body (`gray-12`), secondary (`gray-a11`) and tertiary text (`gray-a10`) meet WCAG AA on white and Mist. Tertiary on black is `white-a7` (5.3:1). Disabled (`gray-a8`) is for disabled controls and the grey second line of headlines, an accepted exception.
- **Error red** appears only on form errors, always with a text message.

---
Generated by `tools/foundation_docs.py` from `css/tokens.css`. Edit the guidance in that script; values come from the tokens.
