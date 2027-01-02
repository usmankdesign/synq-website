# Token changelog

Every change to `css/tokens.css` is logged here, newest first.

## 11.0.0
**Changed, primitive:** the accent scale is orange: `--color-yellow-1` to `-12` and their alpha twins became `--color-orange-*` with new values (9 Signal Orange `#F55C35`, 12 Dark Ember `#4A1B0E`). All twelve steps now go from light to dark.
**Added:** `--color-butter`, `--color-butter-light` (butter was yellow-6), `--color-accent-butter-soft`. **Renamed:** `--agent-yellow*` to `--agent-mark*`, the tone `is-yellow` to `is-brand`.
**Removed:** `--color-flame`, `--color-flame-light`, `--color-accent-flame`, `--color-accent-flame-soft`, `--color-gold-black`, `--color-surface-gold-black`, and the stylesheet `accent-flame.css`: the trial became the rule.

## 10.0.0
**Removed, primitive:** `--color-orange-*`, `--color-blue-*`, `--color-pink-*` and their alpha twins (72). **Removed, semantic:** `--color-accent-orange*`, `--color-accent-blue*`, `--color-accent-pink*` (15). Use instead: orange to peach, blue to sky (or mint for passed and added), pink to rose (or lavender for strategy), `-strong` to `--color-text-primary`, `-line` to the color itself, `-faint` to `-soft`.
**Added, primitive:** `--color-peach`, `-rose`, `-lavender`, `-sky`, `-mint`, each with `-light`; `--color-deep-<name>-from`, `-to`, `-turn` for gold, violet, cobalt, ember, forest and midnight; `--color-gold-black`. **Added, semantic:** `--color-accent-<soft color>` and `-soft`, `--color-accent-butter`, `--effect-deep-<name>`, `--effect-soft-flow`, `--color-surface-subtle`, `--color-surface-gold-black`.
**Changed, primitive:** the gray scale takes the palette's neutrals. Mist moves from step 2 to step 3, step 2 is `#FAFAFA`, step 12 is `#141414`; roles point at the step with the same job. `--color-yellow-4`, `-6` and `-10`.

## 9.56.0
**Added, semantic:** `--effect-mask-edge-fade-bottom`: an example window that fades out at the bottom of its stage.

## 9.47.0
**Added, component:** `--deck-slide-scrim` (black at 50%): the overlay between a photo and the white line of an example slide.

## 9.46.0
**Added, semantic:** `--color-surface-glow`, `--ring-note`, `--grid-split-2-3`, `--grid-split-3-2`, `--grid-split-5-7`, `--grid-split-3-2-1`. **Added, component:** `--visual-*` (7), `--auto-tabs-hold`, `--value-tabs-*` (7), `--compare-table-*` (6). **Changed, component:** `--step-tabs-gap`, `--step-tabs-inset`, `--step-tabs-top` (more room). **Removed, component:** `--keep-list-*` (8), `--decision-table-*` (8).

## 9.45.0
- Added `--stat-list-strip-bg`, `--stat-list-strip-padding`, `--stat-list-strip-value-size`: the framed strip of facts.
- Added `--page-header-facts-gap`: from the introduction of a page header to its facts.
- Added `--check-mark-raised-bg`, `--check-mark-raised-color`: the check mark on a gray surface.

## 9.44.0
**Added, semantic:** `--ring-accent` (yellow-6). **Added, component:** `--offer-*`, `--tab-switch-*`, `--team-plan-*` (2), `--agent-*`, `--icon-tile-solid-bg`, `--icon-tile-solid-color`. **Changed, component:** `--check-mark-icon-size` (8 to 12px), `--check-mark-bg` and `--check-mark-color` (now light yellow with a dark gold check).

## 9.42.0
**Added, semantic:** `--color-surface-muted-strong` (gray-5, a header bar on a Mist table). **Added, component:** `--check-list-*` (4), `--check-mark-*` (4), `--plan-text-width`, `--plan-text-width-two`, `--step-tabs-top`, `--decision-table-head-bg`, `--decision-table-head-padding-y`, `--decision-table-padding-x`, `--decision-table-padding-y`. **Changed, component:** `--decision-table-row-hover`. **Removed, component:** `--decision-table-inset`, `--decision-table-padding`, `--decision-table-row-radius`.

## 9.41.0
**Added, component:** `--collage-*` (11), `--sync-wave-*` (11), `--location-*` (14), `--face-wall-*` (11), `--point-list-*` (3), `--team-list-*` (12), `--quote-card-logo-height-max`. **Removed, component:** `--sync-track-*` (20).

