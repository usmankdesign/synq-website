# QA report

Date: 25 December 2026 · Design system 3.0.0 · Reference: the approved website (commit `9197e5c`)

## Result

The whole site now runs on the unified system and stays within a few pixels of the approved design. Behaviour is unchanged.

| Check | Scope | Result |
|---|---|---|
| Capture determinism | 25 captures run twice | 0 differing |
| Page height against the approved site | 5 pages × 1440, 1024, 768, 390, 320px | changes of 0.0 to 1.9% (largest: Contact at 320px, 102px shorter) |
| Visual review | side-by-side screenshots of every page at 1440 and 390px | layout, imagery, copy, colours and hierarchy unchanged; type and spacing differ by a few pixels |
| Intermediate widths | 1280, 1100, 860, 700, 560, 430px | within 2.1%; at 1100px Work and the case study now show the desktop project grid (the 1080 tier) |
| Behaviour | 44 checks: header states, mobile nav, reveal, nav indicator and scroll spy, FAQ, service rows and deep links, Work filter, contact steps and validation, case-study contents, clocks, console errors | 0 mismatches |
| Homepage interactions | slideshow, captions and pause, testimonial accordion, process cards, count-up stats | identical, no errors |
| Contact errors | invalid fields show their message | pass |

## What moved, and why

| Change | Effect |
|---|---|
| 70 font sizes onto a 35-step ramp | text at most about 2px different; display headings up to 4.5% |
| Spacing onto the 4px grid | gaps and paddings at most 4px different (8px on two large section paddings) |
| Breakpoints onto 9 tiers | layouts switch at slightly different widths between the tested widths |
| Tags, toggles, links, cards, section heads on shared components | small size unifications (for example story chips 32 to 30px, results card padding 20 to 24px on phones, FAQ heading left-aligned on phones now centred like desktop) |
| Privacy link | now the standard link colour, hover Dark Gold |

## Size

CSS: 130.9 KB in 23 cacheable files (approved site: 177.5 KB inline per page). Tokens: 535 (345 primitive, 129 semantic, 61 component).

## Not covered
The live cal.com embed (network blocked in tests), form submission (no endpoint yet) and browsers other than Chromium.
