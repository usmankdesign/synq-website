# Interaction patterns and accessibility

## Interaction patterns

| Pattern | Rule |
|---|---|
| Text link hover | Colour shifts to the button hover background (Dark Ember on light, Orange on dark) and the 1px underline retracts to the right. One style for every text link |
| Button hover | `.button` border goes black; `.button.button--primary` turns Dark Ember; the `.status-dot` scales 1.6× |
| Plus/minus toggle | Outline only at rest, white fill on row hover, black fill with white icon when open |
| Accordion (FAQ, services) | One row open at a time, height animates with `--ease-standard` |
| Filter chips (Work) | Single select, selected chip black; grid filters without page reload |
| Two-step form (Contact) | Step 1 project basics, step 2 details; inline errors in `--color-text-danger`; values kept when moving back |
| Booking (Intro) | cal.com inline embed `usmanqureshi/30min`, part of the panel visible above the fold |
| Scroll spy | Homepage nav and case-study table of contents highlight the section in view |
| Sticky header | Shrinks after scroll, hides on scroll down, returns on scroll up |

## Accessibility baseline

The target is WCAG 2.2 AA. `python3 tools/a11y.py` runs axe on every page at 1440 and 390px and checks that every control is reachable by keyboard and shows a visible focus state; it must report 0 problems (CI enforces it). Two accepted exceptions are listed in the script and in [governance/exceptions.md](governance/exceptions.md): the grey second line of headlines, and the Contact quote dots, which have full-size previous and next buttons beside them. Each component spec has an **Accessibility** section with its keyboard and screen-reader behaviour.


- **Focus:** every interactive element shows `:focus-visible` with a 2px black outline offset 3px (`base.css`). Never remove it without a replacement of equal visibility.
- **Skip link:** `.skip-link` jumps to main content and sits above everything (`--z-skip-link`).
- **Screen-reader text:** `.sr-only` hides text visually but keeps it readable.
- **Contrast:** see [foundations/color.md](foundations/color.md). Primary, secondary and tertiary text meet WCAG AA (4.5:1) on white and Mist; tertiary on black is 50% white (5.3:1).
- **Motion:** `prefers-reduced-motion` turns off smooth scroll, reveals and parallax.
- **Touch targets:** at least 24px (WCAG 2.5.8): buttons are 44–48px high, toggles and icon links at least 40px, the quote dots 24px with negative margins.
- **Semantics:** one `h1` per page; section headings in order; navigation in `<nav>`; FAQ and service toggles use `<button>` with `aria-expanded`.
- **Forms:** every field has a visible label; errors are text, not colour alone; hints and errors are linked with `aria-describedby`.
- **Tables:** the comparison table uses `role="table"`, `row`, `columnheader`, `rowheader` and `cell`; its yes, no and partly icons are `role="img"` with labels.

## Content rules

Sentence case, plain verbs, no all-caps, no arrows appended to links or buttons, eyebrows as plain text. Client details on the case study use placeholders until confirmed for publishing.
