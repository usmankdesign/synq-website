# Typography

## Family

Geist (Google Fonts), weights 300, 400 and 500, through `--font-family-sans`. One family carries every role. There is no bold above 500.

| Weight | Token | Use |
|---|---|---|
| 300 | `--font-weight-light` | Large display figures |
| 400 | `--font-weight-regular` | Body, headings (headings rely on size and tight tracking, not weight) |
| 500 | `--font-weight-medium` | Buttons, labels, emphasis |

## Type roles

| Role | Token | Size (320 → 1440px) | Where |
|---|---|---|---|
| Display | `--text-display-size` | 40 → 116px | Homepage hero (with inline image pills) |
| Heading 1 | `--text-heading-1-size` | 42 → 76px | Intro |
| Heading 1 wide | `--text-heading-1-wide-size` | 42 → 80px | Contact |
| Heading 1 compact | `--text-heading-1-compact-size` | 34 → 76px | Work; Intro and Contact below 900px |
| Heading 2 | `--text-heading-2-size` | 36 → 76px | Section headings (`.h2`) |
| Body | `--text-body-size` | 17px | Paragraphs, line height 1.55, tracking -0.012em |
| Button | `--text-button-size` | 15.5px | `.btn` |
| Label | `--text-label-size` | 13 → 14.5px | Eyebrows (`.eb`) |
| Caption | `--text-caption-size` | 13 → 14px | `.k` captions, meta |

Section headings often pair a black first line with a grey second line (`--color-text-tertiary`), as in "Launch faster. Run it yourself, with AI." Headings use negative letter spacing that tightens as size grows (`--letter-spacing-n0p0xx` tokens) and line heights between 0.9 and 1.1.

## Rules

- Sentence case everywhere. No `text-transform: uppercase`.
- Eyebrows are plain text with a small square marker (`.eb i`), not tracked capitals.
- Keep measure under about 70 characters for body copy; most text columns are capped with `--size-*` max widths.
- Use a role token. If a new role is needed, add it to the semantic layer rather than reaching for a fluid primitive in a page file.

## Full size scale

Static sizes are named by pixel value; fluid sizes by their minimum and maximum. All fluid sizes reach their maximum at a 1440px viewport.

