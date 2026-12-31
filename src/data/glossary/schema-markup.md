---
term: Schema markup
lines: ["What is", "schema markup?"]
title: "What is schema markup? Structured data explained | Synq"
description: "Schema markup tells search engines what a page is about in a format they can read. Which types a startup site needs and what it can't do for you."
lede: "Schema markup labels the facts on a page so a machine doesn't have to guess. Here is what it does, what it doesn't and which types you need."
definition: "Schema markup is code that describes the content of a web page in the shared vocabulary of schema.org, so search engines can tell a product, an article or a company apart."
category: search
related: [answer-engine-optimization, ai-overviews, e-e-a-t, llms-txt]
service: { label: "SEO and AEO service", href: "/services#seo-aeo" }
sources:
  - { name: "Google Search Central: Introduction to structured data", url: "https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data" }
  - { name: "Google Search Central: Optimizing your website for generative AI features", url: "https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" }
  - { name: "Schema.org: DefinedTerm", url: "https://schema.org/DefinedTerm" }
updated: "2026-12-31"
---

It is also called structured data. Visitors never see it. A pricing page shows "$49 per month" to a person, and the markup tells a machine that 49 is a price, the currency is US dollars and it belongs to this product.

## Why does schema markup matter?

Its proven use is rich results: search listings with extra details such as prices, breadcrumbs or cook times. Google [publishes examples](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) from large sites. Rotten Tomatoes measured a 25% higher click-through rate on pages with structured data, and Nestlé an 82% higher rate on pages shown as rich results.

Its quieter use is identity. Markup can state that your website, your LinkedIn page and your founder all belong to one organization, which helps when your name is shared with others.

## Does schema markup help with AI answers?

Not directly, at least at Google. Its documentation says structured data [isn't required for generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) and that no special type exists for them. Good markup keeps your facts consistent, but it won't make a vague page quotable.

## Which types does a startup website need?

| Type | Where it goes |
|---|---|
| Organization | Homepage, once, with logo and profiles |
| WebSite | Homepage |
| BreadcrumbList | Every page below the homepage |
| Article | Blog posts, guides, case studies |
| SoftwareApplication or Product | Product and pricing pages |
| Service | Service pages |

## What should you check before you publish it?

- The format is JSON-LD, the one Google recommends.
- Everything in the markup is also visible on the page. Marking up hidden facts breaks Google's guidelines.
- Prices, names and dates come from the same source as the page, so they can't drift apart.
- It passes Google's Rich Results Test.
- There are no ratings you wrote about yourself. Google doesn't show stars for them.

## How does Synq handle schema markup?

Synq generates markup from the same data that fills the page, so a changed price changes in both places at once. One record describes the company and every page points to it. It comes with every [website we design and build](/services/website-design).

## Common questions about schema markup

### Is schema markup a ranking factor?

No. It makes a page eligible for richer listings and easier to understand. Google doesn't rank a page higher because it has markup.

### JSON-LD, Microdata or RDFa?

Google reads all three and recommends JSON-LD, because it sits in one block apart from the visible text and is easier to maintain.

### Do I still need FAQ markup?

Not for search listings. Google stopped showing FAQ rich results in 2026. Questions and answers are still worth writing for the people who have them.
