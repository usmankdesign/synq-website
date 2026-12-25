# Typography
One family, Geist, at three weights. Hierarchy comes from size and tracking, not weight: headlines are regular (400), tight (-0.06em) and set at a line height of 1. Sentence case everywhere; eyebrows are plain text, never all caps.

## Family and weights
| Token | Value |
|---|---|
| `--font-family-sans` | `"Geist",ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif` |
| `--font-weight-light` | `300` |
| `--font-weight-medium` | `500` |
| `--font-weight-regular` | `400` |

## Text styles (roles)
Use a role, not a ramp step. Each role is four tokens (`--text-<role>-size`, `-line-height`, `-letter-spacing`, `-weight`) and a class `.text-<role>`. Sizes are fluid: the first value at 390px, the second from 1440px.

| Class | Size | Line height | Tracking | Weight | Use |
|---|---|---|---|---|---|
| `.text-display-xl` | 46 to 140px | 0.92 | -0.06em | 400 | Wordmark-scale line, one per page at most |
| `.text-display` | 40 to 116px | 0.92 | -0.06em | 400 | Homepage hero |
| `.text-display-sm` | 52 to 104px | 0.96 | -0.06em | 400 | Big statements on black |
| `.text-heading-1` | 42 to 76px | 1 | -0.05em | 400 | Inner page h1 (`-compact` Work and Intro, `-wide` Contact) |
| `.text-heading-2` | 36 to 68px | 1 | -0.05em | 400 | Section headings (`.section-title`); a `<span>` sets the grey second line |
| `.text-heading-3` | 36 to 52px | 1 | -0.04em | 400 | Sub-sections, statement copy |
| `.text-heading-4` | 26 to 36px | 1.1 | -0.03em | 400 | Card and block titles |
| `.text-heading-5` | 20 to 26px | 1.1 | -0.03em | 400 | Small card titles |
| `.text-lead` | 17 to 20px | 1.45 | -0.02em | 400 | Ledes, FAQ questions |
| `.text-body-lg` | 17 to 19px | 1.55 | -0.01em | 400 | Long-form reading |
| `.text-body` | 17px | 1.55 | -0.01em | 400 | Default text |
| `.text-body-sm` | 14 to 16px | 1.45 | -0.01em | 400 | Card descriptions |
| `.text-label` | 13 to 15px | 1.35 | -0.01em | 400 | Eyebrows, navigation, form labels |
| `.text-caption` | 13 to 15px | 1.35 | -0.01em | 400 | Meta lines |
| `.text-micro` | 13 to 13.5px | 1.35 | 0 | 400 | Tags, badges |

Variants of a role keep its line height and tracking and change only the size: `--text-heading-1-compact-size`, `--text-heading-1-wide-size`.

## Type ramp
36 fluid steps, clustered from the 70 sizes the approved site used. Roles point at these; pages should not.

