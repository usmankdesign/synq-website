---
term: llms.txt
lines: ["What is an", "llms.txt file?"]
title: "What is llms.txt, and do you need one? | Synq"
description: "llms.txt is a proposed file that summarizes a website for AI tools. Who reads it, what the data shows and when it is worth adding."
lede: "llms.txt is a short guide to your website written for AI tools. The idea is good, the evidence is thin. Here is an honest look."
definition: "llms.txt is a proposed standard: a plain Markdown file at the root of a website that summarizes the site and links to its most important pages for AI tools."
category: search
related: [answer-engine-optimization, schema-markup, ai-agent, model-context-protocol]
service: { label: "SEO and AEO service", href: "/services#seo-aeo" }
sources:
  - { name: "llmstxt.org: The /llms.txt file", url: "https://llmstxt.org/" }
  - { name: "Ahrefs: We analyzed 137K sites (June 2026)", url: "https://ahrefs.com/blog/llmstxt-study/" }
  - { name: "Google Search Central: Optimizing your website for generative AI features", url: "https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" }
updated: "2026-12-31"
---

Jeremy Howard proposed it in September 2024. The reasoning was simple: web pages are full of menus, scripts and layout, and a language model has limited room. One clean file could tell it what the site is and where the good parts are.

## What goes in an llms.txt file?

The [proposal](https://llmstxt.org/) requires only one thing: a heading with the name of the site or project. In practice a useful file has a one-sentence summary, a few facts that are often asked for, such as prices or supported platforms, and a list of links with a short note on each.

It is written in Markdown and lives at yoursite.com/llms.txt.

## Does anyone read llms.txt?

Rarely. Ahrefs studied 137,210 domains and found that 28% had the file, but [97% of those files got no requests at all](https://ahrefs.com/blog/llmstxt-study/) in May 2026. Of the requests that did come, 19.5% were from AI bots.

Google is clear as well: Search [ignores the file](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), and it neither helps nor hurts your visibility there.

## When is llms.txt worth adding?

- You publish documentation or an API that developers use with AI coding tools. This is where the format is most useful.
- People paste your site into an assistant and you want them to have one clean file to give it.
- It can be generated from your content, so it never goes out of date.

If none of these apply, spend the hour on your pricing page instead.

## llms.txt, robots.txt or sitemap.xml?

| File | Tells machines | Respected by |
|---|---|---|
| robots.txt | What they may crawl | Search engines and most AI crawlers |
| sitemap.xml | Which pages exist and when they changed | Search engines |
| llms.txt | What the site is about, in words | A few tools, by choice |

If AI visibility is the goal, robots.txt matters far more. A blocked crawler can't read anything else you prepared.

## How does Synq handle llms.txt?

Synq adds an llms.txt to the sites it builds, because it takes little time and gives people a clean summary to share with an assistant. We don't sell it as an AI ranking tool, and it never replaces work on the pages themselves. The parts that do matter are in our [SEO and AEO service](/services#seo-aeo).

## Common questions about llms.txt

### Is llms.txt an official web standard?

No. It is a community proposal. No standards body has adopted it and no large search engine requires it.

### Will llms.txt get us cited by ChatGPT?

There is no evidence that it does. Being crawlable, specific and well sourced has far more support.

### Can llms.txt block AI training?

No. It only describes your site. To ask crawlers to stay away, use robots.txt with the name of each crawler, for example GPTBot for OpenAI's training.