| Token | Value |
|---|---|
| `--font-size-12p5` | `12.5px` |
| `--font-size-13` | `13px` |
| `--font-size-13p5` | `13.5px` |
| `--font-size-14` | `14px` |
| `--font-size-14p5` | `14.5px` |
| `--font-size-15` | `15px` |
| `--font-size-15p5` | `15.5px` |
| `--font-size-16` | `16px` |
| `--font-size-17` | `17px` |
| `--font-size-13-13p5` | `clamp(13px,12.83px + 0.046vw,13.5px)` |
| `--font-size-13-14` | `clamp(13px,12.67px + 0.093vw,14px)` |
| `--font-size-13-14p5` | `clamp(13px,12.50px + 0.139vw,14.5px)` |
| `--font-size-13-15` | `clamp(13px,12.33px + 0.185vw,15px)` |
| `--font-size-13p5-15p5` | `clamp(13.5px,12.83px + 0.185vw,15.5px)` |
| `--font-size-14-15p5` | `clamp(14px,13.33px + .185vw,15.5px)` |
| `--font-size-14-16` | `clamp(14px,13.33px + 0.185vw,16px)` |
| `--font-size-14p5-16p5` | `clamp(14.5px,13.83px + 0.185vw,16.5px)` |
| `--font-size-15-17` | `clamp(15px,14.33px + 0.185vw,17px)` |
| `--font-size-15-17p5` | `clamp(15px,1.2vw,17.5px)` |
| `--font-size-15-18` | `clamp(15px,14.00px + 0.278vw,18px)` |
| `--font-size-16-18p5` | `clamp(16px,1.25vw,18.5px)` |
| `--font-size-16-19` | `clamp(16px,1.3vw,19px)` |
| `--font-size-16p5-19` | `clamp(16.5px,1.3vw,19px)` |
| `--font-size-17-19` | `clamp(17px,1.3vw,19px)` |
| `--font-size-17-19p5` | `clamp(17px,1.35vw,19.5px)` |
| `--font-size-17-20` | `clamp(17px,1.35vw,20px)` |
| `--font-size-17-21` | `clamp(17px,1.4vw,21px)` |
| `--font-size-17p5-21` | `clamp(17.5px,16.33px + 0.324vw,21px)` |
| `--font-size-18-21` | `clamp(18px,1.4vw,21px)` |
| `--font-size-18-22` | `clamp(18px,1.5vw,22px)` |
| `--font-size-19-22` | `clamp(19px,1.5vw,22px)` |
| `--font-size-19-23` | `clamp(19px,1.55vw,23px)` |
| `--font-size-20-26` | `clamp(20px,1.7vw,26px)` |
| `--font-size-20-28` | `clamp(20px,1.8vw,28px)` |
| `--font-size-21-25` | `clamp(21px,1.7vw,25px)` |
| `--font-size-21-30` | `clamp(21px,1.9vw,30px)` |
| `--font-size-22-26` | `clamp(22px,1.8vw,26px)` |
| `--font-size-22-28` | `clamp(22px,1.9vw,28px)` |
| `--font-size-22-30` | `clamp(22px,2vw,30px)` |
| `--font-size-24-30` | `clamp(24px,2vw,30px)` |
| `--font-size-24-40` | `clamp(24px,8.4vw,40px)` |
| `--font-size-26-36` | `clamp(26px,2.3vw,36px)` |
| `--font-size-28-36` | `clamp(28px,2.4vw,36px)` |
| `--font-size-28-40` | `clamp(28px,2.6vw,40px)` |
| `--font-size-30-40` | `clamp(30px,8.4vw,40px)` |
| `--font-size-30-56` | `clamp(30px,calc(10px + 2.8vw),56px)` |
| `--font-size-30-66` | `clamp(30px,calc(12px + 3vw),66px)` |
| `--font-size-30p5-34` | `clamp(30.5px,27.55px + 0.921vw,34px)` |
| `--font-size-34-64` | `clamp(34px,calc(16px + 2.6vw),64px)` |
| `--font-size-34-72` | `clamp(34px,4vw,72px)` |
| `--font-size-34-76` | `clamp(34px,calc(12px + 4vw),76px)` |
| `--font-size-34-80` | `clamp(34px,calc(12px + 4vw),80px)` |
| `--font-size-36-52` | `clamp(36px,3.4vw,52px)` |
| `--font-size-36-68` | `clamp(36px,calc(12px + 3.4vw),68px)` |
| `--font-size-36-76` | `clamp(36px,calc(18px + 3vw),76px)` |
| `--font-size-38-96` | `clamp(38px,calc(12px + 4.2vw),96px)` |
| `--font-size-40-60` | `clamp(40px,3.9vw,60px)` |
| `--font-size-40-116` | `clamp(40px,calc(12px + 5.2vw),116px)` |
| `--font-size-42-76` | `clamp(42px,calc(12px + 4vw),76px)` |
| `--font-size-42-80` | `clamp(42px,calc(12px + 4vw),80px)` |
| `--font-size-44-64` | `clamp(44px,4.2vw,64px)` |
| `--font-size-44-68` | `clamp(44px,4.4vw,68px)` |
| `--font-size-44-84` | `clamp(44px,calc(10px + 4vw),84px)` |
| `--font-size-46-140` | `clamp(46px,calc(14px + 6vw),140px)` |
| `--font-size-52-88` | `clamp(52px,5.4vw,88px)` |
| `--font-size-52-104` | `clamp(52px,calc(14px + 5vw),104px)` |
| `--font-size-56-80` | `clamp(56px,5vw,80px)` |
| `--font-size-13-14-v2` | `clamp(13px,12.16px + 0.263vw,14px)` |
| `--font-size-28-48-v2` | `clamp(28px,calc(10px + 2.4vw),48px)` |
| `--font-size-28-48-v3` | `clamp(28px,calc(12px + 2vw),48px)` |


## Line height and letter spacing

| Token | Value |
|---|---|
| `--line-height-0p6` | `.6` |
| `--line-height-0p9` | `.9` |
| `--line-height-0p92` | `.92` |
| `--line-height-0p95` | `.95` |
| `--line-height-0p98` | `.98` |
| `--line-height-1` | `1` |
| `--line-height-1p02` | `1.02` |
| `--line-height-1p06` | `1.06` |
| `--line-height-1p08` | `1.08` |
| `--line-height-1p1` | `1.1` |
| `--line-height-1p12` | `1.12` |
| `--line-height-1p15` | `1.15` |
| `--line-height-1p2` | `1.2` |
| `--line-height-1p3` | `1.3` |
| `--line-height-1p35` | `1.35` |
| `--line-height-1p4` | `1.4` |
| `--line-height-1p45` | `1.45` |
| `--line-height-1p5` | `1.5` |
| `--line-height-1p55` | `1.55` |
| `--line-height-1p6` | `1.6` |
| `--letter-spacing-n0p06` | `-.06em` |
| `--letter-spacing-n0p055` | `-.055em` |
| `--letter-spacing-n0p05` | `-.05em` |
| `--letter-spacing-n0p045` | `-.045em` |
| `--letter-spacing-n0p04` | `-.04em` |
| `--letter-spacing-n0p035` | `-.035em` |
| `--letter-spacing-n0p03` | `-.03em` |
| `--letter-spacing-n0p025` | `-.025em` |
| `--letter-spacing-n0p02` | `-.02em` |
| `--letter-spacing-n0p015` | `-.015em` |
| `--letter-spacing-n0p012` | `-.012em` |
| `--letter-spacing-n0p01` | `-.01em` |
| `--letter-spacing-0` | `0` |

