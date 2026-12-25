# Components

Each component lives in one file under `css/components/`. Variants are modifier classes on the base class; they change one decision (colour, size, context) and never redefine layout. Page files under `css/pages/` may refine a component for that page only.

| Component | File | Classes | Variants and states | Pages |
|---|---|---|---|---|
| Top bar | `topbar.css` | `.tb` | one message, `.badge` | all |
| Header and navigation | `header.css` | `.hdr`, `.nav`, `.mb`, `.mnav` | `.sc`, `.hide`, `.on`, `data-spy` | all |
| Button | `button.css` | `.btn` | `.ink`, `.wh`, `.sm`, `.dot` | all |
| Badge | `badge.css` | `.badge` | `.badge--inverse` | all |
| Tag | `tag.css` | `.tag`, `.tag-list` | `--sm`, `--lg`, `--muted`, `--accent`, `--soft`, `--pill`, `--dot`, `--dot-accent` | Home, Work, case study |
| Toggle | `toggle.css` | `.toggle` in a `.toggle-host` | `--lg`; host hover and `.open` | Home |
| Accordion | `accordion.css` | `.accordion-list`, `.accordion`, `.accordion-trigger`, `.accordion-panel` | `.open` | Home |
| Link | `link.css` | `.link`, `.link-inline` | `.link--inverse` | all |
| Section head | `section-head.css` | `.section-head` | `--split`, `--between`, `--center` | Home, Intro, case study |
| Card | `card.css` | `.card` | `--sm`, `--lg`, `--flush`, `--raised`, `--inverse` | all |
| Field | `field.css` | `.field`, `.field-optional`, `.field-error` | `.is-invalid` | Contact |
| Choice group | `choice.css` | `.choice-group` | checked, focus | Contact |
| Eyebrow | `eyebrow.css` | `.eb` | `.dk`, `.full` | all |
| Text styles | `typography.css` | `.h2`, `.k`, `.text-<role>` | 15 roles, `.text-secondary`, `.text-tertiary`, `.text-muted` | all |
| Trust strip | `trust.css` | `.trust`, `.mq` | marquee | all but case study |
| Project card | `project-card.css` | `.wl`, `.wc` | `.stretch` | Work, case study |
| CTA | `cta.css` | `.cta` | parallax `#ctaimg` | Home, Work, case study |
| Footer | `footer.css` | `footer`, `.loc` | live clocks, `data-svc` | all |

Each component's guidelines, markup and live preview are also in the Claude design system: https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm

