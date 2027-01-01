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
service: { label: "Next.js development", href: "/services/nextjs-development" }
sources:
  - { name: "web.dev: Rendering on the web", url: "https://web.dev/articles/rendering-on-the-web" }
  - { name: "Vercel: How Google handles JavaScript throughout the indexing process", url: "https://vercel.com/blog/how-google-handles-javascript-throughout-the-indexing-process" }
  - { name: "Astro documentation: Islands architecture", url: "https://docs.astro.build/en/concepts/islands/" }
updated: "2026-12-31"
---

The alternative is client-side rendering. There the browser receives an almost empty page, downloads JavaScript and builds the content itself. That works well for app screens and badly for pages that need to be found.

```short
# In short
The server sends **a finished page**, so people and crawlers can read it at once.
Use it for content that changes with every visit. Static is simpler for the rest.
If a price only appears through JavaScript, some systems never see it.
```

## Why does server-side rendering matter?

It decides what a visitor or a crawler sees first. With SSR the text is in the first response. With client rendering it appears after the script has loaded and run, which takes longest on the phones and connections that can least afford it.

Not every crawler waits for that script either. Google renders JavaScript before indexing. Many other crawlers, including those of AI assistants, may only read the HTML they are given. If your prices only exist in JavaScript, assume that some systems never see them.

```flow
# What happens with server-side rendering
Request | Someone opens the page.
Build | The server collects the data and writes the HTML.
Show | The text appears with the first response.
Activate | A little JavaScript makes the buttons work.
```

With client rendering, the second step moves to the visitor's phone. The page stays empty until the script has arrived, started and fetched its data.

## SSR, SSG or CSR: which one do you need?

| | SSR | SSG | CSR |
|---|---|---|---|
| Built | On each request | Once, before anyone visits | In the browser |
| Content | Always current | As of the last build | Always current |
| Server work | Yes, on every visit | None | Little |
| Suits | Search results, stock, personal pages | Marketing, docs, blogs | Screens behind a login |

Google's web.dev team [recommends server or static rendering](https://web.dev/articles/rendering-on-the-web) over an approach that sends a page and then rebuilds all of it in the browser.

```stats
# How long Google waited before it rendered a page
10 s | for half of the pages
3 hours | at most, for nine out of ten
18 hours | for the slowest one in a hundred
^ [Vercel](https://vercel.com/blog/how-google-handles-javascript-throughout-the-indexing-process), more than 100,000 Googlebot visits, mostly on nextjs.org. Rounded.
```

So Google does read JavaScript pages, and usually soon. In that study every HTML page was rendered. The point is about everyone else: a crawler that doesn't run scripts gets the empty page, however long it waits.

## What is hydration?

Hydration is the step where JavaScript attaches itself to HTML that came from the server, so buttons start to work. It can go wrong in a way people notice: the page looks ready, but nothing happens when they tap. Sending less JavaScript, or activating only the parts that need it, avoids most of the problem.

## Which pages should be rendered how?

| Page | Good choice | Why |
|---|---|---|
| Homepage, pricing, blog | Static | The same for everyone |
| Search results | Server | Different for each query |
| Stock and live prices | Server | Wrong after a minute |
| Account and settings | Client or server | Only one person sees them |
| Editor or dashboard | Client | Many changes without a new page |

One page can mix them. Frameworks such as Astro can send a static page and let [the server fill in one part](https://docs.astro.build/en/concepts/islands/) later, for example the name of the person who is signed in.

## How can you check how your site is rendered?

Open the page, choose "View page source" in your browser and search for a sentence you can see on the screen. If it isn't in the source, it was added by JavaScript. Do the same for your pricing page and your most important product page.

```pair
+ Good signs in the page source
Your headline and prices are there as text
Links are normal links with an address
The description matches the page
- Warning signs
An almost empty body and one large script
"Loading..." where the content should be
Prices are missing
```

## How does Synq handle rendering?

Synq chooses per page. Marketing pages are static, pages that change by the minute or by the visitor are rendered on the server, and browser rendering stays inside the product. In both Astro and Next.js these can live in one project. See [Next.js development](/services/nextjs-development).

## Common questions about server-side rendering

### Is SSR better for SEO than client rendering?

Usually yes. Google can render JavaScript, but server HTML is faster to process and also reaches crawlers that don't run scripts.

### Is SSR slower than a static page?

A little, because the server has work to do on each visit. Caching closes most of the gap.

### Does React support server-side rendering?

Yes, most often through a framework such as Next.js. Astro can also render React components to HTML on the server.