## 9.40.0
**Added, semantic:** `--effect-mask-edge-fade-y`. **Added, component:** `--quote-card-*` (9), `--review-columns-*` (4).

## 9.39.0
**Added, primitive:** the `orange`, `blue` and `pink` scales, 12 steps each with an alpha twin. **Added, semantic:** `--color-accent-faint`; `--color-accent-{orange,blue,pink}` with `-faint`, `-soft`, `-line` and `-strong`. **Changed, semantic:** `--color-accent-soft` yellow-a6 to yellow-6. **Added, component:** `--schedule-*`, `--plan-*`, `--link-card-*`, `--result-card-*`, `--step-tabs-*`, `--keep-list-*`, `--decision-table-*`, tones of `--icon-tile-*`. **Changed, component:** `--badge-bg` uses `--color-accent-soft`.

## 9.38.1
**Added, component:** `--comparison-label-width-compact` (120), `--comparison-column-width-compact` (136). **Changed, component:** `--comparison-columns-compact` uses them.

## 9.37.1
**Added, component:** `--client-logo-radius` (8).

## 9.37.0
**Added, component:** `--clutch-stars-height`, `--clutch-stars-height-sm`, `--icon-tile-raised-bg`.

## 9.36.0
**Added, component:** `--review-card-panel-avatar-size`, `--review-card-panel-avatar-radius`, `--review-card-panel-name-size`. **Changed, component:** `--client-logo-gap` 8 to 4. **Removed, component:** `--client-logo-icon-size` (the icon file carries its own margin).

## 9.35.0
**Added, semantic:** `--effect-hatch-step` (one repeat of the hatch, for moving it). **Added, component:** `--client-logo-size`, `--client-logo-icon-size`, `--client-logo-gap`, `--stat-card-*` (4). **Removed, component:** `--client-logo-height`, `--client-logo-height-stacked`.

## 9.34.0
**Added, semantic:** `--space-content-gap-lg` (section head to content without a panel or cards). **Added, component:** `--art-step-scale`, `--section-space-continue`.

## 9.33.0
**Added, component:** `--art-lift`.

## 9.32.0
**Added, component:** `--link-row-*` (3), `--process-step-min-height`, `--process-step-bar-current`, `--art-faint`, `--art-halo`, `--art-stroke-pulse`, `--art-text-muted`. **Changed, component:** `--process-step-name-size` heading-3 to heading-4, `--statement-size` heading-4 to heading-5, `--process-step-bar-height` 4 to 2px, `--layer-padding` 24 to 20px, `--art-side`, `--art-stroke-glow`, `--art-text-size` body to caption, `--art-text-size-lg` heading-6 to heading-4. **Removed, component:** `--art-beam`, `--art-glass`, `--art-ink-line`, `--art-lift`, `--art-lit-side`, `--process-step-bar-done`.

## 9.30.0
**Added, component:** `--art-*`, `--process-step-*`, `--statement-*`, `--layer-*`.

## 9.28.0
**Added, component:** `--booking-inset`, `--booking-width`.

## 9.27.0
**Removed, component:** `--service-syncs-link-color`, `--qa-link-color`. **Removed, primitive:** `--underline-offset-4`. Text links use `--color-link` and `--color-link-hover` only.

## 9.26.0
**Added, component:** `--icon-tile-*` (11), `--motion-clip-*` (8). **Removed, component:** `--service-dot-*` (4).

## 9.24.0
**Changed, component:** `--card-media-inset` 8 to 16px; `--card-radius-inset` is `--radius-control` (16px, the same value as before) instead of a calculation from the inset. **Added, component:** `--client-logo-height`, `--client-logo-height-stacked`, `--tag-icon-color`, `--hero-scrim`.

## 9.23.0
**Added, component:** `--card-media-inset` (space around a picture inside a card). **Renamed:** `--stack-gap` to `--stack-gap-md`, `--cluster-gap` to `--cluster-gap-md` (the plain names are now set by `.stack` and `.cluster` themselves, so nested ones do not inherit). **Removed:** `--card-radius-inner` (use `--card-radius-inset`). **Changed:** `--review-strip-gap` follows `--space-card-gap`.

## 9.22.0
**Added, semantic:** `--space-row-gap` (between full-width rows of cards), `--ring-control-inverse` (the light border on black). **Added, component:** `--tag-ring`, `--tag-icon-size`, `--badge-ring`, `--review-card-quote-lines`, `--team-reel-inset`. **Changed, component:** `--review-card-quote-size` is body (was lead). **Removed, component:** `--team-reel-duration`.

