# Spacing and sizing

## Rhythm

| Token | Value | Use |
|---|---|---|
| `--space-section` | 56 → 96px | Top and bottom padding of every section |
| `--space-section-footer` | 56 → 88px | Footer padding |
| `--space-grid-column-gap` | 14 → 24px | Column gap of the 12-column grid |
| `--space-eyebrow-gap` | 13 → 18px | Eyebrow to heading (locked) |
| `--layout-gutter` | fluid | Page side padding inside `.wrap` |
| `--layout-max-width` | 1560px | Content container |

## How the scale works

Spacing tokens follow the site as built rather than a 4 or 8px grid, because the approved layouts use the values below. Static values are named by pixel size; fluid values are `clamp(min, …, max)` between a 320px and 1440px viewport, named `--space-{min}-{max}`.

When adding space, pick the nearest existing token. Do not add a new step unless a design change approved by Usman needs one.

## Spacing scale (padding, margin, gap)

| Token | Value |
|---|---|
| `--space-n46` | `-46px` |
| `--space-n36` | `-36px` |
| `--space-n14` | `-14px` |
| `--space-n10` | `-10px` |
| `--space-n7` | `-7px` |
| `--space-n3` | `-3px` |
| `--space-n2` | `-2px` |
| `--space-n1` | `-1px` |
| `--space-n0p8` | `-.8px` |
| `--space-2` | `2px` |
| `--space-3` | `3px` |
| `--space-4` | `4px` |
| `--space-5` | `5px` |
| `--space-6` | `6px` |
| `--space-7` | `7px` |
| `--space-8` | `8px` |
| `--space-9` | `9px` |
| `--space-10` | `10px` |
| `--space-11` | `11px` |
| `--space-12` | `12px` |
| `--space-14` | `14px` |
| `--space-15` | `15px` |
| `--space-16` | `16px` |
| `--space-18` | `18px` |
| `--space-20` | `20px` |
| `--space-22` | `22px` |
| `--space-24` | `24px` |
| `--space-28` | `28px` |
| `--space-32` | `32px` |
| `--space-80` | `80px` |
| `--space-88` | `88px` |
| `--space-100` | `100px` |
| `--space-4-8` | `clamp(4px,.6vw,8px)` |
| `--space-6-8` | `clamp(6px,.6vw,8px)` |
| `--space-8-10` | `clamp(8px,.8vw,10px)` |
| `--space-8-12` | `clamp(8px,6.67px + 0.370vw,12px)` |
| `--space-9-13` | `clamp(9px,7.67px + 0.370vw,13px)` |
| `--space-10-12` | `clamp(10px,1vw,12px)` |
| `--space-10-14` | `clamp(10px,8.67px + 0.370vw,14px)` |
| `--space-11-14` | `clamp(11px,6.20px + 1.500vw,14px)` |
| `--space-11-16` | `clamp(11px,9.33px + 0.463vw,16px)` |
| `--space-12-16` | `clamp(12px,1.2vw,16px)` |
| `--space-12-20` | `clamp(12px,1.4vw,20px)` |
| `--space-13-16` | `clamp(13px,1.2vw,16px)` |
| `--space-13-18` | `clamp(13px,11.33px + 0.463vw,18px)` |
| `--space-13-22` | `clamp(13px,10.00px + 0.833vw,22px)` |
| `--space-14-18` | `clamp(14px,1.4vw,18px)` |
| `--space-14-20` | `clamp(14px,12.00px + 0.556vw,20px)` |
| `--space-14-22` | `clamp(14px,1.4vw,22px)` |
| `--space-14-24` | `clamp(14px,10.67px + 0.926vw,24px)` |
| `--space-16-22` | `clamp(16px,1.6vw,22px)` |
| `--space-16-24` | `clamp(16px,1.6vw,24px)` |
| `--space-16-26` | `clamp(16px,12.67px + 0.926vw,26px)` |
| `--space-16-28` | `clamp(16px,2vw,28px)` |
| `--space-16-36` | `clamp(16px,2.4vw,36px)` |
| `--space-16-40` | `clamp(16px,3vw,40px)` |
| `--space-17-28` | `clamp(17px,13.33px + 1.019vw,28px)` |
| `--space-18-22` | `clamp(18px,12.67px + 1.667vw,22px)` |
| `--space-18-24` | `clamp(18px,1.8vw,24px)` |
| `--space-18-26` | `clamp(18px,1.8vw,26px)` |
| `--space-18-28` | `clamp(18px,2vw,28px)` |
| `--space-19-24` | `clamp(19px,14.79px + 1.316vw,24px)` |
| `--space-19-32` | `clamp(19px,14.67px + 1.204vw,32px)` |
| `--space-20-26` | `clamp(20px,2vw,26px)` |
| `--space-20-28` | `clamp(20px,2vw,28px)` |
| `--space-20-30` | `clamp(20px,2vw,30px)` |
| `--space-20-32` | `clamp(20px,2.2vw,32px)` |
| `--space-20-36` | `clamp(20px,2.2vw,36px)` |
| `--space-20-40` | `clamp(20px,2.4vw,40px)` |
| `--space-20-48` | `clamp(20px,3vw,48px)` |
| `--space-20-64` | `clamp(20px,4vw,64px)` |
| `--space-22-28` | `clamp(22px,16.95px + 1.579vw,28px)` |
| `--space-22-30` | `clamp(22px,2.2vw,30px)` |
| `--space-22-32` | `clamp(22px,2.2vw,32px)` |
| `--space-22-34` | `clamp(22px,2.4vw,34px)` |
| `--space-22-40` | `clamp(22px,2.6vw,40px)` |
| `--space-24-32` | `clamp(24px,2.4vw,32px)` |
| `--space-24-34` | `clamp(24px,2.4vw,34px)` |
| `--space-24-36` | `clamp(24px,2.6vw,36px)` |
| `--space-24-40` | `clamp(24px,2.6vw,40px)` |
| `--space-24-44` | `clamp(24px,3vw,44px)` |
| `--space-26-32` | `clamp(26px,22.69px + 1.034vw,32px)` |
| `--space-28-36` | `clamp(28px,2.8vw,36px)` |
| `--space-28-40` | `clamp(28px,3vw,40px)` |
| `--space-28-44` | `clamp(28px,3vw,44px)` |
| `--space-28-48` | `clamp(28px,3vw,48px)` |
| `--space-29-36` | `clamp(29px,25.14px + 1.207vw,36px)` |
| `--space-32-48` | `clamp(32px,3.4vw,48px)` |
| `--space-32-52` | `clamp(32px,3.6vw,52px)` |
| `--space-32-56` | `clamp(32px,3.4vw,56px)` |
| `--space-32-80` | `clamp(32px,4vw,80px)` |
| `--space-32-88` | `clamp(32px,5vw,88px)` |
| `--space-32-112` | `clamp(32px,6vw,112px)` |
| `--space-36-52` | `clamp(36px,3.6vw,52px)` |
| `--space-36-56` | `clamp(36px,4vw,56px)` |
| `--space-36-64` | `clamp(36px,4vw,64px)` |
| `--space-38-48` | `clamp(38px,32.48px + 1.724vw,48px)` |
| `--space-40-56` | `clamp(40px,4vw,56px)` |
| `--space-40-64` | `clamp(40px,4.4vw,64px)` |
| `--space-40-72` | `clamp(40px,4.4vw,72px)` |
| `--space-40-96` | `clamp(40px,5vw,96px)` |
| `--space-44-72` | `clamp(44px,5vw,72px)` |
| `--space-44-88` | `clamp(44px,5.5vw,88px)` |
| `--space-48-72` | `clamp(48px,5vw,72px)` |
| `--space-48-80` | `clamp(48px,5vw,80px)` |
| `--space-48-88` | `clamp(48px,5.5vw,88px)` |
| `--space-48-96` | `clamp(48px,6vw,96px)` |
| `--space-56-88` | `clamp(56px,6vw,88px)` |
| `--space-56-96` | `clamp(56px,6vw,96px)` |
| `--space-60-120` | `clamp(60px,40.00px + 5.556vw,120px)` |
| `--space-64-104` | `clamp(64px,7vw,104px)` |
| `--space-72-120` | `clamp(72px,8vw,120px)` |
| `--space-8-12-v2` | `clamp(8px,.9vw,12px)` |
| `--space-10-12-v2` | `clamp(10px,8.32px + 0.526vw,12px)` |
| `--space-10-12-v3` | `clamp(10px,8.90px + 0.345vw,12px)` |
| `--space-11-14-v2` | `clamp(11px,8.00px + 0.938vw,14px)` |
| `--space-11-14-v3` | `clamp(11px,8.47px + 0.789vw,14px)` |
| `--space-11-14-v4` | `clamp(11px,8.82px + 0.682vw,14px)` |
| `--space-13-16-v2` | `clamp(13px,10.47px + 0.789vw,16px)` |
| `--space-14-18-v2` | `clamp(14px,1.2vw,18px)` |
| `--space-14-18-v3` | `clamp(14px,11.79px + 0.690vw,18px)` |
| `--space-14-18-v4` | `clamp(14px,10.63px + 1.053vw,18px)` |
| `--space-14-20-v2` | `clamp(14px,1.4vw,20px)` |
| `--space-14-24-v2` | `clamp(14px,1.6vw,24px)` |
| `--space-18-24-v2` | `clamp(18px,1.7vw,24px)` |
| `--space-19-24-v2` | `clamp(19px,15.36px + 1.136vw,24px)` |
| `--space-20-28-v2` | `clamp(20px,2.2vw,28px)` |
| `--space-20-36-v2` | `clamp(20px,2.4vw,36px)` |
| `--space-22-28-v2` | `clamp(22px,19.18px + 0.882vw,28px)` |
| `--space-22-30-v2` | `clamp(22px,2.1vw,30px)` |
| `--space-22-32-v2` | `clamp(22px,2.4vw,32px)` |
| `--space-24-36-v2` | `clamp(24px,2.4vw,36px)` |
| `--space-24-40-v2` | `clamp(24px,18.67px + 1.481vw,40px)` |
| `--space-26-32-v2` | `clamp(26px,23.54px + 0.769vw,32px)` |
| `--space-32-80-v2` | `clamp(32px,5vw,80px)` |
| `--space-40-72-v2` | `clamp(40px,5vw,72px)` |


