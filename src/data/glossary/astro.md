---
term: Astro
lines: ["What is Astro, the", "web framework?"]
title: "What is Astro? The web framework explained | Synq"
description: "Astro is a web framework for content-led websites that sends almost no JavaScript by default. When it fits a startup site and when it doesn't."
lede: "Astro is built for websites people read: marketing sites, blogs and docs. Here is what makes it fast and what to check before you choose it."
definition: "Astro is an open source web framework for content-driven websites. It turns pages into plain HTML on the server or ahead of time and sends little or no JavaScript to the browser by default."
category: website
related: [static-site-generator, server-side-rendering, headless-cms, core-web-vitals, website-migration]
service: { label: "Webflow to Astro migration", href: "/migrations/webflow-to-astro" }
sources:
  - { name: "Astro documentation: Why Astro?", url: "https://docs.astro.build/en/concepts/why-astro/" }
  - { name: "Astro documentation: Islands architecture", url: "https://docs.astro.build/en/concepts/islands/" }
  - { name: "Astro: The Astro Technology Company joins Cloudflare (January 2026)", url: "https://astro.build/blog/joining-cloudflare/" }
  - { name: "Astro 7.0 release notes (June 2026)", url: "https://astro.build/blog/astro-7/" }
  - { name: "Web Almanac 2025: Page weight", url: "https://almanac.httparchive.org/en/2025/page-weight" }
updated: "2026-12-31"
---

Most frameworks were made for apps and later used for websites. Astro went the other way: it assumes a page is mainly content, and treats interactive parts as the exception.

```short
# In short
Astro sends **finished HTML** and almost no JavaScript, so pages start fast.
It fits marketing sites, blogs and docs. Apps with logins fit other tools better.
Interactive parts still work. They load on their own, when they are needed.
```

## Why does Astro matter for a startup website?

A marketing site has one job, which is to load, explain and convert. Code that only exists to run a framework doesn't help with any of them. Astro [ships no client-side JavaScript](https://docs.astro.build/en/concepts/why-astro/) unless a component asks for it, so speed is where you start and not something you win back later. Search engines and AI crawlers also get finished HTML instead of an empty page and a script.

```chart
# What a typical mobile home page weighs, by type of file
Pictures | 911 | 911 KB
*JavaScript | 632 | 632 KB
Fonts | 122 | 122 KB
CSS | 77 | 77 KB
HTML | 22 | 22 KB
^ Medians from the [Web Almanac 2025](https://almanac.httparchive.org/en/2025/page-weight). The highlighted bar is the part Astro leaves out by default.
```

JavaScript costs more than its size suggests. A picture only has to be shown, while a script has to be read and run by the phone before anything responds.

## How do Astro islands work?

An island is an interactive component [on an otherwise static page](https://docs.astro.build/en/concepts/islands/): a pricing calculator, a search box, a menu. You mark it with an instruction such as `client:visible`, and its JavaScript loads only when it scrolls into view. The rest of the page stays HTML. The component itself can be written in React, Vue, Svelte or plain Astro, so a team can reuse what it knows.

| Instruction | The part becomes active | Good for |
|---|---|---|
| `client:load` | At once | A menu that must respond at once |
| `client:idle` | When the browser has a quiet moment | A chat button |
| `client:visible` | When it scrolls into view | A calculator further down |
| none | Never, it stays HTML | Everything else |

There is a version for the server too. A [server island](https://docs.astro.build/en/concepts/islands/), marked with `server:defer`, lets one personal part, such as a greeting or a cart, arrive a moment later while the rest of the page comes from a cache.

```file
# pricing.astro: a static page with one interactive part
---
import Header from '../components/Header.astro';
import Calculator from '../components/Calculator.jsx';
---
<Header />
<h1>Pricing</h1>
<p>From $12 per person a month.</p>
<Calculator client:visible />
```

The heading and the price are plain HTML and can be read by anyone, crawlers included. Only the calculator brings JavaScript, and only for people who scroll to it.

## When is Astro a good fit?

- A marketing site, blog, documentation or resource library.
- Many pages that share a few layouts.
- Speed and search traffic matter to the business.
- You want to own the code and host it anywhere.
- Your team is comfortable changing content in files, in a connected CMS or with an AI coding tool.

## When should you choose something else?

| Your situation | Better fit |
|---|---|
| Marketers edit layouts visually every day | Webflow or Framer |
| The site is a product with logins and live data on most screens | Next.js or a similar app framework |
| One page, needed tomorrow | A landing page builder |

## How do you move an existing site to Astro?

```flow
# A move in four parts
List | Every address, with its traffic and links.
Build | Layouts and components, then the content.
Redirect | Each old address to its new one.
Watch | Search Console and forms for four weeks.
```

The design can stay the same or change on the way. The risk lies in the addresses and the content, so those come first. The steps are explained under [website migration](/glossary/website-migration).

## Is Astro a safe long-term choice?

The signs are good. Cloudflare hired the team behind Astro in January 2026, and the project [remains open source under the MIT license](https://astro.build/blog/joining-cloudflare/) and works with other hosts. Version 7 followed in June 2026 with [faster builds](https://astro.build/blog/astro-7/). If you ever leave, your content is in plain files.

## How does Synq handle Astro?

Synq designs and builds marketing sites in Astro and hosts them on Cloudflare or Vercel in your account. Our own site runs on it. If your current site is in Webflow, the [Webflow to Astro page](/migrations/webflow-to-astro) covers what a move involves and when to stay. If your team needs visual editing, we will tell you to keep it.

## Common questions about Astro

### Is Astro better than Next.js?

For content-led websites it is usually simpler and lighter. For an app with accounts, dashboards and live data, Next.js has more of what you need. Many startups use both: Astro for the website, Next.js for the product.

### Can a marketing team edit an Astro site?

Yes, with the right setup. Connect a headless CMS for forms and previews, or keep content in files and let the team make changes with an AI tool and a review step.

### Does Astro help SEO?

It removes technical obstacles: pages are fast and arrive as complete HTML. Rankings still depend on content, structure and links.
