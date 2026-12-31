# Colour
Synq is black and white. Mist panels carry content, Bright Yellow marks the one thing that matters in a view, and Dark Gold is the hover of every black control. Pages and components use **roles** (`--color-text-secondary`), never a scale step (`--color-gray-a11`); `tools/lint_tokens.py` enforces it.
## Brand palette
| Name | Token | Value |
|---|---|---|
| Black | `--color-black` | `#000` |
| White | `--color-white` | `#fff` |
| Mist | `--color-gray-2` | `#F4F4F4` |
| Bright Yellow | `--color-yellow-9` | `#FFEB69` |
| Dark Gold | `--color-yellow-12` | `#3A341C` |
| Error red | `--color-red-11` | `#c4321e` |
| Bright Orange | `--color-orange-9` | `#FFC091` |
| Dark Purple | `--color-orange-12` | `#27092F` |
| Bright Blue | `--color-blue-9` | `#A0E1E1` |
| Dark Charcoal | `--color-blue-12` | `#21231E` |
| Bright Pink | `--color-pink-9` | `#FFD8EF` |
| Dark Maroon | `--color-pink-12` | `#2D0A09` |

## Scales
Colour follows the structure Radix Colors and Vercel's Geist use: complete scales of **12 steps**, the same steps for every hue, and **each step designed for a job**. Steps 1 and 2 are backgrounds, 3 to 5 component backgrounds, 6 to 8 borders, 9 and 10 solid colour, 11 and 12 text. Choosing a colour means choosing a job, not a percentage.

- `gray-1` to `gray-12`: the neutral scale, from the white page (1) and Mist (2) to black text (12).
- `gray-a1` to `gray-a12`: the same steps as transparent black. They render exactly the solid step on white and stay right on Mist and over photos. Borders, text and hovers use these.
- `yellow-1` to `yellow-12`: Bright Yellow is step 9, Dark Gold step 12; steps 1 to 8 are its tints. `yellow-a1` to `yellow-a12` are the alpha twins.
- `red-1` to `red-12`, `red-a1` to `red-a12`: feedback. The error red is step 11; the other steps follow the Radix red scale.
- `orange-1` to `orange-12`, `blue-1` to `blue-12`, `pink-1` to `pink-12` and their alpha twins: the extended palette. Step 9 is the bright color, step 12 its dark partner for text and icons on it.
- `black-a1` to `black-a12`, `white-a1` to `white-a12`: overlays at fixed opacities (5, 10, 15, 20, 30, 40, 50, 60, 70, 80, 90, 95%), for scrims, shadows and everything on black, exactly as in Radix.

**Contrast is built in.** Steps 11 and 12 pass 4.5:1 on steps 1 to 3 of the same scale; `tools/lint_tokens.py` checks every scale is complete, every step is a clear step from the last, every alpha twin matches its solid step, and the brand anchors stay exact.


## What each step is for
| Step | Job | At Synq | gray | gray-a | yellow |
|---|---|---|---|---|---|
| 1 | Page background | White page, white card on Mist | `#fff` | `rgba(0,0,0,0)` | `#fffef9` |
| 2 | Subtle background | Mist panels and cards; hover tint on white | `#F4F4F4` | `rgba(0,0,0,.043)` | `#fffdf0` |
| 3 | UI element background | Nav pill, disabled field fill, hairlines inside cards | `#f0f0f0` | `rgba(0,0,0,.06)` | `#fffbe1` |
| 4 | Hovered element | Mist hover, image placeholder | `#e9e9e9` | `rgba(0,0,0,.086)` | `#fff8ca` |
| 5 | Selected or pressed element | Reserved for pressed and selected states | `#e5e5e5` | `rgba(0,0,0,.103)` | `#fff6bc` |
| 6 | Subtle borders | Dividers, card outlines, rules, inactive dots | `#dfdfdf` | `rgba(0,0,0,.125)` | `#fff3a5` |
| 7 | UI borders | Carousel and chip dots, strong ornaments | `#c7c7c7` | `rgba(0,0,0,.22)` | `#fff196` |
| 8 | Strong borders | Hover outlines, separators, disabled text, the grey headline line | `#bababa` | `rgba(0,0,0,.27)` | `#ffee80` |
| 9 | Solid colour | Bright Yellow (the accent) on the yellow scale | `#8c8c8c` | `rgba(0,0,0,.45)` | `#FFEB69` |
| 10 | Hovered solid; meta text on gray | Tertiary text (gray), yellow hover | `#6b6b6b` | `rgba(0,0,0,.58)` | `#F5DC3D` |
| 11 | Low-contrast text | Secondary text (gray), dark yellow text | `#525252` | `rgba(0,0,0,.68)` | `#7A6200` |
| 12 | High-contrast text | Body text: black (gray), Dark Gold (yellow) | `#000` | `rgba(0,0,0,1)` | `#3A341C` |

