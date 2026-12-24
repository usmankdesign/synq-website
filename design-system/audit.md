# Audit of the approved site

Audited: 24 December 2026, baseline commit `ac958d2` (the approved prototype, unchanged).

## Scope

| Page | File | Purpose |
|---|---|---|
| Home | `index.html` | Positioning, services, work, testimonials, process, FAQ, CTA |
| Intro call | `intro.html` | Booking page with cal.com embed (`usmanqureshi/30min`) |
| Contact | `contact.html` | Two-step project enquiry form |
| Work | `work.html` | Filterable project grid and CTA |
| Case study | `case-compound.html` | Compound case study: overview, results, testimonial |

Viewports audited: 1440, 1024, 768, 390 and 320px (plus the 280px fold width during the earlier fluid pass).

## What we found

### Structure
- All CSS lived in inline `<style>` blocks: **194,689 bytes, 2,414 rules** across five pages.
- Header, footer, top bar, buttons and eyebrows were copied into every page, with small drifts between copies.
- Contact-page rules had been pasted into `work.html` and `case-compound.html`; project-card rules were duplicated on the case study.
- **460 rules were dead**, most of them in the homepage from sections removed in the December redesign (375 of 865 homepage rules matched nothing).
- JavaScript was inline per page, with the header, mobile nav, reveal and clock logic repeated.

### Values
- **13 distinct hex colours**, of which only five are design colours: `#000`, `#fff`, `#F4F4F4` (Mist), `#FFEB69` (Bright Yellow) and `#3A341C` (Dark Gold). The rest were near-whites and near-blacks (`#0d0d0d`, `#111`, `#ddd`, `#e6e6e6`, `#e9e9e9`, `#ececec`, `#eee`) plus one error red (`#c4321e`). Most transparency came from `rgba()` of black, white and yellow.
- **114 distinct font sizes**, mostly `clamp()` expressions from the fluid pass. Several are near-duplicates (see [governance/exceptions.md](governance/exceptions.md)).
- **158 distinct spacing values** for padding, margin and gap.
- **24 to 26 breakpoint values** in media queries. The most used are 900, 980, 620, 760, 1100, 360, 420 and 440px.
- Radius: 18 values, with 26px as the card radius and 18px as the button radius.

### Behaviour
- Header shrinks on scroll (`.sc`) and hides on scroll down (`.hide`).
- Navigation has a sliding indicator; the homepage adds scroll spy.
- Reveal-on-scroll (`.rv` → `.rv.in`) on most sections.
- Live location clocks in the footer.
- Homepage: services rows with footer deep links, FAQ accordion, work hover preview, design-to-code stage.
- Contact: two-step form with client-side validation. Work: filter chips. Case study: table-of-contents spy and cover drift.

## What was kept
Everything visible. Each consolidation was checked against baseline screenshots of all 25 page/width combinations and kept only when the difference was zero pixels.

## What was flagged but not changed
Near-duplicate type and spacing tokens, the number of breakpoints, a `!important` eyebrow gap lock and a few page-only compositions. These are visual decisions, so they are listed as consolidation candidates for Usman to approve, not changed silently.