## Sizing and offsets

Widths, heights, max-widths and absolute offsets.

| Token | Value |
|---|---|
| `--size-1` | `1px` |
| `--size-1p6` | `1.6px` |
| `--size-2` | `2px` |
| `--size-4` | `4px` |
| `--size-5` | `5px` |
| `--size-6` | `6px` |
| `--size-7` | `7px` |
| `--size-8` | `8px` |
| `--size-10` | `10px` |
| `--size-11` | `11px` |
| `--size-12` | `12px` |
| `--size-13` | `13px` |
| `--size-14` | `14px` |
| `--size-15` | `15px` |
| `--size-16` | `16px` |
| `--size-17` | `17px` |
| `--size-18` | `18px` |
| `--size-19` | `19px` |
| `--size-20` | `20px` |
| `--size-22` | `22px` |
| `--size-23` | `23px` |
| `--size-24` | `24px` |
| `--size-26` | `26px` |
| `--size-28` | `28px` |
| `--size-30` | `30px` |
| `--size-31` | `31px` |
| `--size-32` | `32px` |
| `--size-34` | `34px` |
| `--size-36` | `36px` |
| `--size-38` | `38px` |
| `--size-40` | `40px` |
| `--size-42` | `42px` |
| `--size-44` | `44px` |
| `--size-46` | `46px` |
| `--size-48` | `48px` |
| `--size-50` | `50px` |
| `--size-52` | `52px` |
| `--size-56` | `56px` |
| `--size-60` | `60px` |
| `--size-64` | `64px` |
| `--size-72` | `72px` |
| `--size-76` | `76px` |
| `--size-92` | `92px` |
| `--size-120` | `120px` |
| `--size-240` | `240px` |
| `--size-300` | `300px` |
| `--size-340` | `340px` |
| `--size-380` | `380px` |
| `--size-440` | `440px` |
| `--size-500` | `500px` |
| `--size-520` | `520px` |
| `--size-560` | `560px` |
| `--size-572` | `572px` |
| `--size-620` | `620px` |
| `--size-640` | `640px` |
| `--size-820` | `820px` |
| `--size-860` | `860px` |
| `--size-880` | `880px` |
| `--size-960` | `960px` |
| `--size-96-124` | `clamp(96px,9vw,124px)` |
| `--size-150-200` | `clamp(150px,13vw,200px)` |
| `--size-190-236` | `clamp(190px,17vw,236px)` |
| `--size-220-260` | `clamp(220px,17vw,260px)` |
| `--size-240-300` | `clamp(240px,20vw,300px)` |
| `--size-260-400` | `clamp(260px,26vw,400px)` |
| `--size-280-360` | `clamp(280px,24vw,360px)` |
| `--size-320-460` | `clamp(320px,32vw,460px)` |
| `--size-380-560` | `clamp(380px,38vw,560px)` |
| `--size-480-620` | `clamp(480px,44vw,620px)` |
| `--size-520-680` | `clamp(520px,46vw,680px)` |
| `--offset-n9999` | `-9999px` |
| `--offset-n10` | `-10px` |
| `--offset-n9` | `-9px` |
| `--offset-3` | `3px` |
| `--offset-4` | `4px` |
| `--offset-5` | `5px` |
| `--offset-6` | `6px` |
| `--offset-12` | `12px` |
| `--offset-14` | `14px` |
| `--offset-16` | `16px` |
| `--offset-18` | `18px` |
| `--offset-20` | `20px` |
| `--offset-21` | `21px` |
| `--offset-22` | `22px` |
| `--offset-24` | `24px` |
| `--offset-64` | `64px` |
| `--offset-96` | `96px` |
| `--offset-104` | `104px` |
| `--offset-24-40` | `clamp(24px,2.6vw,40px)` |

