# Working on synq.design (instructions for Claude)

The approved design is final. Your job is to keep it consistent, not to reinterpret it.

The approved website is the version Usman finalised from 17 to 24 December 2026: homepage headline "Design that turns attention into revenue.", nav Work, Services, Testimonials, Why Synq, Process, FAQ, Contact. The 24 December redesign ("From first pixel to production code.") is superseded; never use it or the tag `superseded-dec24-homepage` as a starting point. If you are unsure which version is approved, stop and ask Usman.

## The design system is the only way to build
- Every page, section and component is built from the Synq design system: `css/tokens.css`, `css/components/` and the docs in `design-system/`. The browsable version with live previews is the Claude design system "Synq": https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm. Read its README before designing.
- The site is built with Astro: pages in `src/pages/*.astro` on the layout `src/layouts/Page.astro`, shared markup in `src/components/`, icons in `src/icons/`, project data in `src/data/projects.json`. `dist/` is generated (`npm run build`; `SITE_TARGET=artifact` for the Claude artifact); never edit it. CSS stays in `css/`, scripts in `src/scripts/`, the contact endpoint in `functions/api/contact.ts`.
- A new page starts from `templates/page.astro` and `templates/PAGE.css` and follows "Building a new page" in `design-system/implementation.md`.
- Use existing components as they are (`<Button>`, `<Card>`, `<SectionHead>`, `<PageHeader>`, `<Icon>`...). Never copy the header, footer, top bar, CTA, trust strip or project card markup into a page. If a page needs something the system lacks, add it to the system first (styles in `css/components/` with component tokens, an Astro component if pages share its markup, its spec, and a card in the Claude design system), then use it. Never solve it with one-off page CSS.
- Class names: `block`, `block-element`, `block--modifier`, `is-state` (see `design-system/implementation.md`).
- Accessibility: WCAG 2.2 AA. `python3 tools/a11y.py` must report 0 problems; new components get keyboard and screen-reader notes in their spec.
- Inner pages open with the `page-header` component. Page CSS only lays out components, with grid (`--grid-cols-*`, `--grid-split-*`), container (`--container-*`), measure (`--measure-*`) and space tokens.
- Keep the system current: after any change to tokens or components, run `python3 tools/prune_tokens.py`, `python3 tools/format_tokens.py`, `python3 tools/foundation_docs.py`, `python3 tools/token_reference.py`, then regenerate the Claude design system with `tools/ds_artifact/gen_tokens.py` and `gen_components.py` (which also writes `design-system/components/*.md`) and update it.

