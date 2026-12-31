---
term: Core Web Vitals
lines: ["What are", "Core Web Vitals?"]
title: "What are Core Web Vitals? LCP, INP and CLS explained | Synq"
description: "Core Web Vitals are Google's three measures of page experience: loading, response and stability. The targets, common causes and how to fix them."
lede: "Three numbers describe how a page feels to use: how fast it loads, how fast it reacts and whether it jumps around."
definition: "Core Web Vitals are three metrics from Google that measure the real experience of using a web page: loading (LCP), responsiveness (INP) and visual stability (CLS)."
category: search
related: [server-side-rendering, static-site-generator, astro, conversion-rate-optimization]
service: { label: "website design service", href: "/services/website-design" }
sources:
  - { name: "web.dev: How the Core Web Vitals thresholds were defined", url: "https://web.dev/articles/defining-core-web-vitals-thresholds" }
  - { name: "web.dev: Web Vitals", url: "https://web.dev/articles/vitals" }
updated: "2026-12-31"
---

They are measured on real visits, not only in a test. That makes them hard to fake: a page can score well on a fast laptop in an office and still fail for people on mid-range phones.

## What are the targets for Core Web Vitals?

A page passes when at least 75% of visits [meet the "good" threshold](https://web.dev/articles/defining-core-web-vitals-thresholds) for all three.

| Metric | Measures | Good | Poor |
|---|---|---|---|
| LCP (Largest Contentful Paint) | When the main content appears | 2.5 seconds or less | Over 4 seconds |
| INP (Interaction to Next Paint) | How fast the page reacts to a tap or click | 200 ms or less | Over 500 ms |
| CLS (Cumulative Layout Shift) | How much the layout jumps | 0.1 or less | Over 0.25 |

INP replaced an older metric, First Input Delay, in March 2024.

## Why do Core Web Vitals matter for a startup site?

They describe the first impression of everyone who arrives from an ad, a post or a search. A slow page is paid for twice, once for the click and once for the visitor who leaves. Google also uses them in ranking, but relevance counts for much more. Speed decides between two good pages and doesn't rescue a weak one.

## What usually causes poor scores?

- **LCP:** a large hero picture or video, fonts that load late, or content that waits for JavaScript.
- **INP:** too many third-party scripts. Chat widgets, tag managers and heatmaps add up.
- **CLS:** pictures without fixed dimensions, late banners and fonts that swap to a different width.

Most of these are decisions made in design and marketing, not bugs. A video background is a choice with a price.

## How do you measure them?

Start with PageSpeed Insights, which shows both real visitor data and a lab test. If your site is new, it may have no real data yet, so use the lab result as a guide. Search Console groups your pages by status, which helps to find a template that fails everywhere.

## How does Synq handle Core Web Vitals?

Synq sets a weight limit for pages before design starts and checks it on every change, so a page can't slowly get heavier. Marketing sites ship as static HTML with very little JavaScript, pictures come in the size each screen needs and third-party scripts have to justify themselves. It is part of how we [design and build websites](/services/website-design).

## Common questions about Core Web Vitals

### Do I need a perfect Lighthouse score?

No. Lighthouse is a lab test. Passing Core Web Vitals with real visitors is the goal, and a score of 100 on your own computer doesn't prove it.

### How long until improvements show?

The real visitor data covers a rolling 28 days, so allow about a month before the report fully reflects a fix.

### Can a no-code site pass?

Yes. Webflow and Framer sites can pass if pictures, animations and embeds are kept under control. The platform matters less than what is put on the page.
