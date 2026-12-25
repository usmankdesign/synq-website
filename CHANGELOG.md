# Changelog

All notable changes to the Synq website and design system. Versions follow `design-system/governance/contributing.md`.

## 2.0.0 · 2026-12-25

Restores the approved website and rebuilds the design system on it.

- **Restored** the approved homepage ("Design that turns attention into revenue.") and the original nav order (Work, Services, Testimonials, Why Synq, Process, FAQ, Contact) on all pages. The 24 December redesign is superseded (tag `superseded-dec24-homepage`).
- Rebuilt the system on the restored site: 557 tokens (502 primitive, 31 semantic, 24 component), nine shared components, homepage sections documented, shared JS runtime.
- 186 unused CSS rules removed; CSS down from 177.5 KB inline to 129.1 KB in cacheable files.
- Standardised seven near-duplicate font sizes, a duplicate pill radius and a 359/360px breakpoint (changes of 0.2–8px, listed in the QA report).
- Fixed: the hero headline was invisible with reduced motion on.
- Reveal-on-scroll timing is now the same on every page.
- QA captures now show entrance animations at their end state and freeze the slideshow and timers.

## 1.0.0 · 2026-12-25 (superseded)

Built on the 24 December homepage redesign by mistake. Kept for reference under the tag `superseded-dec24-homepage`; do not use as a baseline.
