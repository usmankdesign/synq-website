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
  - { name: "Web Almanac 2025: Page weight", url: "https://almanac.httparchive.org/en/2025/page-weight" }
updated: "2026-12-31"
---

Think of a printed menu instead of a waiter who writes it out for each guest. The build runs when you change something, and everyone gets the same ready page from a server close to them. Astro, Hugo, Eleventy and Jekyll are common generators, and Next.js can work this way too.

```short
# In short
Pages are built **once, before anyone visits**, and then only handed out.
That makes them fast, cheap to host and hard to attack.
Content that changes every minute needs a server or a script for that part.
```

## How does a static site generator work?

1. You write content in files or in a CMS.
2. The generator combines it with your templates and creates [one HTML file for each address](https://web.dev/articles/rendering-on-the-web).
3. The files go to a content delivery network, which keeps copies around the world.
4. A visitor gets the nearest copy. Nothing is calculated on the way.

```file
# From one content file to one page (example)
blog/first-hire.md      What you write
layouts/article.html    How every article looks
dist/first-hire.html    What the build makes, and visitors get
```

Change the layout, and the next build updates every article. Change the article, and only the words are different. Nobody copies a header by hand.

## Why do startups use static sites?

- **Speed.** There is no database to wait for.
- **Cost.** Files are cheap to host, also on the day a launch post takes off.
- **Security.** With no database or admin login on the public site, there is far less to attack.
- **Readability.** Search engines and AI crawlers receive the full text in the first response.
- **History.** Every change is recorded, and going back to yesterday's version takes a minute.

```stats
# Why weight matters: a typical home page on a phone
2.6 MB | total size of the page
632 KB | of it is JavaScript
22 KB | of it is the HTML with the text
^ Medians from the [Web Almanac 2025](https://almanac.httparchive.org/en/2025/page-weight).
```

A static page can be heavy too, if you fill it with video and scripts. The method removes the waiting for a server. What you put on the page is still your decision.

## What are the limits of a static site?

A page shows what was true at the last build. That is fine for a pricing page and wrong for a stock level or an account screen. Very large sites also take longer to build, and editors have to wait a moment before a change is live.

Most of these limits have a fix. A form can call a small function, a live number can load in the browser and single pages can be rendered on request.

| You need | On a static site |
|---|---|
| A contact form | A small function that receives it |
| Search | An index made at build time |
| Comments or reviews | A service, loaded when people scroll there |
| Today's price or stock | A small request from the browser |
| Pages for signed-in users | Render these on a server |
| Scheduled posts | A build that starts at a fixed time |

## How do you choose a static site generator?

- **Who will work on it?** Choose one your team can read. A popular tool also means that AI assistants know it well.
- **How many pages?** Hundreds are easy for any of them. With tens of thousands, compare build times first.
- **Do you need interactive parts?** Some are made for text only, others let you add components.
- **Where does the content live?** Files in the project are the simplest start. A CMS can follow.

Don't spend weeks on this. Content in plain files moves from one tool to another without much trouble.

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
