# Radius, borders, shadows and layering

## Radius

| Token | Value | Use |
|---|---|---|
| `--card-radius` (`--radius-card`) | 26px | Cards, panels, images |
| `--card-radius-inset` | 20px | Element inset 6px inside a card |
| `--card-radius-inner` | 18px | Element inset 8px inside a card |
| `--button-radius` (`--radius-18`) | 18px | Buttons, nav |
| `--button-radius-compact` | 16px | Compact header button |
| `--nav-item-radius` | 13px | Nav pills |
| `--radius-pill` | 999px | Chips, tags |
| `--radius-round` | 50% | Dots, avatars, toggles |

Nested corners follow the rule *inner radius = outer radius − inset*, which is why the inset tokens are `calc()` expressions on the card radius.

The full radius scale (2–24px) lives in `css/tokens.css`.

## Borders

| Token | Value |
|---|---|
| `--border-width-thin` | 1px (hairlines, outlined buttons and toggles) |
| `--border-width-thick` / `--border-width-heavy` | 2 / 3px (focus outlines, active markers) |

Default border colour is `--color-border-default` (black 12%); hover and selected use `--color-border-strong`.

## Shadows

The site is mostly flat. Shadows appear on floating previews, the cal.com panel and some homepage illustrations. Ring shadows (`--shadow-ring-*`) draw 1px outlines without affecting layout.

| Token | Value |
|---|---|
| `--shadow-elevation-1` | `0 1px 0 var(--color-border-default)` |
| `--shadow-elevation-2` | `0 1px 2px var(--color-black-a060),0 4px 14px -6px var(--color-black-a180)` |
| `--shadow-elevation-3` | `0 30px 60px -30px var(--color-black-a250)` |
| `--shadow-elevation-4` | `0 4px 12px var(--color-black-a140)` |
| `--shadow-elevation-5` | `0 8px 24px -10px var(--color-black-a300)` |
| `--shadow-elevation-7` | `0 30px 60px -30px var(--color-black-a450)` |
| `--shadow-ring-1` | `0 0 0 2px var(--color-black)` |
| `--shadow-ring-2` | `0 0 0 1.5px var(--color-black)` |
| `--shadow-ring-3` | `inset 0 0 0 1px var(--color-black-a160)` |
| `--shadow-ring-4` | `0 0 0 3px var(--color-black-a060)` |
| `--shadow-ring-5` | `inset 0 0 0 1px var(--color-black)` |
| `--shadow-ring-6` | `0 0 0 1px var(--color-black-a600)` |
| `--shadow-ring-7` | `0 0 0 1.5px var(--color-black-a700)` |
| `--shadow-ring-8` | `0 0 0 1px var(--color-white-a200)` |
| `--shadow-ring-9` | `0 0 0 3px var(--color-yellow-300-a180)` |
| `--shadow-ring-10` | `inset 0 0 0 1px var(--color-black-a060)` |
| `--shadow-ring-11` | `0 0 0 0 var(--color-yellow-300-a550)` |
| `--shadow-ring-12` | `0 0 0 0 var(--color-yellow-300-a600)` |
| `--shadow-ring-13` | `0 0 0 7px var(--color-yellow-300-a000)` |
| `--shadow-ring-15` | `inset 0 0 0 2px var(--color-black)` |
| `--shadow-ring-16` | `0 0 0 1px var(--color-border-default)` |
| `--shadow-3` | `inset 0 0 0 1px transparent` |


## Z-index

| Token | Value | Layer |
|---|---|---|
| `--z-sticky` | 40 | Sticky panels (case-study TOC) |
| `--z-mobile-nav` | 79 | Mobile menu sheet |
| `--z-header` | 80 | Header |
| `--z-topbar` | 81 | Announcement bar |
| `--z-skip-link` | 300 | Skip link |