## 9.21.0
**Removed, component:** `--service-wide-*` (6): the homepage services are back in their own layout.

## 9.20.0
**Added, component:** `--service-wide-image-height`, `--service-wide-name-size`, `--service-wide-name-line-height`, `--service-wide-name-letter-spacing`, `--service-wide-number-width`, `--service-wide-number-width-compact`: the wide service list on the homepage.

## 9.16.0 · 2026-12-27

**Closed scales:** `--space-*`, `--size-*`, `--radius-*`, `--shadow-*`, `--duration-*`, `--opacity-*`, `--line-height-*`, `--letter-spacing-*` hold only the steps listed in `tools/lint_tokens.py`. **Removed:** `--offset-*` (use space), `--shadow-elevation-*` and `--shadow-ring-*` (use `--elevation-*` and `--ring-*`), `--radius-card`, `--measure-2xl`, `--container-md`, and every off-scale step. **Added, semantic:** `--space-heading-gap`, `--space-title-gap`, `--space-content-gap`, `--space-card-gap`, `--ring-*` (12), `--motion-stagger*`, `--motion-loop-*`, `--motion-instant`, `--motion-none`. **Changed:** `--measure-*` in steps of 8ch, `--measure-title-*` in steps of 4ch; all fluid tokens run on a straight line from 320 to 1440px. Old steps moved to the nearest new one.

## 9.15.0 · 2026-12-27

**Changed, primitive:** `--font-size-*` is a designed scale of 10 steps (was 36 collected from the pages): 1 to 3 are text in 2px steps, 4 to 10 are headings on a 4px grid. **Added, semantic:** `--text-heading-6-*`. **Changed, semantic:** every `--text-*` role points at one step; heading sizes snap to 4px in `css/components/typography.css`. **Removed:** `--font-size-11` to `-35`, `--font-size-body`, and the roles `display-xl`, `display-sm`, `heading-1-compact`, `heading-1-wide`, `body-lg`, `body-sm`, `label`, `micro`, `button`. Component size tokens point at roles only.

## 9.11.0 · 2026-12-27

**Added, component:** `--avatar-*` (10), `--line-list-*` (4). **Removed:** `--review-card-photo-size`.

## 9.9.0 · 2026-12-27

**Added, semantic:** `--grid-cols-1`. **Added, component:** `--sync-track-*` (24), `--stat-list-*` (10). **Removed:** `--photo-scatter-*`, `--team-list-*`.

## 9.8.0 · 2026-12-27

**Added, component:** `--photo-scatter-*` (26, including six slot positions and tilts), `--row-list-*` (6), `--team-list-*` (6).

## 9.7.0 · 2026-12-26

**Changed, component:** `--service-name-size`, `--service-name-line-height` and `--service-name-letter-spacing` now alias `text-heading-5` (was `text-heading-4`).

**Added, component:** `--team-reel-gap`, `--team-reel-duration`, `--team-card-width`, `--team-card-radius`, `--team-card-name-size`, `--team-card-meta-size` (the homepage values).

## 9.6.0 · 2026-12-26

**Added, component:** `--review-strip-*` (10) and `--review-card-*` (5), carrying the homepage values exactly.

## 9.5.0 · 2026-12-26

**Service tokens reworked for the showcase:** added `--service-showcase-columns`, `--service-list-bg`, `--service-list-radius`, `--service-padding-x`, `--service-trigger-gap`, `--service-number-color`, `--service-number-size`, `--service-number-width`, `--service-stage-height`, `--service-stage-radius`, `--service-image-height`, `--service-image-radius`, `--service-label-gap`, `--service-toggle-hover-bg`. Removed the row-layout tokens (`--service-columns`, `--service-gap`, `--service-list-border`, `--service-focus-radius`, `--service-media-*`, `--service-row-gap`, `--service-toggle-clearance`). `--service-name-*` now follows `text-heading-4` (9.7.0: `text-heading-5`).

## 9.4.0 · 2026-12-26

**Service tokens reworked for the expandable row:** added `--service-gap`, `--service-list-border`, `--service-focus-radius`, `--service-media-columns`, `--service-media-rows`, `--service-media-gap`, `--service-media-height`, `--service-media-height-compact`, `--service-media-radius`, `--service-toggle-clearance`; removed `--service-column-gap`. Values changed: `--service-columns` (`--grid-split-6-5-1`), `--service-name-size` (`--font-size-23`, as the homepage), `--service-padding-y`, `--service-row-gap`, `--service-space`, `--service-summary-size`, `--service-summary-width`. Composition: `.section--muted` uses `--color-surface-muted`.

