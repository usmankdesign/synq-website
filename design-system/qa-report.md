# QA report

Date: 25 December 2026 · Design system 2.0.0 · Baseline: commit `9197e5c` (restored approved website)

## Result

**Every migration step matched the approved website pixel for pixel. The final standardisation step changes nine captures by small, intended amounts.**

| Check | Tool | Scope | Result |
|---|---|---|---|
| Capture determinism | `snap.py` twice on the baseline | 25 captures | 0 differing |
| Visual parity, steps 2–7 | `snap.py` + `diff.py` | 5 pages × 1440, 1024, 768, 390, 320px | **0 of 25 differing** at every step |
| Behaviour parity | `functional.py` | 44 checks: header states, mobile nav, reveal, nav indicator and scroll spy, FAQ, service rows and footer deep links, Work filter, contact steps and validation, case-study contents, clocks, console errors | **0 mismatches** |
| Homepage interactions | ad-hoc script | Slideshow bars, slide change, captions, pause; testimonial accordion; process cards; count-up stats | **Identical** to the baseline, no errors |
| Hover and focus | `states.py` | 589 hover and Tab-focus states, computed styles compared | **0 mismatches** |
| Token coverage | literal-value audit | All CSS outside `tokens.css` | No literal colours or sizes; structural literals only |

## Intended changes from standardisation (step 8)

| Capture | Change |
|---|---|
| All pages at 390px | Top bar text sub-pixel smaller (`13-13p5` slope unified) |
| Contact at 390px | Meta text sub-pixel change |
| Home at 1440px | Page 3px shorter (`26-36` slope unified) |
| Case study at 1440, 1024, 768px | h1 up to 2px larger; page 8px taller (`34-76` slope unified with Work) |

Nothing else differs. The reduced-motion headline fix does not show in these captures because they run with motion on; with reduced motion the headline is now visible, where before it was hidden.

## How the captures work
Full-page screenshots in Chromium with the clock frozen at 24 December 2026 15:00 UTC (Asia/Karachi), timers and the slideshow stopped, every entrance animation shown at its end state, transitions off, reveals forced visible and all network requests other than local files blocked. Any difference is a real rendering difference.

## Size

| | Before | After |
|---|---|---|
| CSS | 177,507 bytes inline, repeated per page, 2,183 rule blocks | 129,054 bytes in 18 cacheable files, 1,110 rule blocks |
| Tokens | 14 ad-hoc variables | 557 (502 primitive, 31 semantic, 24 component) |
| Inline JS | inline on all five pages | none (JSON-LD only) |

## Not covered
- The live cal.com embed (network blocked in tests; markup and script unchanged).
- Form submission (`ENDPOINT` is empty, as in the approved site).
- Browsers other than Chromium. No new CSS features were introduced.
