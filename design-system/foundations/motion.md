# Motion

## Easing

| Token | Curve | Use |
|---|---|---|
| `--ease-standard` | `cubic-bezier(.16,1,.3,1)` | Default for every transition: fast start, soft settle |
| `--ease-custom-0` | `cubic-bezier(.65,0,.15,1)` | Symmetric in-out for the homepage design-to-code stage |

## Duration

Most UI transitions use `--duration-300`. Larger moves (reveal, accordion, nav indicator) use 500–900ms tokens. The full scale is below.

| Token | Value |
|---|---|
| `--duration-0` | `0s` |
| `--duration-22` | `22ms` |
| `--duration-55` | `55ms` |
| `--duration-60` | `60ms` |
| `--duration-70` | `70ms` |
| `--duration-90` | `.09s` |
| `--duration-120` | `.12s` |
| `--duration-150` | `.15s` |
| `--duration-180` | `.18s` |
| `--duration-200` | `.2s` |
| `--duration-220` | `.22s` |
| `--duration-250` | `.25s` |
| `--duration-300` | `.3s` |
| `--duration-320` | `.32s` |
| `--duration-350` | `.35s` |
| `--duration-370` | `.37s` |
| `--duration-380` | `.38s` |
| `--duration-400` | `.4s` |
| `--duration-440` | `.44s` |
| `--duration-450` | `.45s` |
| `--duration-500` | `.5s` |
| `--duration-550` | `.55s` |
| `--duration-600` | `.6s` |
| `--duration-700` | `.7s` |
| `--duration-750` | `.75s` |
| `--duration-800` | `.8s` |
| `--duration-850` | `.85s` |
| `--duration-900` | `.9s` |
| `--duration-1000` | `1s` |
| `--duration-1100` | `1.1s` |
| `--duration-1200` | `1.2s` |
| `--duration-1400` | `1.4s` |
| `--duration-1600` | `1.6s` |
| `--duration-2400` | `2.4s` |
| `--duration-7000` | `7s` |
| `--duration-38000` | `38s` |
| `--duration-60000` | `60s` |
| `--duration-70000` | `70s` |


## Patterns

| Pattern | Class / script | Behaviour |
|---|---|---|
| Reveal | `.rv`, `.cv`, `.code` → `.in` (`js/site.js`) | Fade and rise once 15% is in view, 8% above the bottom edge (same on every page since 2.0.0) |
| Hero headline | `.hero h1 span i` | Each line slides up from its mask on load |
| Hero slideshow | `#reel` (`js/pages/home.js`) | Crossfade every 5.2s with progress bars; pausable; paused under reduced motion |
| Case cursor | `#cur` | Round cursor follows the pointer over case media (fine pointers only) |
| Count-up | `#cst3 .n3` | Numbers count up once in view |
| Header shrink | `.hdr.sc` | Height `--header-height` → `--header-height-scrolled`, background more opaque |
| Header hide | `.hdr.hide` | Slides up on scroll down, back on scroll up |
| Nav indicator | `.nav .ind` | Pill slides to the hovered or active item |
| CTA parallax | `#ctaimg` | Image drifts with scroll |
| Case cover drift | `js/pages/case-study.js` | Cover image drifts with scroll |
| Toggle | plus/minus buttons | Outline by default, white on row hover, black when open |

## Reduced motion

`base.css` honours `prefers-reduced-motion: reduce`: smooth scrolling is off, animations and transitions are removed, reveals show immediately, the slideshow starts paused and the image swaps and count-ups do not run. Elements that start hidden for an entrance animation must also have a visible reduced-motion state (the hero headline lacked one until 2.0.0). Any new motion must follow the same rules.