## 9.3.0 · 2026-12-26

**Added, component:** `--service-syncs-link-color`.

## 9.2.0 · 2026-12-26

**Added, component:** `--contact-card-*` (22 tokens: avatar, LinkedIn badge, title, text and actions) and `--service-*` (25 tokens: columns, row spacing, name, summary, deliverables, dots, meta, border). All alias existing semantic and primitive tokens; no new primitives.

## 8.0.0 · 2026-12-26

**Colour primitives replaced by 12-step scales** (`tools/color_scales.py`): `--color-gray-1`...`12`, `--color-gray-a1`...`a12`, `--color-yellow-1`...`12`, `--color-yellow-a1`...`a12`, `--color-red-1`...`12`, `--color-red-a1`...`a12`, `--color-black-a1`...`a12`, `--color-white-a1`...`a12`.

**Mapping:** `mist`→`gray-2`, `gray-925`→`gray-4`, `gray-050`→`black-a12`; `ink-975`→`gray-a2`, `ink-950`→`gray-a3`, `ink-900`→`gray-a6`, `ink-800`→`gray-a7`, `ink-750`→`gray-a8`, `ink-450`→`gray-a10`, `ink-350`→`gray-a11` (in shadows and scrims: the nearest `black-a` overlay); `chalk-075`→`white-a2`, `chalk-150`→`white-a3`, `chalk-400`→`white-a6`, `chalk-550`→`white-a7`, `chalk-750`→`white-a9`, `glass-80`→`white-a10`, `glass-90`→`white-a11`; `yellow-300`→`yellow-9`, `gold-900`→`yellow-12`, `yellow-a20`→`yellow-a3`, `yellow-a60`→`yellow-a6`, `yellow-a70`→`yellow-a7`; `red-600`→`red-11`.

**Lint:** the scale rules replace the tone-grid rule. **Prune:** scale steps are kept whether used or not; a scale is always complete.

## 7.0.0 · 2026-12-26

**Renamed to the tone grid** (`tools/tone_grid.py`), value nudged to the tone it names: black `a030`→`ink-975`, `a060`→`ink-950`, `a120`→`ink-900`, `a200`→`ink-800`, `a300`→`ink-750`, `a550`→`ink-450`, `a700`→`ink-350`, `a900`→`ink-100`; white `a080`→`chalk-075`, `a150`→`chalk-150`, `a350`→`chalk-400`, `a500`→`chalk-550`, `a700`→`chalk-750`, `a800`→`glass-80`, `a900`→`glass-90`; `gray-50`→`mist`, `gray-100`→`gray-925` (`#e9e9e9`), `gray-950`→`gray-050`; yellow `300-a200`→`yellow-a20`, `a550`→`yellow-a60`, `a700`→`yellow-a70`.

**Added, semantic (composition):** `--stack-gap`, `-sm`, `-lg`, `-xl`, `--cluster-gap`, `-lg`, `--row-gap`, `--grid-auto-min`, `--grid-auto-gap`, `--switcher-threshold`, `--switcher-gap`, `--flow-space`, `--section-space`, `-compact`. **Component:** `--page-header-actions-gap`.

**Lint:** the tone-grid rule replaces the palette spacing rule.

## 6.0.0 · 2026-12-25

**Colour curated** (`tools/curate_color.py`): 40 colour primitives to 26, 49 roles to 44.

**Removed, primitive:** `--color-black-a000`, `-a025`, `-a050`, `-a100`, `-a150`, `-a250`, `-a450`, `-a500`, `-a600`; `--color-white-a200`, `-a400`, `-a600`; `--color-yellow-300-a000`, `-a600`; `--color-gray-200`, `--color-gray-975`. **Added:** `--color-black-a030`, `--color-black-a060`. **Changed:** `--color-gray-100` to `#ebebeb`.

**Removed, semantic:** `--color-ornament-subtle` (use `--color-ornament`), `--color-surface-glass-strong` (use `--color-surface-glass`), `--color-surface-code` (use `--color-surface-media`), `--color-border-inverse-subtle` (use `--color-border-inverse-default`), `--color-surface-overlay` (unused).

**Lint:** a new palette spacing rule fails on near-duplicate tints or greys.

## 5.0.0 · 2026-12-25

**Changed:** `--color-text-tertiary` to `--color-black-a550` (was `-a450`); `--color-text-inverse-tertiary` to `--color-white-a500` (was `-a450`). Fluid space pairs 54 to 42 (`tools/curate_space.py`): `6-8`, `8-10`, `10-12`, `12-14`, `12-20`, `14-16`, `16-20`, `16-28`, `16-36`, `20-44`, `36-48`, `36-56`, `44-72`, `44-80` merged (`8-10` and `16-20` stay for the project card).

