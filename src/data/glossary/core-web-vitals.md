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
  - { name: "Web Almanac 2025: Performance", url: "https://almanac.httparchive.org/en/2025/performance" }
updated: "2026-12-31"
---

They are measured on real visits, not only in a test. That makes them hard to fake: a page can score well on a fast laptop in an office and still fail for people on mid-range phones.

```short
# In short
Three measures: **how fast it loads, how fast it reacts, whether it jumps**.
Three out of four visits must be good, on phones and on computers.
Pictures, third-party scripts and late banners cause most problems.
```

## What are the targets for Core Web Vitals?

A page passes when at least 75% of visits [meet the "good" threshold](https://web.dev/articles/defining-core-web-vitals-thresholds) for all three.

| Metric | Full name | What it measures | Target |
|---|---|---|---|
| LCP | Largest Contentful Paint | When the main content appears | 2.5 seconds or less |
| INP | Interaction to Next Paint | How fast the page reacts to a tap or click | 200 milliseconds or less |
| CLS | Cumulative Layout Shift | How much the layout jumps | 0.1 or less |

INP replaced an older metric, First Input Delay, in March 2024.

```scale
# Where good ends and poor begins
LCP | when the main content appears | 2.5 s | 4 s
INP | how fast the page reacts | 200 ms | 500 ms
CLS | how much the layout jumps | 0.1 | 0.25
^ Thresholds from [web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds), measured at the 75th percentile of visits.
```

## How many websites pass Core Web Vitals?

Fewer than half on phones. The Web Almanac, a yearly study of millions of sites, found that [48% of sites passed on mobile](https://almanac.httparchive.org/en/2025/performance) and 56% on desktop in 2025.

```chart
# Share of websites with a good score on phones
CLS, stability | 81 | 81%
INP, reaction | 77 | 77%
*LCP, loading | 62 | 62%
max: 100
^ [Web Almanac 2025](https://almanac.httparchive.org/en/2025/performance). A site has to be good at all three to pass.
```

Loading is where most sites fail, so start there.

## Why do Core Web Vitals matter for a startup site?

They describe the first impression of everyone who arrives from an ad, a post or a search. A slow page is paid for twice, once for the click and once for the visitor who leaves. Google also uses them in ranking, but relevance counts for much more. Speed decides between two good pages and doesn't rescue a weak one.

## What usually causes poor scores?

- **LCP:** a large hero picture or video, fonts that load late, or content that waits for JavaScript.
- **INP:** too many third-party scripts. Chat widgets, tag managers and heatmaps add up.
- **CLS:** pictures without fixed dimensions, late banners and fonts that swap to a different width.

Most of these are decisions made in design and marketing, not bugs. A video background is a choice with a price.

| Problem | First thing to try |
|---|---|
| Slow LCP | Give the main picture the right size, and don't load it late |
| Slow INP | Remove third-party scripts nobody uses |
| High CLS | Set width and height on every picture and embed |
| All three on one template | Fix the template, not single pages |

The first row hides a frequent mistake. Loading pictures late is good advice for everything further down and bad advice for the one at the top, which is usually the LCP element.

## How do you measure them?

Start with PageSpeed Insights, which shows both real visitor data and a lab test. If your site is new, it may have no real data yet, so use the lab result as a guide. Search Console groups your pages by status, which helps to find a template that fails everywhere.

There are two kinds of data, and mixing them up leads to wrong conclusions.

```pair
+ Field data: real visits
What Google uses
Shows real phones and connections
Needs enough visitors
Search Console, PageSpeed Insights
+ Lab data: a test on one machine
Good for finding the cause
Works before launch
Can't measure INP without a person
Lighthouse, browser tools
```

Because Lighthouse loads a page without touching it, web.dev suggests looking at [Total Blocking Time](https://web.dev/articles/vitals) there as a stand-in for INP.

## How does Synq handle Core Web Vitals?

Synq sets a weight limit for pages before design starts and checks it on every change, so a page can't slowly get heavier. Marketing sites ship as static HTML with very little JavaScript, pictures come in the size each screen needs and third-party scripts have to justify themselves. It is part of how we [design and build websites](/services/website-design).

## Common questions about Core Web Vitals

### Do I need a perfect Lighthouse score?

No. Lighthouse is a lab test. Passing Core Web Vitals with real visitors is the goal, and a score of 100 on your own computer doesn't prove it.

### How long until improvements show?

The real visitor data covers a rolling 28 days, so allow about a month before the report fully reflects a fix.

### Can a no-code site pass?

Yes. Webflow and Framer sites can pass if pictures, animations and embeds are kept under control. The platform matters less than what is put on the page.
