# Known exceptions and consolidation candidates

Places where the approved design does not follow the system's own rules perfectly. Changes that were small enough were standardised in 2.0.0 (see the QA report). The rest are **kept on purpose**, because changing them would visibly change the approved design. Each needs Usman's approval before it is changed.

## Standardised in 2.0.0

| Item | Change | Visible effect |
|---|---|---|
| `--font-size-13-13p5-v2` → `--font-size-13-13p5` | Same min/max, slope unified | Top bar text up to 0.2px different on phones |
| `--font-size-13-14-v3` → `--font-size-13-14` | Same | Contact meta text, sub-pixel on phones |
| `--font-size-17-20-v2` → `--font-size-17-20` | Same | One homepage label, under 0.5px |
| `--font-size-26-36-v2` → `--font-size-26-36` | Same | Homepage 3px shorter at 1440px |
| `--font-size-30-40-v2` → `--font-size-30-40` | Same | None measurable |
| `--font-size-34-76-v2` → `--font-size-34-76` | Case-study h1 now uses the same heading size as Work | Case-study h1 up to 2px larger at mid widths |
| `--radius-99` → `--radius-pill` | One pill used 99px, the rest 999px | None |
| `max-width:359px` → `360px` | Aligned with the other 360px queries | Only at exactly 360px wide |
| Reduced-motion hero headline | Visible state added | Headline now shows for reduced-motion users (bug fix) |

## Done in 3.0.0
The 2.0.0 candidates C1 to C8 (type, spacing, breakpoints, radius and duration consolidation) were carried out in 3.0.0 within a few pixels of the approved design.

## Still open
| Item | Why not done |
|---|---|
| Space has 77 fluid pairs | Each section keeps its own rhythm; fewer pairs would visibly change section spacing |
| Near-black and near-white greys in homepage mockups (`#0d0d0d`, `#111`, `#ddd`, `#e6e6e6`, `#e9e9e9`, `#ececec`, `#eee`) | They draw product UI inside illustrations, not site UI |
| Stat, quote and avatar patterns (proof card, review cards, case results) | Each has one deliberate layout; they stay page compositions until a second use appears |

## Rule exceptions kept as built

| Where | Exception | Why it stays |
|---|---|---|
| `layout.css` | `!important` on top padding of `.cmp, .how, .faq` and on margins after eyebrows | Locks the approved section rhythm |
| `eyebrow.css` | `!important` on the eyebrow gap | Locks the approved 18px gap |
| `header.css` | `!important` hiding `.mnav` above 1081px | Keeps the mobile sheet off desktop |
| `project-card.css` | `!important` on the card link hover | Overrides filter state styles |
| `base.css` | `!important` in the reduced-motion rule | Standard pattern |
| `pages/home.css` | Hero image pills, slideshow, proof card, comparison table, design-to-code panel and story accordion keep page-level styles | Intentional one-off compositions |
| Literal values | `repeat(24,6px)` grid tracks, `vertical-align:1px`, diagonal stripe patterns | Structural, not design values |

## Placeholder content
The case study uses placeholders for growth stage ("Series X"), company size ("00 to 00 employees") and the testimonial. Several homepage testimonials use placeholder names ("Taylor Doe", "Alex Doe" and similar). These are content, not design exceptions; replace them when real details are confirmed.
