---
term: Static site generator
abbr: SSG
lines: ["What is a static", "site generator?"]
title: "What is a static site generator (SSG)? | Synq"
description: "A static site generator builds every page as an HTML file before anyone visits. Why it is fast, cheap and safe, and where its limits are."
lede: "Static sites do the work once, at build time, instead of on every visit. Here is what that buys you and when it gets in the way."
definition: "A static site generator (SSG) is a tool that turns content and templates into finished HTML files ahead of time, so a server only has to hand them over when someone visits."
category: website
related: [astro, server-side-rendering, headless-cms, core-web-vitals]
service: { label: "Astro development", href: "/services#astro-development" }
sources:
  - { name: "web.dev: Rendering on the web", url: "https://web.dev/articles/rendering-on-the-web" }
  - { name: "Astro documentation: Why Astro?", url: "https://docs.astro.build/en/concepts/why-astro/" }
updated: "2026-12-31"
---

Think of a printed menu instead of a waiter who writes it out for each guest. The build runs when you change something, and everyone gets the same ready page from a server close to them. Astro, Hugo, Eleventy and Jekyll are common generators, and Next.js can work this way too.

## How does a static site generator work?

1. You write content in files or in a CMS.
2. The generator combines it with your templates and creates [one HTML file for each address](https://web.dev/articles/rendering-on-the-web).
3. The files go to a content delivery network, which keeps copies around the world.
4. A visitor gets the nearest copy. Nothing is calculated on the way.

## Why do startups use static sites?

- **Speed.** There is no database to wait for.
- **Cost.** Files are cheap to host, also on the day a launch post takes off.
- **Security.** With no database or admin login on the public site, there is far less to attack.
- **Readability.** Search engines and AI crawlers receive the full text in the first response.
- **History.** Every change is recorded, and going back to yesterday's version takes a minute.

## What are the limits of a static site?

A page shows what was true at the last build. That is fine for a pricing page and wrong for a stock level or an account screen. Very large sites also take longer to build, and editors have to wait a moment before a change is live.

Most of these limits have a fix. A form can call a small function, a live number can load in the browser and single pages can be rendered on request.

## Static, server-rendered or client-rendered?

| | Page is made | Good for |
|---|---|---|
| Static (SSG) | Once, at build time | Marketing sites, blogs, docs |
| Server (SSR) | On each request | Personal or fast-changing pages |
| Client (CSR) | In the browser, by JavaScript | App screens behind a login |

## How does Synq handle static sites?

Static is where Synq starts for marketing sites. We add server or browser code only for the parts that need it, such as a contact form or a calculator. The result is a site you can host almost anywhere, from files you own. More under [Astro development](/services#astro-development).

## Common questions about static site generators

### Does static mean no animation or interaction?

No. Static describes how the page is made, not how it behaves. Menus, videos, filters and forms all work.

### Can I update a static site without a developer?

Yes. With a connected CMS, publishing starts a new build and the change is live shortly after.

### Is a static site good for SEO?

Yes. Pages load fast and arrive complete, which removes two common technical problems. The content still has to earn its place.