---|---|---|---|---|
| [Top bar](#top-bar) | `topbar.css` | `.tb` | none | all |
| [Header and navigation](#header-and-navigation) | `header.css` | `.hdr`, `.nav`, `.mb`, `.mnav` | states `.sc`, `.hide`, `.on` | all |
| [Button](#button) | `button.css` | `.btn` | `.ink`, `.wh`, `.sm` | all (`.sm` on Home) |
| [Eyebrow](#eyebrow) | `eyebrow.css` | `.eb` | `.dk`, `.full` | all |
| [Text styles](#text-styles) | `typography.css` | `.h2`, `.k` | none | all |
| [Trust strip](#trust-strip) | `trust.css` | `.trust` | none | home, intro, contact, work |
| [Project card](#project-card) | `project-card.css` | `.wl` grid, `.wc` card | `.stretch` | work, case study |
| [CTA section](#cta-section) | `cta.css` | `.cta` | none | home, work, case study |
| [Footer](#footer) | `footer.css` | `.fbig` | none | all |

---

## Top bar
Black announcement bar above the header (`--topbar-bg`, `--topbar-height` 40px). Text `.tt`, tag `.tg`, separator `.ts`. One message at a time; the link inherits the text hover rule.

## Header and navigation
- `.hdr`: sticky translucent header (`--header-bg`, `--header-blur`, `--header-height` 76px).
- `.hdr.sc`: scrolled state, `--header-height-scrolled` 64px, `--header-bg-scrolled`.
- `.hdr.hide`: hidden while scrolling down.
- `.nav`: pill group (`--nav-bg`, `--nav-radius`) with a sliding `.ind` indicator and items at `--nav-item-radius`. `data-spy` on `#nav` turns on scroll spy (homepage).
- `.mb` / `.mnav`: mobile menu button and sheet below 900px (`--z-mobile-nav`).
- Header button uses the compact size (`--button-height-compact`, `--button-radius-compact`).

Items: Work, Services, Testimonials, Why Synq, Process, FAQ, Contact.

## Button
Anatomy: optional `.dot` (8px status dot, scales on hover), label.

| Class | Look | Hover | Use |
|---|---|---|---|
| `.btn` | Outline: transparent, black text, 12% border | Border goes black | Secondary actions |
| `.btn.ink` | Solid black, white text | Dark Gold background | Primary action |
| `.btn.wh` | White, black text | Page-defined (per section) | Primary on dark surfaces |
| `.btn.sm` | 46px high, 13–15px text | as above | Compact buttons inside homepage sections |

Tokens: `--button-height` 50px, `--button-padding-x`, `--button-gap`, `--button-radius` 18px, `--text-button-size`.

Rules: one `.ink` per view; label says exactly what happens ("Book a call", "See live website"); never append arrows to labels.

## Eyebrow
Plain-text label above a section heading with a small square marker `<i>`. Sentence case, `--text-label-size`, gap to heading locked at `--space-eyebrow-gap` (18px max).
- `.eb.dk`: on dark surfaces.
- `.eb.full`: spans the full grid row.

## Text styles
- `.h2`: section heading, `--text-heading-2-size`.
- `.k`: caption and meta text, `--text-caption-size`, tertiary colour.

## Trust strip
Row of client logos with a marquee (`.mq`, `.lg`) and a label `.t`, separated from the hero by a hairline. Logos are greyscale; no colour logos.

## Project card
`.wl` is the grid; `.wc` is one card: image `.im`/`.ph`, title `.tt`, tags `.tg`, meta `.mt`, results `.rs`, link `.go`. `.stretch` makes the whole card clickable. Card surface `--card-surface` (Mist), radius `--card-radius`, inner image radius `--card-radius-inner`.

## CTA section
Full-bleed dark section (`--color-surface-inverse`) with a masked background image (`#ctaimg`, parallax in `site.js`), headline and `.btns` row of a `.btn.wh` and an outline button. Minimum height `min(96svh, 960px)`.

## Footer
Black footer (`--footer-bg`, `--footer-text`, `--space-section-footer`):
- top: logo, positioning line, "Ask AI about SynqDesign" icon row (`.ask`);
- three link columns (`.cl1`–`.cl3`) with service deep links (`data-svc` opens the matching homepage service row);
- location clocks (`.loc`, live via `site.js`);
- bottom row: "© 2026 Synq Design. All rights reserved." on the left, social icons on the right.

---

## Homepage sections

The homepage composes the shared components with sections that are unique to it. Their styles live in `css/pages/home.css` and their behaviour in `js/pages/home.js`. They keep page-specific styles on purpose: each is a deliberate one-off composition in the approved design.

| Section | Class / id | Eyebrow | What it contains | Behaviour |
|---|---|---|---|---|
| Hero | `.hero` | (booking pill `.avail`) | Display headline with two inline image pills (`.hp`), side copy and buttons, full-width slideshow `#reel`, proof card `.proof` with stats and the trust marquee | Slideshow with progress bars, captions, pause; headline slides up on load |
| Statement | `.stmt` | About Synq | Large statement with inline image pills, grey continuation, award row | Reveal |
| Selected work | `.work#work` | Case studies | Alternating case cards (`.case`) with image, tags, result stat | Custom cursor `#cur` over media |
| Services | `.svc#services` | How we help | Rows `#sl .si` for Brand, Product, Engineering, Websites with sub-services | Accordion; footer `data-svc` links open a row |
| Testimonials | `.fs#stories` | Testimonials | Story accordion `#acc .sty` with video-style cards, quote cards with Clutch | Hover or tap expands a story |
| One senior team | `.crew#team` | One senior team for design and build | Team portraits and count-up stats `#cst3` | Count-up on view |
| Why Synq | `.why#why` | Why Synq Design | Two-panel argument with rotating image swaps `.swap` | Images swap every 2s |
| Comparison | `.cmp#compare` | Synq vs the alternatives | Synq vs freelancers, agencies and in-house table | — |
| Process | `.how#how` | How startups work with us | Three engagement cards `#hcs .hc` | Hover enlarges a card |
| FAQ | `.faq#faq` | Still got questions? | Question list `.qa` with a contact card | Accordion |
| CTA | `.cta#contact` | Get started | Shared CTA component | Parallax image |

## Adding a component
1. Check this list first; most needs are a variant of an existing component.
2. Create `css/components/{name}.css`, using component tokens prefixed `--{name}-` added to the component layer of `tokens.css`.
3. Add it to the load order on the pages that use it, before the page file.
4. Document it here with anatomy, variants, states and rules.
5. Get Usman's approval for any new visual pattern before it ships.
