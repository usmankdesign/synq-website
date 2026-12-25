# Colour

Synq is a black and white interface. Two brand accents carry meaning; everything else is a neutral.

## Brand colours

| Name | Hex | Token | Use |
|---|---|---|---|
| Black | `#000000` | `--color-black` | Text, dark surfaces, primary buttons |
| White | `#FFFFFF` | `--color-white` | Page, text on dark |
| Mist | `#F4F4F4` | `--color-gray-50` | Grey panels and cards (one grey per panel, never white on grey) |
| Bright Yellow | `#FFEB69` | `--color-yellow-300` | Accent: action dots, highlights on dark, active states |
| Dark Gold | `#3A341C` | `--color-gold-900` | Accent: hover of black buttons, text on yellow |
| Error red | `#C4321E` | `--color-red-600` | Form errors only |

## Rules

- Use semantic tokens (`--color-text-*`, `--color-surface-*`, `--color-border-*`, `--color-accent*`) in components and pages. Primitives are for tints no role covers yet.
- Yellow is a signal, not a fill. It marks one thing per view: a status dot, the active nav pill, a highlighted word on black. No yellow in icons that sit in neutral panels.
- Text hover colour for text links matches the button hover background (Dark Gold on light, Yellow on dark).
- Transparency comes from alpha primitives (`--color-black-a120`, `--color-white-a780`, `--color-yellow-300-a350`…), where the number is per-mille opacity.
- Contrast: black on white and Mist pass WCAG AAA. Secondary text (black 68%) passes AA on white and Mist. Tertiary text (black 46%) is for meta and large type only. Dark Gold on Yellow passes AA. Do not set yellow text on white.

## Neutral and alpha scale

| Token | Value |
|---|---|
| `--color-black` | `#000` |
| `--color-black-a000` | `rgba(0,0,0,0)` |
| `--color-black-a025` | `rgba(0,0,0,.025)` |
| `--color-black-a045` | `rgba(0,0,0,.045)` |
| `--color-black-a060` | `rgba(0,0,0,.06)` |
| `--color-black-a100` | `rgba(0,0,0,.1)` |
| `--color-black-a120` | `rgba(0,0,0,.12)` |
| `--color-black-a140` | `rgba(0,0,0,.14)` |
| `--color-black-a150` | `rgba(0,0,0,.15)` |
| `--color-black-a160` | `rgba(0,0,0,.16)` |
| `--color-black-a180` | `rgba(0,0,0,.18)` |
| `--color-black-a220` | `rgba(0,0,0,.22)` |
| `--color-black-a250` | `rgba(0,0,0,.25)` |
| `--color-black-a300` | `rgba(0,0,0,.3)` |
| `--color-black-a320` | `rgba(0,0,0,.32)` |
| `--color-black-a420` | `rgba(0,0,0,.42)` |
| `--color-black-a450` | `rgba(0,0,0,.45)` |
| `--color-black-a460` | `rgba(0,0,0,.46)` |
| `--color-black-a500` | `rgba(0,0,0,.5)` |
| `--color-black-a550` | `rgba(0,0,0,.55)` |
| `--color-black-a600` | `rgba(0,0,0,.6)` |
| `--color-black-a680` | `rgba(0,0,0,.68)` |
| `--color-black-a700` | `rgba(0,0,0,.7)` |
| `--color-black-a720` | `rgba(0,0,0,.72)` |
| `--color-black-a900` | `rgba(0,0,0,.9)` |
| `--color-gray-50` | `#F4F4F4` |
| `--color-gray-100` | `#eeeeee` |
| `--color-gray-150` | `#ececec` |
| `--color-gray-200` | `#e9e9e9` |
| `--color-gray-250` | `#e6e6e6` |
| `--color-gray-300` | `#ddd` |
| `--color-gray-950` | `#111` |
| `--color-gray-975` | `#0d0d0d` |
| `--color-white` | `#fff` |
| `--color-white-a050` | `rgba(255,255,255,.05)` |
| `--color-white-a070` | `rgba(255,255,255,.07)` |
| `--color-white-a080` | `rgba(255,255,255,.08)` |
| `--color-white-a100` | `rgba(255,255,255,.1)` |
| `--color-white-a120` | `rgba(255,255,255,.12)` |
| `--color-white-a140` | `rgba(255,255,255,.14)` |
| `--color-white-a160` | `rgba(255,255,255,.16)` |
| `--color-white-a180` | `rgba(255,255,255,.18)` |
| `--color-white-a200` | `rgba(255,255,255,.2)` |
| `--color-white-a240` | `rgba(255,255,255,.24)` |
| `--color-white-a350` | `rgba(255,255,255,.35)` |
| `--color-white-a380` | `rgba(255,255,255,.38)` |
| `--color-white-a400` | `rgba(255,255,255,.4)` |
| `--color-white-a420` | `rgba(255,255,255,.42)` |
| `--color-white-a450` | `rgba(255,255,255,.45)` |
| `--color-white-a500` | `rgba(255,255,255,.5)` |
| `--color-white-a550` | `rgba(255,255,255,.55)` |
| `--color-white-a600` | `rgba(255,255,255,.6)` |
| `--color-white-a620` | `rgba(255,255,255,.62)` |
| `--color-white-a650` | `rgba(255,255,255,.65)` |
| `--color-white-a680` | `rgba(255,255,255,.68)` |
| `--color-white-a700` | `rgba(255,255,255,.7)` |
| `--color-white-a720` | `rgba(255,255,255,.72)` |
| `--color-white-a750` | `rgba(255,255,255,.75)` |
| `--color-white-a780` | `rgba(255,255,255,.78)` |
| `--color-white-a820` | `rgba(255,255,255,.82)` |
| `--color-white-a850` | `rgba(255,255,255,.85)` |
| `--color-white-a900` | `rgba(255,255,255,.9)` |
| `--color-gold-900` | `#3A341C` |
| `--color-yellow-300` | `#FFEB69` |
| `--color-yellow-300-a000` | `rgba(255,235,105,0)` |
| `--color-yellow-300-a180` | `rgba(255,235,105,.18)` |
| `--color-yellow-300-a550` | `rgba(255,235,105,.55)` |
| `--color-yellow-300-a600` | `rgba(255,235,105,.6)` |
| `--color-yellow-300-a700` | `rgba(255,235,105,.7)` |

