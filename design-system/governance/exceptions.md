# Known exceptions and consolidation candidates

These are places where the approved design does not follow the system's own rules perfectly. They were **kept on purpose**, because changing them would change pixels. Each needs Usman's approval before it is changed.

## Consolidation candidates (need visual approval)

| # | Item | Today | Proposal | Visual impact |
|---|---|---|---|---|
| C1 | Near-duplicate heading sizes | `--font-size-34-76` (12px + 4vw), `--font-size-34-76-v2` (10px + 4vw), `--font-size-34-80`, `--font-size-36-76` | One `--text-heading-1-size` and one `--text-heading-2-size` | Up to 2px at mid widths on Work, Intro and Contact h1 |
| C2 | Fluid type steps | 71 font-size primitives | About 14 role-based sizes | Small size shifts across pages |
| C3 | Spacing steps | 117 spacing primitives | A fluid scale of about 20 steps | Small spacing shifts |
| C4 | Breakpoints | 18 distinct `max-width` values | Four tiers: 1100, 900, 620, 420 (see layout doc) | Layouts switch at slightly different widths |
| C5 | Radius steps | 15 radius values from 2 to 24px | 6, 10, 14, 18, 26 plus pill and round | Small corner changes |
| C6 | Durations | 32 duration tokens | 150, 300, 500, 800ms | Timing only, no static change |
| C7 | Near-black and near-white greys | `#0d0d0d`, `#111`, `#ddd`, `#e6e6e6`, `#e9e9e9`, `#ececec`, `#eee` | Alpha black/white or Mist | Slight tone shifts in illustrations |

## Rule exceptions kept as built

| Where | Exception | Why it stays |
|---|---|---|
| `layout.css` | `!important` on top padding of `.cmp, .how, .faq` and on margin after eyebrows | Locks the approved section rhythm against older page rules |
| `eyebrow.css` | `!important` on the eyebrow gap | Same lock; the 18px gap was approved explicitly |
| `header.css` | `!important` hiding `.mnav` above 1081px | Guarantees the mobile sheet never shows on desktop |
| `project-card.css` | `!important` on the card link hover | Overrides inline-state styles from the filter |
| `base.css` | `!important` in reduced-motion rule | Standard pattern, intended |
| `pages/home.css` | Homepage illustration styles (`.ui-*`, design-to-code stage) keep many primitives directly | They draw product UI mockups, not site UI; semantic roles would not describe them |
| `pages/*.css` | Page-level refinements of `.btn.wh:hover` | Hover colour depends on the section behind the button |
| Literal values | `repeat(24,6px)` grid tracks, `vertical-align:1px`, `calc(… - 6px)` inside tokens | Structural, not design values |

## Placeholder content

The case study uses placeholders for growth stage ("Series X"), company size ("00 to 00 employees") and the testimonial quote, name and title. They are content, not design exceptions, and are replaced when the client confirms them.
