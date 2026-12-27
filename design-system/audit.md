# Audit of the approved site

Audited: 25 December 2026. Baseline commit `9197e5c` "Restore approved website".

## Identifying the approved version

Three homepages exist in the project history:

| | Homepage | When | Status |
|---|---|---|---|
| A | "Design that turns attention into revenue" with Services, Work, Pricing, Compare, Guides nav | before 16 Dec | Early prototype |
| **B** | **"Design that turns attention into revenue." with Work, Services, Testimonials, Why Synq, Process, FAQ, Contact nav** | **17–24 Dec, refined with Usman** | **Approved (confirmed by Usman)** |
| C | "From first pixel to production code." | 24 Dec redesign | Superseded |

B was recovered from the snapshot saved immediately before the 24 December redesign. That redesign changed only the homepage and the order of the navigation on the other four pages (it moved Process before Why Synq and Testimonials). The other pages' content, CSS and scripts were otherwise untouched (their inline scripts are byte-identical to the pre-redesign versions), so restoring B meant restoring the homepage and the original navigation order everywhere.

## Pages

| Page | File | Sections |
|---|---|---|
| Home | `index.html` | Hero with image pills, slideshow and proof card · About Synq statement · Selected work · How we help (services) · Testimonials · One senior team · Why Synq · Synq vs the alternatives · How startups work with us · FAQ · CTA |
| Intro call | `intro.html` | Booking hero with cal.com embed (`usmanqureshi/30min`), trust strip |
| Contact | `contact.html` | Two-step project enquiry, client quotes, trust strip |
| Work | `projects.html` | Filterable project grid, CTA |
| Case study | `case-compound.html` | Compound: overview, details panel, results, testimonial, CTA |

Viewports audited: 1440, 1024, 768, 390 and 320px.

## Findings

### Structure
- All CSS sat in inline `<style>` blocks: **177,507 bytes, 2,183 rule blocks** across five pages, with the base reset, header, footer, top bar, buttons and eyebrows copied into every page.
- Contact-page rules had been pasted into the Work and case-study pages, and project-card rules were duplicated on the case study.
- **186 rules matched nothing** on any page.
- JavaScript was inline. Header, mobile nav, reveal, nav indicator, CTA parallax and location clocks were repeated on every page with small differences (the homepage revealed `.cv`/`.code` elements and used an 8% bottom margin, the other pages did not).

### Values
- **13 hex colours**, five of them brand colours (`#000`, `#fff`, Mist `#F4F4F4`, Bright Yellow `#FFEB69`, Dark Gold `#3A341C`); the rest near-whites and near-blacks used in illustrations plus one error red. Transparency came from `rgba()` of black, white and yellow.
- **86 distinct font-size declarations**, which reduce to 77 size values. Nine are near-duplicates: same minimum and maximum, slightly different slope.
- **237 distinct padding, margin and gap declarations.**
- **22 breakpoint values**, from 1340px to 340px, with 900px the main break. 359px and 360px were both used.
- 18 radius values; 26px card and 18px button radii dominate. `99px` and `999px` were both used for pills.

### Bugs found
- With **reduced motion** turned on, the hero headline stayed hidden: the reduced-motion rule stopped the headline's slide-up animation, which left each line translated below its mask. Fixed in 2.0.0.

### Behaviour
Header shrinks after 8px and hides on scroll down; sliding nav indicator with scroll spy on the homepage; reveal on scroll; hero slideshow with progress bars and pause; custom cursor over case media; services rows with footer deep links (`data-svc`); testimonial accordion; count-up stats; image swaps; proof-card hover; FAQ accordion; Work filter; two-step contact form; case-study table of contents; live location clocks.
