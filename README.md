# synq.design

Website and design system for **Synq**, the design and engineering partner for fast-growing startups.

## Pages

| Page | File |
|---|---|
| Home | `index.html` |
| Intro call (cal.com booking) | `intro.html` |
| Contact (two-step enquiry) | `contact.html` |
| Work | `work.html` |
| Case study: Compound | `case-compound.html` |

Static HTML, CSS and vanilla JS. No build step: open `index.html` or serve the folder (`python3 -m http.server`). The production build will move to Astro on Cloudflare (see `design-system/implementation.md`).

## Design system

The approved site is the 17–24 December 2026 version (homepage "Design that turns attention into revenue."). Everything visual is driven by tokens in [`css/tokens.css`](css/tokens.css) and documented in [`design-system/`](design-system/README.md).

- Black and white UI, Mist `#F4F4F4` panels, accents Bright Yellow `#FFEB69` and Dark Gold `#3A341C`
- Geist, sentence case, fluid from 1440px to 280px
- Three token layers: primitive → semantic → component (535 tokens)
- 18 components: top bar, header, button, badge, tag, toggle, accordion, link, section head, card, field, choice group, eyebrow, text styles, trust strip, project card, CTA, footer
- Browsable with live previews in the Claude design system: https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm
- New pages start from `templates/page.html`

## Structure

```
css/tokens.css  base.css  layout.css  motion.css
css/components/*.css    css/pages/*.css
js/site.js              js/pages/*.js
tokens/tokens.json      design-system/      tools/
```

## Checks

Python 3 + Playwright (Chromium):

```bash
python3 tools/snap.py . /tmp/after && python3 tools/diff.py /tmp/base /tmp/after
python3 tools/functional.py /tmp/basesite .
python3 tools/states.py /tmp/basesite .
```

See [`design-system/governance/contributing.md`](design-system/governance/contributing.md) for branches, versioning and the change process.

Design system version: see [`VERSION`](VERSION) and [`CHANGELOG.md`](CHANGELOG.md).