**Added, semantic:** `--opacity-disabled`, `--color-surface-disabled`, `--motion-spin`, `--motion-ease-linear`. **Component:** `--button-spinner-size`, `--button-spinner-color`, `--field-hint-color`, `--field-success-color`, `--field-disabled-bg`.

## 4.0.0 · 2026-12-25

**Changed:** transparency primitives curated onto one scale (57 to 40 tokens; renames such as `--color-black-a140` to `-a150`, `-a680` to `-a700`). See `tools/curate_alpha.py`.

**Added, semantic:** colour roles `--color-icon-primary`, `--color-surface-placeholder`, `-media`, `-code`, `-glass`, `-glass-strong`, `-hover-subtle`, `-translucent-hover`, `--color-text-code-string`, `--color-border-inverse-strong`, `--color-ornament-subtle`, `-ornament`, `-strong`, `-separator`, `-inverse`, `--color-mask-opaque`; effects `--effect-mask-edge-fade`, `-sm`, `--effect-scrim-bottom-sm`, `--effect-scrim-bottom`, `-lg`, `--effect-hatch`, `--effect-blur-glass`; layout `--measure-title-xs` to `-lg`, `--measure-xs` to `-2xl`, `--container-sm`, `-md`, `-lg`, `--grid-columns`, `--grid-cols-2` to `-4`, `--grid-split-7-4`, `-4-7`, `-3-8`, `-5-6`, `-6-5-1`, `-2-1`; motion `--motion-distance-nudge`, `-sm`, `-md`, `-lg`.

**Added, component:** `--page-header-*` (10), `--inline-media-*` (9), `--comparison-columns`, `-compact`, `--dots-columns`, `-md`, `-sm`, `--cta-image-mask`, `--cta-scrim`, `--cta-min-height`, `--hero-title-descender`, `--hero-side-padding-bottom`, `--quote-mark-height`, `--footer-legal-size`, `--footer-location-columns`.

**Added, primitive:** `--offset-1`, `--space-relative-sm`, `--size-128-170`, `--size-300-capped`.

**Restored:** `--elevation-*`, `--focus-ring-offset`, `--motion-ease-in-out`, `--radius-control`, `--radius-surface` (removed in 3.0.0 by the unused-token prune; the prune now keeps every semantic and component token).

**Visual impact:** see `governance/exceptions.md`, "Standardised in 4.0.0". Page heights within 0.16% of 3.0.0.

## 3.0.0 · 2026-12-25

**Changed:** the inventory of raw values became curated scales. Font sizes: 70 values to a 35-step ramp `--font-size-1` ... `-35` plus `--font-size-body`. Space: snapped to a 4px grid, fluid pairs named by both ends. Sizes, offsets, radius (`2, 4, 8, 12, 14, 16, 18, 24`, card, pill, round), line heights (9), tracking (7), durations (UI steps 100 to 1600ms; staggers and loops kept exact).

**Added:** 91 semantic roles and 37 component tokens (tag, badge, toggle, accordion, card, section head).

**Visual impact:** small. Values moved by at most a few pixels; page heights changed by 0.1 to 1.9%. Before and after screenshots are in the QA report.

## 2.0.0 · 2026-12-25

Rebuilt from the restored approved website (the 1.0.0 tokens described the superseded 24 December homepage).

**Layers:** 502 primitive, 31 semantic, 24 component tokens.

**Semantic typography roles (changed from 1.0.0)**
- `--text-display-size` → `--font-size-40-116` (approved hero headline)
- `--text-heading-1-size` → `--font-size-42-76` (Intro)
- `--text-heading-1-wide-size` → `--font-size-42-80` (Contact)
- `--text-heading-1-compact-size` → `--font-size-34-76` (new: Work, and Intro and Contact below 900px)

**Merged (minor visual change, see QA report)**
`--font-size-13-13p5-v2`, `--font-size-13-14-v3`, `--font-size-17-20-v2`, `--font-size-26-36-v2`, `--font-size-30-40-v2`, `--font-size-34-76-v2` into their base tokens; `--radius-99` into `--radius-pill`.

**Added**
`--card-radius-inner`, `--card-radius-inset` (nested corners).

**Removed**
All tokens with no references, and the legacy aliases (`--ink`, `--mist`, `--yellow` and others).

## 1.0.0 · 2026-12-25 (superseded)
Built on the 24 December homepage redesign by mistake. See tag `superseded-dec24-homepage`.
