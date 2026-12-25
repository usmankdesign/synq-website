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

Supporting neutrals: `--color-gray-100` #eeeeee, `--color-gray-200` #e9e9e9, `--color-gray-950` #111, `--color-gray-975` #0d0d0d. Use them only through roles.

## Transparency scale
Tints of black, white and yellow sit on one scale of opacity steps (`a050` = 5%, `a700` = 70%). A new tint snaps to the nearest step (`tools/curate_alpha.py`).

| Base | Steps in use |
|---|---|
| black | 0%, 2.5%, 5%, 10%, 12%, 15%, 20%, 25%, 30%, 45%, 50%, 55%, 60%, 70%, 90% |
| white | 8%, 15%, 20%, 35%, 40%, 50%, 60%, 70%, 80%, 90% |
| yellow-300 | 0%, 20%, 55%, 60%, 70% |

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
| `--color-surface-code` | `#0d0d0d` | Code sample panel |
| `--color-surface-disabled` | `rgba(0,0,0,.05)` |  |
| `--color-surface-glass` | `rgba(255,255,255,.15)` | Frosted control on media |
| `--color-surface-glass-strong` | `rgba(255,255,255,.2)` | Larger frosted control on media |
| `--color-surface-hover-subtle` | `rgba(0,0,0,.025)` | Row hover in tables |
| `--color-surface-inverse` | `#000` | Black sections, top bar, footer |
| `--color-surface-inverse-raised` | `rgba(255,255,255,.08)` | Raised card on black |
| `--color-surface-media` | `#111` | Behind video and dark media |
| `--color-surface-muted` | `#F4F4F4` | Mist panels and cards |
| `--color-surface-muted-hover` | `#eeeeee` | Mist panel hover |
| `--color-surface-overlay` | `rgba(255,255,255,.8)` | Frosted header behind content |
| `--color-surface-placeholder` | `#e9e9e9` | Image placeholder while a photo loads |
| `--color-surface-raised` | `#fff` | White card on a Mist panel (one grey per panel) |
| `--color-surface-translucent-hover` | `rgba(255,255,255,.6)` | Chip hover on Mist |

## Borders
| Token | Value | Use |
|---|---|---|
| `--color-border-default` | `rgba(0,0,0,.12)` | Dividers, card outlines |
| `--color-border-hover` | `rgba(0,0,0,.3)` | Outline hover |
| `--color-border-inverse` | `#fff` | Strong outline on black |
| `--color-border-inverse-default` | `rgba(255,255,255,.2)` | Outline on black |
| `--color-border-inverse-strong` | `rgba(255,255,255,.4)` | Outline button on a photo |
| `--color-border-inverse-subtle` | `rgba(255,255,255,.15)` | Dividers on black |
| `--color-border-strong` | `#000` | Outline button hover, selected |
| `--color-border-subtle` | `rgba(0,0,0,.05)` | Faint dividers inside cards |

## Icons, ornaments and masks
| Token | Value | Use |
|---|---|---|
| `--color-icon-primary` | `#000` | Icons, star outlines |
| `--color-mask-opaque` | `#000` | The opaque stop of a CSS mask |
| `--color-ornament` | `rgba(0,0,0,.15)` | Rules, hatching, table-of-contents ticks |
| `--color-ornament-inverse` | `rgba(255,255,255,.35)` | Progress bars and dots on black |
| `--color-ornament-separator` | `rgba(0,0,0,.3)` | Breadcrumb slashes, meta-line dots |
| `--color-ornament-strong` | `rgba(0,0,0,.2)` | Carousel dots, chip markers |
| `--color-ornament-subtle` | `rgba(0,0,0,.1)` | Inactive dot indicators |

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
- **Contrast.** Body, secondary (70% black, about 7:1) and tertiary text (55% black, 4.7:1 on white and Mist) meet WCAG AA. Tertiary on black is 50% white (5.3:1). Disabled (30%) is for disabled controls and the grey second line of headlines, an accepted exception.
- **Error red** appears only on form errors, always with a text message.

---
Generated by `tools/foundation_docs.py` from `css/tokens.css`. Edit the guidance in that script; values come from the tokens.