## Hard rules
- Do not redesign, restyle, reorder or remove anything visible without Usman's explicit approval. That includes layouts, copy, imagery, colours, type, spacing, section heights, container widths and the navigation.
- Standardise, don't redesign: a few-pixel inconsistency may be unified when there is a clear system reason. Report each such change with its screenshot diff. Intentional one-off layouts get their own styles or variants.
- Use tokens from `css/tokens.css` for every value. Never write a literal colour, size, space, radius, shadow, duration, easing, line length or grid template in `css/`, and never use a palette colour (`--color-gray-a6`, `--color-yellow-9`) outside `tokens.css`: use a role. Media queries use only the 9 tiers: 1360, 1200, 1080, 1000, 900, 760, 620, 480, 360. `python3 tools/lint_tokens.py` must report 0 problems.
- Colour: complete 12-step scales in the Radix/Geist structure (`design-system/foundations/color.md`): `gray`, `yellow`, `red`, each with an alpha twin (`gray-a1`...`gray-a12`), plus `black-a` and `white-a` overlays at fixed opacities. Every step has the same job in every scale: 1-2 backgrounds, 3-5 component backgrounds, 6-8 borders, 9-10 solid colour, 11-12 text. Brand anchors: gray-1 white, gray-2 Mist, gray-12 black, yellow-9 Bright Yellow, yellow-12 Dark Gold, red-11 error red. CSS uses roles only; a new need maps to a step by its job, and scales never grow past 12. The lint fails on an incomplete scale, an unclear step, a mismatched alpha twin or a moved brand anchor.
- Type: 10 sizes and no others (`design-system/foundations/typography.md`). Text in 2px steps: caption 14, body 16, lead 18. Headings on a 4px grid: heading-6 20, heading-5 24, heading-4 32, heading-3 48, heading-2 60, heading-1 72, display 88 at desktop, snapping to a multiple of 4 at every width. Every section heading is heading-2; headings inside a section are heading-3 or smaller. Use `--text-<role>-size`, never `--font-size-N`, and never add a size.
- Spacing, sizes, corners, shadows, motion: closed scales (`design-system/foundations/`). Never add a step to fit a design; move the design to the nearest step. Rhythm roles come first: eyebrow to heading `--space-eyebrow-gap` 16, heading to text `--space-heading-gap` 24, card title to text `--space-title-gap` 8, section head to content `--space-content-gap` 48, between cards `--space-card-gap` 16, between full-width rows of cards `--space-row-gap` 40, section padding `--space-section` 96 (desktop values). Buttons 48 or 40px; corners 24 outside, 16 inside, 12 on chips and small controls, 8 on badges.
- CSS architecture: CUBE CSS in cascade layers `tokens, base, composition, components, pages, utilities` (`design-system/implementation.md`). A page rule on a bare tag (`.x>p`) also hits components inside it: exclude them (`:not(.eyebrow)`); `python3 tools/rhythm.py` and `python3 tools/consistency.py` must report 0 problems. In a card, the title and its text share one width, and a picture is inset by `--card-media-inset` on every side (`.card-media` on its frame). Lay pages out with the composition primitives (`<Section>`, `<Stack>`, `<Cluster>`, `<AutoGrid>`, `<Switcher>`, `.grid`); add page CSS only for what they cannot express. New stylesheets are wrapped by `python3 tools/apply_layers.py`.
- Layer order: component token → semantic token → primitive. Add new tokens to the right layer with the naming in `design-system/foundations/tokens.md`, then run `python3 tools/format_tokens.py`.
- Components live once in `css/components/`. Never copy component CSS into a page file.
- Scripts are strict TypeScript: shared behaviour in `src/scripts/site.ts`, page behaviour in `src/scripts/pages/<page>.ts` (imported by the page in a `<script>` that Astro bundles), DOM helpers in `src/scripts/lib/dom.ts`. `npx tsc --noEmit` must pass. No inline scripts except JSON-LD and the cascade-layer statement.
- Styles are imported, not linked: global and component CSS by `src/layouts/Page.astro` (in cascade order), a component's own CSS by its `.astro` file, a page's CSS by the page. Fonts are self-hosted (`css/fonts.css`). Photos get `srcset`, `sizes` and loading from `src/data/image-plan.json`: rerun `python3 tools/image_plan.py` after a layout change.
- Production quality gates: `python3 tools/perf.py` (page weight and Core Web Vitals within `tools/budget.json`) and `python3 tools/sweep.py` (no sideways scroll or overflow at any width from 280 to 1920px) must pass.
- Brand: black and white, Mist `#F4F4F4` panels (one grey per panel), accents only Bright Yellow `#FFEB69` and Dark Gold `#3A341C`. Messina Sans only (300, 400, 600); its files are licensed, never commit them (`tools/fonts.mjs`). Sentence case; no all-caps labels; eyebrows are plain text. No arrows appended to button or link labels.
- Every pill has a light border (`--ring-control`, or `--ring-control-inverse` on black). No client logos on top of case card images.
- Text link hover colour matches the button hover background.
- Everything scales fluidly from 1440px to 280px; use `clamp()` tokens, media queries only for layout.

## Before you commit
1. `python3 tools/check.py` → lint 0 problems, accessibility 0 problems, functional 0 mismatches (it builds the site first). Review every screenshot and state difference side by side; `python3 tools/layout_diff.py /tmp/basesite . <page> <width>` names what moved. A difference must be intended and listed in `design-system/governance/exceptions.md`.
2. Update docs in `design-system/` (token changelog, component spec via `gen_components.py`, exceptions) and `CHANGELOG.md`; bump `VERSION` per `design-system/governance/contributing.md`.

The baseline is the latest `approved-*` tag (`check.py` checks it out to /tmp/basesite). Tag a new `approved-X.Y.Z` only after Usman approves the visual result, and add the same tag and commit to `design-system/governance/approved-baseline`, which `check.py` and CI use when tags are not available.

## Publishing
The built site (`dist/`) is also published as a public Claude artifact titled "Synq — Design, engineering and growth partner for startups". Republish with `shared_live: "public"` and that `artifact_title`. Case-study client details stay as placeholders until Usman confirms them.

## Where things are
- Tokens: `css/tokens.css` (source), `tokens/tokens.json` and `tokens/synq.tokens.json` (W3C DTCG export, `python3 tools/dtcg.py`)
- Engineering: `docs/architecture.md`, `docs/deployment.md`
- Search and content: `docs/search-and-content.md` (page types, metadata, structured data, links), `src/data/search-map.json` (one topic per page), `python3 tools/seo_audit.py`. Every new page follows it and is added to the map
- Docs: `design-system/README.md`
- Known exceptions and consolidation candidates: `design-system/governance/exceptions.md`
