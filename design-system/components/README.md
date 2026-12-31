# Components

Each component lives once: its styles in one file under `css/components/` (its own component tokens plus semantic tokens) and, for the shared ones, its markup in one Astro component under `src/components/`. Variants are modifier classes on the base class: each changes one decision (tone, size, alignment, context) and never redefines the layout. Page files under `css/pages/` may place a component (grid position, width, order) but never restyle it.

Every component has a spec (purpose, variants, markup, tokens, states, do and don't) in this folder, and the same text with a live preview in the Claude design system: https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm. Both are generated from one source, `tools/ds_artifact/gen_components.py`.

| Component | Spec | Astro | Stylesheet | Classes | Variants and states | Pages |
|---|---|---|---|---|---|---|
| Top bar | [top-bar.md](top-bar.md) | `<TopBar>` | `topbar.css` | `.topbar` | one message, `.badge` | all |
| Header and navigation | [header.md](header.md) | `<SiteHeader>`, `<MobileNav>` | `header.css` | `.site-header`, `.site-nav`, `.menu-button`, `.mobile-nav` | `.is-scrolled`, `.is-hidden`, `.is-active`, `data-spy` | all |
| Page header | [page-header.md](page-header.md) | `<PageHeader>` | `page-header.css` | `.page-header`, `.page-header-title`, `.page-header-lede` | `--center`, `--tall` | Work, Intro, Contact, case study |
| Button | [button.md](button.md) | `<Button>` | `button.css` | `.button` | `.button--primary`, `.button--inverse`, `.button--sm`, `.status-dot`; hover, focus | all |
| Link | [link.md](link.md) | `<TextLink>` | `link.css` | `.link` | `.link--inverse`; hover, focus | all |
| Toggle | [toggle.md](toggle.md) | markup in the spec | `toggle.css` | `.toggle` in a `.toggle-host` | `--lg`; host hover, `.is-open` | Home |
| Eyebrow | [eyebrow.md](eyebrow.md) | `<Eyebrow>` | `eyebrow.css` | `.eyebrow` | `.eyebrow--inverse`, `.eyebrow--full` | all |
| Text styles | [text-styles.md](text-styles.md) | classes | `typography.css` | `.section-title`, `.card--highlight`, `.text-<role>` | 15 roles, `.text-secondary`, `.text-tertiary`, `.text-muted` | all |
| Section head | [section-head.md](section-head.md) | `<SectionHead>` | `section-head.css` | `.section-head` | `--split`, `--between`, `--center` | Home, Intro, case study |
| Card | [card.md](card.md) | `<Card>` | `card.css` | `.card` | `--sm`, `--lg`, `--flush`, `--raised`, `--inverse` | all |
| Tag | [tag.md](tag.md) | `<Tag>` | `tag.css` | `.tag`, `.tag-list` | `--sm`, `--lg`, `--muted`, `--accent`, `--soft`, `--pill`, `--dot`, `--dot-accent` | Home, Work, case study |
| Badge | [badge.md](badge.md) | markup in the spec | `badge.css` | `.badge` | `.badge--inverse` | all |
| Accordion | [accordion.md](accordion.md) | markup in the spec | `accordion.css` | `.accordion-list`, `.accordion`, `.accordion-trigger`, `.accordion-panel` | `.is-open` | Home |
| Field | [field.md](field.md) | markup in the spec | `field.css` | `.field`, `.field-optional`, `.field-error` | `.is-invalid`, focus | Contact |
| Choice group | [choice-group.md](choice-group.md) | markup in the spec | `choice.css` | `.choice-group` | checked, hover, focus | Contact |
| Trust strip | [trust-strip.md](trust-strip.md) | `<TrustStrip>` | `trust.css` | `.trust`, `.trust-marquee` | marquee | all but case study |
| Project card | [project-card.md](project-card.md) | `<ProjectCard>` | `project-card.css` | `.project-list`, `.project-card` | `.project-card-link`, filtered out | Work, case study |
| Art | [art.md](art.md) | `<Art>`, `<ProcessBoard>`, `<StepArt>`, `<SystemStack>` | `art.css` | `.art` | `--inverse`, `--long`; `.is-playing`, `.is-onscreen` | Process |
| Process step | [process-step.md](process-step.md) | `<ProcessStep>` | `process-step.css` | `.process-steps`, `.process-step` | sticky drawing | Process |
| Statement list | [statement-list.md](statement-list.md) | `<StatementList>` | `statement-list.css` | `.statement-list` | fills on scroll | Process |
| Layer list | [layer-list.md](layer-list.md) | `<LayerList>` | `layer-list.css` | `.layer-list` | lit layer | Process |
| Link cards | [link-cards.md](link-cards.md) | `<LinkCards>` | `link-cards.css` | `.link-cards`, `.link-card` | hover | Website design, Brand identity |
| Result cards | [result-cards.md](result-cards.md) | `<ResultCards>` | `result-cards.css` | `.result-cards`, `.result-card` | `--rating`, count-up | Brand identity |
| Plan cards | [plan-cards.md](plan-cards.md) | `<PlanCards>` | `plan-cards.css` | `.plan-cards`, `.plan` | `--two`, `--featured` | Website design, Brand identity |
| Check list | [check-list.md](check-list.md) | `<CheckList>` | `check-list.css` | `.check-list` | `--plain` | Homepage services, step tabs |
| Tab switch | [tab-switch.md](tab-switch.md) | `<TabSwitch>` | `tab-switch.css` | `.tab-switch`, `.tab-switch-tab` | `aria-selected` | Pricing |
| Offer card | [offer-card.md](offer-card.md) | `<OfferCard>` | `offer-card.css` | `.offer`, `.offer-dialog` | `--featured`, `--media`, `--wide` | Pricing |
| Team plan | [team-plan.md](team-plan.md) | `<TeamPlan>` | `team-plan.css` | `.team-plan` | none | Pricing |
| Agent demos | [agent-demos.md](agent-demos.md) | `<AgentDemos>` | `agent-demo.css` | `.agent-demos`, `.agent-demo` | `data-state` | Pricing |
| Step tabs | [step-tabs.md](step-tabs.md) | `<StepTabs>` | `step-tabs.css` | `.step-tabs`, `.step-tab`, `.step-panel` | `.is-done`, `.is-active` | Website design, Brand identity |
| Value tabs | [value-tabs.md](value-tabs.md) | `<ValueTabs>` | `value-tabs.css`, `auto-tabs.css` | `.value-tabs`, `.value-tab`, `.value-panel` | `.is-active`, `.is-stopped` | Website design, Brand identity |
| Result visual | [result-visual.md](result-visual.md) | `<ResultVisual>` | `visual.css` | `.visual`, `.visual-window` | twelve kinds | Website design, Brand identity |
| Compare table | [compare-table.md](compare-table.md) | `<CompareTable>` | `compare-table.css` | `.compare-table` | `.is-own` | Website design, Brand identity |
| Schedule | [schedule.md](schedule.md) | `<Schedule>` | `schedule.css` | `.schedule` | plan switch, open card | Website design |
| CTA | [cta.md](cta.md) | `<Cta>` | `cta.css` | `.cta` | parallax `#ctaimg` | Home, Work, case study |
| Footer | [footer.md](footer.md) | `<SiteFooter>` | `footer.css` | `footer`, `.location-card` | live clocks, `data-svc` | all |

## Page compositions

Some homepage sections are single, deliberate compositions: the hero with its inline image pills (`<HeadingPicture>`: links that run through the cases in `src/data/hero-pictures.ts`, with a black tag on hover and focus; they hold still under a pointer and with reduced motion), the reel slideshow, the proof card, the case carousel, the comparison table, the design-to-code panel, the story accordion and the review carousel. They live in `css/pages/home.css` and use only tokens (including component tokens such as `--inline-media-*`, `--comparison-columns` and `--dots-columns`). One becomes a shared component when a second page needs it: add it to `css/components/`, give it tokens, a spec and a Claude design system card, then use it on both pages.

Icons: `<Icon name="...">` renders one SVG from `src/icons/` exactly as drawn: `arrow-right`, `arrow-right-thin`, `check`, `check-small`, `close`, `minus`, `play`, `star`, `flag-pk`, `flag-us`, `social-linkedin`, `social-x`, `social-behance`, `social-instagram`.

## Adding a component

1. Write `css/components/<name>.css` with a header comment showing its markup and variants, and, if pages share its markup, `src/components/<Name>.astro`.
2. Add its tokens in the component layer (`--<name>-*`) and its name to `COMPONENTS` in `tools/format_tokens.py`.
3. Add a `comp(...)` entry in `tools/ds_artifact/gen_components.py` (spec text and preview markup); it writes the spec here and the card in the Claude design system.
4. Link it on the pages that use it, before the page stylesheet; add it to `templates/page.html` if every page needs it.
5. Run `python3 tools/check.py`, then update the Claude design system.
