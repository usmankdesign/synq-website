# Components

Each component lives once, in one file under `css/components/`, and is styled only by its own component tokens plus semantic tokens. Variants are modifier classes on the base class: each changes one decision (tone, size, alignment, context) and never redefines the layout. Page files under `css/pages/` may place a component (grid position, width, order) but never restyle it.

Every component has a spec (purpose, variants, markup, tokens, states, do and don't) in this folder, and the same text with a live preview in the Claude design system: https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm. Both are generated from one source, `tools/ds_artifact/gen_components.py`.

| Component | Spec | File | Classes | Variants and states | Pages |
|---|---|---|---|---|---|
| Top bar | [top-bar.md](top-bar.md) | `topbar.css` | `.topbar` | one message, `.badge` | all |
| Header and navigation | [header.md](header.md) | `header.css` | `.site-header`, `.site-nav`, `.menu-button`, `.mobile-nav` | `.is-scrolled`, `.is-hidden`, `.is-active`, `data-spy` | all |
| Page header | [page-header.md](page-header.md) | `page-header.css` | `.page-header`, `.page-header-title`, `.page-header-lede` | `--center`, `--tall` | Work, Intro, Contact, case study |
| Button | [button.md](button.md) | `button.css` | `.button` | `.button--primary`, `.wh`, `.sm`, `.status-dot`; hover, focus | all |
| Link | [link.md](link.md) | `link.css` | `.link`, `.link-inline` | `.link--inverse`; hover, focus | all |
| Toggle | [toggle.md](toggle.md) | `toggle.css` | `.toggle` in a `.toggle-host` | `--lg`; host hover, `.is-open` | Home |
| Eyebrow | [eyebrow.md](eyebrow.md) | `eyebrow.css` | `.eyebrow` | `.dk`, `.eyebrow--full` | all |
| Text styles | [text-styles.md](text-styles.md) | `typography.css` | `.section-title`, `.card--highlight`, `.text-<role>` | 15 roles, `.text-secondary`, `.text-tertiary`, `.text-muted` | all |
| Section head | [section-head.md](section-head.md) | `section-head.css` | `.section-head` | `--split`, `--between`, `--center` | Home, Intro, case study |
| Card | [card.md](card.md) | `card.css` | `.card` | `--sm`, `--lg`, `--flush`, `--raised`, `--inverse` | all |
| Tag | [tag.md](tag.md) | `tag.css` | `.tag`, `.tag-list` | `--sm`, `--lg`, `--muted`, `--accent`, `--soft`, `--pill`, `--dot`, `--dot-accent` | Home, Work, case study |
| Badge | [badge.md](badge.md) | `badge.css` | `.badge` | `.badge--inverse` | all |
| Accordion | [accordion.md](accordion.md) | `accordion.css` | `.accordion-list`, `.accordion`, `.accordion-trigger`, `.accordion-panel` | `.is-open` | Home |
| Field | [field.md](field.md) | `field.css` | `.field`, `.field-optional`, `.field-error` | `.is-invalid`, focus | Contact |
| Choice group | [choice-group.md](choice-group.md) | `choice.css` | `.choice-group` | checked, hover, focus | Contact |
| Trust strip | [trust-strip.md](trust-strip.md) | `trust.css` | `.trust`, `.trust-marquee` | marquee | all but case study |
| Project card | [project-card.md](project-card.md) | `project-card.css` | `.project-list`, `.project-card` | `.project-card-link`, filtered out | Work, case study |
| CTA | [cta.md](cta.md) | `cta.css` | `.cta` | parallax `#ctaimg` | Home, Work, case study |
| Footer | [footer.md](footer.md) | `footer.css` | `footer`, `.location-card` | live clocks, `data-svc` | all |

## Page compositions

Some homepage sections are single, deliberate compositions: the hero with its inline image pills, the reel slideshow, the proof card, the case carousel, the comparison table, the design-to-code panel, the story accordion and the review carousel. They live in `css/pages/home.css` and use only tokens (including component tokens such as `--inline-media-*`, `--comparison-columns` and `--dots-columns`). One becomes a shared component when a second page needs it: add it to `css/components/`, give it tokens, a spec and a Claude design system card, then use it on both pages.

## Adding a component

1. Write `css/components/<name>.css` with a header comment showing its markup and variants.
2. Add its tokens in the component layer (`--<name>-*`) and its name to `COMPONENTS` in `tools/format_tokens.py`.
3. Add a `comp(...)` entry in `tools/ds_artifact/gen_components.py` (spec text and preview markup); it writes the spec here and the card in the Claude design system.
4. Link it on the pages that use it, before the page stylesheet; add it to `templates/page.html` if every page needs it.
5. Run `python3 tools/check.py`, then update the Claude design system.