| Token | At 390px | From 1440px | CSS |
|---|---|---|---|
| `--font-size-1` | 13px | 13.5px | `clamp(13px,12.83px + 0.046vw,13.5px)` |
| `--font-size-2` | 13px | 15px | `clamp(13px,12.33px + 0.185vw,15px)` |
| `--font-size-3` | 14px | 16px | `clamp(14px,13.33px + 0.185vw,16px)` |
| `--font-size-4` | 15px | 17px | `clamp(15px,14.33px + 0.185vw,17px)` |
| `--font-size-5` | 15px | 18px | `clamp(15px,14.00px + 0.278vw,18px)` |
| `--font-size-6` | 17px | 19px | `clamp(17px,1.3vw,19px)` |
| `--font-size-7` | 17px | 20px | `clamp(17px,1.35vw,20px)` |
| `--font-size-8` | 19px | 22px | `clamp(19px,1.5vw,22px)` |
| `--font-size-9` | 20px | 26px | `clamp(20px,1.7vw,26px)` |
| `--font-size-10` | 22px | 28px | `clamp(22px,1.9vw,28px)` |
| `--font-size-11` | 24px | 30px | `clamp(24px,2vw,30px)` |
| `--font-size-12` | 26px | 36px | `clamp(26px,2.3vw,36px)` |
| `--font-size-13` | 30.5px | 34px | `clamp(30.5px,27.55px + 0.921vw,34px)` |
| `--font-size-14` | 28px | 40px | `clamp(28px,2.6vw,40px)` |
| `--font-size-15` | 30px | 40px | `clamp(30px,8.4vw,40px)` |
| `--font-size-16` | 28px | 48px | `clamp(28px,calc(12px + 2vw),48px)` |
| `--font-size-17` | 28px | 48px | `clamp(28px,calc(10px + 2.4vw),48px)` |
| `--font-size-18` | 36px | 52px | `clamp(36px,3.4vw,52px)` |
| `--font-size-19` | 30px | 56px | `clamp(30px,calc(10px + 2.8vw),56px)` |
| `--font-size-20` | 34px | 64px | `clamp(34px,calc(16px + 2.6vw),64px)` |
| `--font-size-21` | 30px | 66px | `clamp(30px,calc(12px + 3vw),66px)` |
| `--font-size-22` | 40px | 60px | `clamp(40px,3.9vw,60px)` |
| `--font-size-23` | 34px | 72px | `clamp(34px,4vw,72px)` |
| `--font-size-24` | 44px | 64px | `clamp(44px,4.2vw,64px)` |
| `--font-size-25` | 36px | 68px | `clamp(36px,calc(12px + 3.4vw),68px)` |
| `--font-size-26` | 44px | 68px | `clamp(44px,4.4vw,68px)` |
| `--font-size-27` | 44px | 84px | `clamp(44px,calc(10px + 4vw),84px)` |
| `--font-size-28` | 34px | 76px | `clamp(34px,calc(12px + 4vw),76px)` |
| `--font-size-29` | 42px | 76px | `clamp(42px,calc(12px + 4vw),76px)` |
| `--font-size-30` | 56px | 80px | `clamp(56px,5vw,80px)` |
| `--font-size-31` | 38px | 96px | `clamp(38px,calc(12px + 4.2vw),96px)` |
| `--font-size-32` | 52px | 88px | `clamp(52px,5.4vw,88px)` |
| `--font-size-33` | 52px | 104px | `clamp(52px,calc(14px + 5vw),104px)` |
| `--font-size-34` | 40px | 116px | `clamp(40px,calc(12px + 5.2vw),116px)` |
| `--font-size-35` | 46px | 140px | `clamp(46px,calc(14px + 6vw),140px)` |
| `--font-size-body` | 17pxpx | 17pxpx | `17px` |

## Line height and tracking
Line heights: `--line-height-0p6` 0.6, `--line-height-0p92` 0.92, `--line-height-0p96` 0.96, `--line-height-1` 1, `--line-height-1p1` 1.1, `--line-height-1p2` 1.2, `--line-height-1p35` 1.35, `--line-height-1p45` 1.45, `--line-height-1p55` 1.55.

Tracking: `--letter-spacing-n0p06` -0.06em, `--letter-spacing-n0p05` -0.05em, `--letter-spacing-n0p04` -0.04em, `--letter-spacing-n0p03` -0.03em, `--letter-spacing-n0p02` -0.02em, `--letter-spacing-n0p01` -0.01em, `--letter-spacing-0` 0.

## Text measures
Line length is a token too, so copy wraps the same way on every page. Titles: `--measure-title-*`. Body: `--measure-*`.

| Token | Value | Typical use |
|---|---|---|
| `--measure-title-xs` | 11ch | Contact h1 |
| `--measure-title-sm` | 15ch | Case study and Intro h1, block headings |
| `--measure-title-md` | 18ch | Work h1 |
| `--measure-title-lg` | 22ch | Card and section headings |
| `--measure-xs` | 30ch | Short captions, addresses |
| `--measure-sm` | 36ch | Ledes, quotes, short card copy |
| `--measure-md` | 40ch | Lead paragraphs |
| `--measure-lg` | 46ch | Card descriptions, page ledes |
| `--measure-xl` | 52ch | Centred section ledes |
| `--measure-2xl` | 62ch | Long-form paragraphs, FAQ answers |

## Rules
- No all-caps labels and no letter-spaced eyebrows.
- No arrows appended to button or link labels.
- A headline's second line can be grey: wrap it in `<span>` inside `.section-title` or a heading role.
- Body text is never below 13px (`--font-size-1`).

---
Generated by `tools/foundation_docs.py` from `css/tokens.css`. Edit the guidance in that script; values come from the tokens.
