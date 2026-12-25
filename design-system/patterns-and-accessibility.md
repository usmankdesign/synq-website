# Interaction patterns and accessibility

## Interaction patterns

| Pattern | Rule |
|---|---|
| Text link hover | Colour shifts to the button hover background (Dark Gold on light, Yellow on dark); underline offset from `--underline-offset-*` |
| Button hover | `.button` border goes black; `.button.button--primary` turns Dark Gold; the `.status-dot` scales 1.6× |
| Plus/minus toggle | Outline only at rest, white fill on row hover, black fill with white icon when open |
| Accordion (FAQ, services) | One row open at a time, height animates with `--ease-standard` |
| Filter chips (Work) | Single select, selected chip black; grid filters without page reload |
| Two-step form (Contact) | Step 1 project basics, step 2 details; inline errors in `--color-text-danger`; values kept when moving back |
| Booking (Intro) | cal.com inline embed `usmanqureshi/30min`, part of the panel visible above the fold |
| Scroll spy | Homepage nav and case-study table of contents highlight the section in view |
| Sticky header | Shrinks after scroll, hides on scroll down, returns on scroll up |

## Accessibility baseline

- **Focus:** every interactive element shows `:focus-visible` with a 2px black outline offset 3px (`base.css`). Never remove it without a replacement of equal visibility.
- **Skip link:** `.skip-link` jumps to main content and sits above everything (`--z-skip-link`).
- **Screen-reader text:** `.sr-only` hides text visually but keeps it readable.
- **Contrast:** see [foundations/color.md](foundations/color.md). Primary and secondary text meet WCAG AA on every surface used.
- **Motion:** `prefers-reduced-motion` turns off smooth scroll, reveals and parallax.
- **Touch targets:** buttons are 42–50px high; toggles and icon links are at least 40px.
- **Semantics:** one `h1` per page; section headings in order; navigation in `<nav>`; FAQ and service toggles use `<button>` with `aria-expanded`.
- **Forms:** every field has a visible label; errors are text, not colour alone.

## Content rules

Sentence case, plain verbs, no all-caps, no arrows appended to links or buttons, eyebrows as plain text. Client details on the case study use placeholders until confirmed for publishing.
