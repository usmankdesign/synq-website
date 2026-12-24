# Roadmap

Ordered by value. Items marked *visual* need Usman's approval.

1. **Astro on Cloudflare build.** Turn components into `.astro` components using the mapping in `implementation.md`; run the screenshot suite against it.
2. **Figma variables.** Import `tokens/tokens.json` into a Synq Figma library so design and code share one set of names.
3. **Type and spacing consolidation** (*visual*, C1–C3 in `exceptions.md`). Fold fluid primitives into role tokens.
4. **Breakpoint tiers** (*visual*, C4). Move media queries to the four named tiers.
5. **Radius and duration scales** (*visual*, C5–C6).
6. **Case study template.** Extract the case-study page into a content-driven template for future projects.
7. **Homepage illustration tokens.** Give the `.ui-*` mockup styles their own small token set.
8. **Automated CI.** Run `snap.py`/`diff.py`, `functional.py` and `states.py` on pull requests (GitHub Actions with Playwright).
9. **Dark sections audit.** Formalise an inverse theme from the footer, CTA and top bar for future dark pages.
