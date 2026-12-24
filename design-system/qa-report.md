# QA report

Date: 25 December 2026 · Design system 1.0.0 · Baseline: commit `ac958d2` (approved prototype)

## Result

**The migrated site is visually and behaviourally identical to the approved site.**

| Check | Tool | Scope | Result |
|---|---|---|---|
| Screenshot determinism | `snap.py` twice on baseline | 25 captures | 0 differing |
| Visual parity after every migration step | `snap.py` + `diff.py` (pixel threshold 8) | 5 pages × 1440, 1024, 768, 390, 320px | **0 of 25 differing** at each of 6 steps |
| Behaviour parity | `functional.py` | 44 checks: header states, mobile nav, reveal, nav indicator and scroll spy, FAQ, services rows and footer deep links, work filter, contact form steps and validation, case-study TOC, clocks, console errors | **0 mismatches**, no console errors |
| Hover and focus parity | `states.py` | 574 interactive states (hover and Tab focus), computed styles compared | **0 mismatches** |
| Token coverage | grep audit | all CSS outside `tokens.css` | No literal colours; remaining literal numbers are structural only (see exceptions) |
| Dead CSS | `css_usage.py` | all CSS | 460 rules removed; none reintroduced |

Screenshots are full page with a frozen clock (24 Dec 2026, Asia/Karachi), reduced motion, network blocked except local files, animations disabled and reveals forced visible, so any difference is a real rendering difference.

## Size

| | Before | After |
|---|---|---|
| CSS | 194,689 bytes inline, repeated per page, 2,414 rule blocks | 119,362 bytes in 17 cacheable files, about 1,040 rule blocks |
| Tokens | none | 522 (468 primitive, 30 semantic, 24 component) |
| Inline JS | 5 pages of inline scripts | 0 (JSON-LD only) |

## Not covered

- Real cal.com embed rendering (network blocked in tests; the embed script and container are unchanged).
- Form submission (`ENDPOINT` is empty, as in the approved prototype).
- Browsers other than Chromium. The CSS uses no new features compared with the baseline, so cross-browser behaviour is unchanged.
