---
term: Server-side rendering
abbr: SSR
lines: ["What is server-side", "rendering (SSR)?"]
title: "What is server-side rendering (SSR)? SSR vs CSR vs SSG | Synq"
description: "Server-side rendering builds a page's HTML on the server for each request. How it differs from static and client rendering and when to use it."
lede: "Where a page is built decides how fast it appears and who can read it. Here is server-side rendering in plain words."
definition: "Server-side rendering (SSR) means a server builds the HTML of a page when it is requested and sends it ready to read, instead of leaving that work to JavaScript in the browser."
category: website
related: [static-site-generator, astro, core-web-vitals, headless-cms]
service: { label: "custom development", href: "/services#custom-development" }
sources:
  - { name: "web.dev: Rendering on the web", url: "https://web.dev/articles/rendering-on-the-web" }
  - { name: "Vercel: How Google handles JavaScript throughout the indexing process", url: "https://vercel.com/blog/how-google-handles-javascript-throughout-the-indexing-process" }
updated: "2026-12-31"
---

The alternative is client-side rendering. There the browser receives an almost empty page, downloads JavaScript and builds the content itself. That works well for app screens and badly for pages that need to be found.

## Why does server-side rendering matter?

It decides what a visitor or a crawler sees first. With SSR the text is in the first response. With client rendering it appears after the script has loaded and run, which takes longest on the phones and connections that can least afford it.

Not every crawler waits for that script either. Google renders JavaScript before indexing. Many other crawlers, including those of AI assistants, may only read the HTML they are given. If your prices only exist in JavaScript, assume that some systems never see them.

## SSR, SSG or CSR: which one do you need?

| | SSR | SSG | CSR |
|---|---|---|---|
| Built | On each request | Once, before anyone visits | In the browser |
| Content | Always current | As of the last build | Always current |
| Server work | Yes, on every visit | None | Little |
| Suits | Search results, stock, personal pages | Marketing, docs, blogs | Screens behind a login |

Google's web.dev team [recommends server or static rendering](https://web.dev/articles/rendering-on-the-web) over an approach that sends a page and then rebuilds all of it in the browser.

## What is hydration?

Hydration is the step where JavaScript attaches itself to HTML that came from the server, so buttons start to work. It can go wrong in a way people notice: the page looks ready, but nothing happens when they tap. Sending less JavaScript, or activating only the parts that need it, avoids most of the problem.

## How can you check how your site is rendered?

Open the page, choose "View page source" in your browser and search for a sentence you can see on the screen. If it isn't in the source, it was added by JavaScript. Do the same for your pricing page and your most important product page.

## How does Synq handle rendering?

Synq chooses per page. Marketing pages are static, pages that change by the minute or by the visitor are rendered on the server, and browser rendering stays inside the product. In both Astro and Next.js these can live in one project. See [custom development](/services#custom-development).

## Common questions about server-side rendering

### Is SSR better for SEO than client rendering?

Usually yes. Google can render JavaScript, but server HTML is faster to process and also reaches crawlers that don't run scripts.

### Is SSR slower than a static page?

A little, because the server has work to do on each visit. Caching closes most of the gap.

### Does React support server-side rendering?

Yes, most often through a framework such as Next.js. Astro can also render React components to HTML on the server.
