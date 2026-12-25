# Working on synq.design (instructions for Claude)

The approved design is final. Your job is to keep it consistent, not to reinterpret it.

The approved website is the version Usman finalised from 17 to 24 December 2026: homepage headline "Design that turns attention into revenue.", nav Work, Services, Testimonials, Why Synq, Process, FAQ, Contact. The 24 December redesign ("From first pixel to production code.") is superseded; never use it or the tag `superseded-dec24-homepage` as a starting point. If you are unsure which version is approved, stop and ask Usman.

## The design system is the only way to build
- Every page, section and component is built from the Synq design system: `css/tokens.css`, `css/components/` and the docs in `design-system/`. The browsable version with live previews is the Claude design system "Synq": https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm. Read its README before designing.
- A new page starts from `templates/page.html` and `templates/PAGE.css` and follows "Building a new page" in `design-system/implementation.md`.
- Use existing components as they are. If a page needs something the system lacks, add it to the system first (a component in `css/components/` with component tokens, its doc, and a card in the Claude design system), then use it. Never solve it with one-off page CSS.
- Keep the system current: after any change to tokens or components, run `python3 tools/prune_tokens.py`, `python3 tools/format_tokens.py`, `python3 tools/token_reference.py`, then regenerate the Claude design system with `tools/ds_artifact/gen_tokens.py` and `gen_components.py` and update it.

## Hard rules
- Do not redesign, restyle, reorder or remove anything visible without Usman's explicit approval. That includes layouts, copy, imagery, colours, type, spacing, section heights, container widths and the navigation.
- Standardise, don't redesign: a few-pixel inconsistency may be unified when there is a clear system reason. Report each such change with its screenshot diff. Intentional one-off layouts get their own styles or variants.
- Use tokens from `css/tokens.css` for every value. Never write a literal colour, size, space, radius, shadow, duration or easing in `css/`. Media queries use only the 9 tiers: 1360, 1200, 1080, 1000, 900, 760, 620, 480, 360.
- Layer order: component token → semantic token → primitive. Add new tokens to the right layer with the naming in `design-system/foundations/tokens.md`, then run `python3 tools/format_tokens.py`.
- Components live once in `css/components/`. Never copy component CSS into a page file.
- Shared JS goes in `js/site.js`; page JS in `js/pages/`. No inline scripts except JSON-LD.
- Brand: black and white, Mist `#F4F4F4` panels (one grey per panel), accents only Bright Yellow `#FFEB69` and Dark Gold `#3A341C`. Geist only. Sentence case; no all-caps labels; eyebrows are plain text. No arrows appended to button or link labels.
- Text link hover colour matches the button hover background.
- Everything scales fluidly from 1440px to 280px; use `clamp()` tokens, media queries only for layout.

## Before you commit
1. `python3 tools/snap.py . /tmp/after && python3 tools/diff.py /tmp/base /tmp/after` → expect `TOTAL differing: 0` unless the change is intended; review any difference side by side.
2. `python3 tools/functional.py /tmp/basesite .` and `python3 tools/states.py /tmp/basesite .` → 0 mismatches.
3. Update docs in `design-system/` (token changelog, component doc, exceptions) and `CHANGELOG.md`; bump `VERSION` per `design-system/governance/contributing.md`.

Baseline: `git worktree add /tmp/basesite approved-3.0.0` (or the last approved tag) then `python3 tools/snap.py /tmp/basesite /tmp/base`.

## Publishing
The site is also published as a public Claude artifact titled "Synq — Design and engineering partner for fast-growing startups". Republish with `shared_live: "public"` and that `artifact_title`. Case-study client details stay as placeholders until Usman confirms them.

## Where things are
- Tokens: `css/tokens.css` (source), `tokens/tokens.json` (generated)
- Docs: `design-system/README.md`
- Known exceptions and consolidation candidates: `design-system/governance/exceptions.md`