## Text contrast
| Text role | Token | L* | On white | On Mist | On black |
|---|---|---|---|---|---|
| `--color-text-primary` | `--color-gray-12` | 0 | 21.0:1 | 19.1:1 |  |
| `--color-text-secondary` | `--color-gray-a11` | 35 | 7.9:1 | 7.6:1 |  |
| `--color-text-tertiary` | `--color-gray-a10` | 45 | 5.3:1 | 5.2:1 |  |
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
| `--color-text-on-accent` | `#000` | Text on a yellow fill |
| `--color-text-primary` | `#000` | Headlines, body, icons |
| `--color-text-secondary` | `rgba(0,0,0,.68)` | Ledes, descriptions, secondary copy |
| `--color-text-tertiary` | `rgba(0,0,0,.58)` | Meta lines, counts, timestamps |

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
| `--color-surface-glow` | `rgba(255,235,105,.2)` |  |
| `--color-surface-hover-subtle` | `rgba(0,0,0,.043)` | Row hover in tables |
| `--color-surface-inverse` | `#000` | Black sections, top bar, footer |
| `--color-surface-inverse-raised` | `rgba(255,255,255,.1)` | Raised card on black |
| `--color-surface-media` | `rgba(0,0,0,.95)` | Behind video, dark media and the code sample |
| `--color-surface-muted` | `#F4F4F4` | Mist panels and cards |
| `--color-surface-muted-hover` | `#e9e9e9` | Mist panel hover |
| `--color-surface-muted-strong` | `#e5e5e5` | Header bar on a Mist table |
| `--color-surface-placeholder` | `#e9e9e9` | Image placeholder while a photo loads |
| `--color-surface-raised` | `#fff` | White card on a Mist panel (one grey per panel) |
| `--color-surface-translucent-hover` | `rgba(255,255,255,.8)` | Chip hover on Mist |

## Borders
| Token | Value | Use |
|---|---|---|
| `--color-border-card` | `#e9e9e9` |  |
| `--color-border-control` | `rgba(0,0,0,.086)` |  |
| `--color-border-default` | `rgba(0,0,0,.125)` | Dividers, card outlines |
| `--color-border-hover` | `rgba(0,0,0,.27)` | Outline hover |
| `--color-border-inverse` | `#fff` | Strong outline on black |
| `--color-border-inverse-default` | `rgba(255,255,255,.15)` | Outline on black |
| `--color-border-inverse-strong` | `rgba(255,255,255,.4)` | Outline button on a photo |
| `--color-border-strong` | `#000` | Outline button hover, selected |
| `--color-border-subtle` | `rgba(0,0,0,.06)` | Faint dividers inside cards |

## Icons, ornaments and masks
| Token | Value | Use |
|---|---|---|
| `--color-icon-primary` | `#000` | Icons, star outlines |
| `--color-mask-opaque` | `#000` | The opaque stop of a CSS mask |
| `--color-ornament` | `rgba(0,0,0,.125)` | Rules, hatching, inactive dots, table-of-contents ticks |
| `--color-ornament-inverse` | `rgba(255,255,255,.4)` | Progress bars and dots on black |
| `--color-ornament-separator` | `rgba(0,0,0,.27)` | Breadcrumb slashes, meta-line dots |
| `--color-ornament-strong` | `rgba(0,0,0,.22)` | Carousel dots, chip markers |

## Accent and focus
| Token | Value | Use |
|---|---|---|
| `--color-accent` | `#FFEB69` | Bright Yellow: status dots, highlights, the one accent per view |
| `--color-accent-blue` | `#A0E1E1` |  |
| `--color-accent-blue-faint` | `#ecf9f9` |  |
| `--color-accent-blue-line` | `#c6eded` |  |
| `--color-accent-blue-soft` | `#def4f4` |  |
| `--color-accent-blue-strong` | `#21231E` |  |
| `--color-accent-faint` | `#fff8ca` |  |
| `--color-accent-orange` | `#FFC091` |  |
| `--color-accent-orange-faint` | `#fff2e9` |  |
| `--color-accent-orange-line` | `#ffd9bd` |  |
| `--color-accent-orange-soft` | `#ffe9d8` |  |
| `--color-accent-orange-strong` | `#27092F` |  |
| `--color-accent-pink` | `#FFD8EF` |  |
| `--color-accent-pink-faint` | `#fff1f9` |  |
| `--color-accent-pink-line` | `#ffdef1` |  |
| `--color-accent-pink-soft` | `#ffe8f5` |  |
| `--color-accent-pink-strong` | `#2D0A09` |  |
| `--color-accent-soft` | `#fff3a5` | Soft yellow fill behind Dark Gold text |
| `--color-accent-strong` | `#3A341C` | Dark Gold: hover of black buttons and links |
| `--color-focus-ring` | `#000` | Keyboard focus ring |

## Rules
- **One grey per panel.** Never put Mist on Mist: a card on a Mist panel is white (`--color-surface-raised`).
- **Yellow is a signal**, not a fill: dots, a highlighted tag, a funding stage. One accent per view; never a yellow button or section.
- **The extended palette is only for the lanes of a schedule with their cards, the service pills of `<TeamPlan>` and the pictures of `<ResultVisual>`**, in light tints, never for icons elsewhere. In a picture they take about 30%, beside 70% black, white, gray and yellow. Each bright color carries text and icons in its own dark partner only, always with a label, never as the only signal. Buttons, links and section backgrounds stay black, white and Mist.
- **Hover matches.** A text link hovers to the same colour as the black button hover (`--color-link-hover` = `--color-accent-strong`); on black, links hover yellow.
- **Roles, not tints.** Pages and components use roles (`--color-text-tertiary`), never a scale step (`--color-gray-a10`); `tools/lint_tokens.py` fails on a step outside `tokens.css`. A new need maps to a step by its job; scales never grow past 12.
- **Contrast.** Body (`gray-12`), secondary (`gray-a11`) and tertiary text (`gray-a10`) meet WCAG AA on white and Mist. Tertiary on black is `white-a7` (5.3:1). Disabled (`gray-a8`) is for disabled controls and the grey second line of headlines, an accepted exception.
- **Error red** appears only on form errors, always with a text message.

---
Generated by `tools/foundation_docs.py` from `css/tokens.css`. Edit the guidance in that script; values come from the tokens.
