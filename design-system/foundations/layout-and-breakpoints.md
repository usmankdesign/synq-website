# Layout, grid and breakpoints

## Container

`.wrap` centres content at `--layout-max-width` (1560px) with `--layout-gutter` side padding.

## Grid

`.grid` is a 12-column CSS grid with `--space-grid-column-gap`. Sections place content with `grid-column` spans. Below 900px most sections collapse to a single column.

## Fluid range

The site is fluid from 1440px down to 280px (iPhone Fold outer screen). Type, spacing and most sizes use `clamp()` so they scale continuously; media queries handle only layout changes (columns, reflow, hiding).

## Breakpoints

The approved build uses the following `max-width` queries. They are documented as they are, because each one fixes a specific layout in the approved design.

| Breakpoint | Uses | Typical change |
|---|---|---|
| 1340px | 1 | Homepage wide layout adjustments |
| 1200px | 1 | Homepage comparison and process layouts |
| 1100px | 3 (+1 `min-width:1100px`) | Navigation compacts; footer columns |
| 1080px | 2 (+1 `min-width:1081px`) | Hero and services split; mobile nav takes over |
| 1000px | 3 | Case-study side panel; two-column sections |
| 980px | 3 | Two-column sections stack |
| **900px** | **9 (+1 `min-width:901px`)** | **Main tablet break: single-column grid** |
| 760px | 4 | Cards and stats reflow |
| 700px | 5 | Contact form; testimonial layout |
| 640px | 1 | Work filter |
| 620px | 4 | Mobile layouts |
| 600px | 1 | Footer bottom row |
| 560px | 4 | Trust strip; proof card |
| 520px | 4 | Small mobile adjustments |
| 480px | 1 | Buttons go full width |
| 440px | 3 | Small mobile |
| 420px | 4 | Small mobile |
| 360px | 3 | Narrow phones (359px merged into 360px in 2.0.0) |
| 340px | 2 | Fold and narrowest phones |

### Recommended named tiers (for new work)

New components should use only these tiers, which already cover the most used breakpoints:

| Name | Query | Covers |
|---|---|---|
| `wide` | `max-width:1100px` | 1080–1340 |
| `tablet` | `max-width:900px` | 900–1000 |
| `mobile` | `max-width:620px` | 560–760 |
| `small` | `max-width:420px` | 340–480 |

Folding the existing queries into these four tiers is listed as a consolidation candidate. It needs visual approval because some layouts would switch at slightly different widths.
