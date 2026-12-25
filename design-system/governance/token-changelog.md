# Token changelog

Every change to `css/tokens.css` is logged here, newest first.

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
