---
term: Website migration
lines: ["What is a", "website migration?"]
title: "What is a website migration? Steps and SEO risks | Synq"
description: "A website migration changes a site's platform, address or structure. What can go wrong, how redirects protect your traffic and how long it takes."
lede: "A migration is the riskiest thing you can do to a site that already gets traffic. Done in the right order, it is also routine."
definition: "A website migration is a major change to a website's platform, domain, structure or design that affects how people and search engines reach its pages."
category: website
related: [301-redirect, astro, headless-cms, technical-debt]
service: { label: "Website migrations", href: "/migrations" }
sources:
  - { name: "Google Search Central: How to move a site", url: "https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes" }
  - { name: "Google Search Central: Redirects and Google Search", url: "https://developers.google.com/search/docs/crawling-indexing/301-redirects" }
updated: "2026-12-31"
---

Moving from Webflow to code, changing company.io to company.com and merging a blog into the main site are all migrations. A new look on the same pages and addresses is a redesign, and far less risky.

```short
# In short
A migration changes **where pages live or what they run on**.
Protect the addresses first. Design comes second.
Expect some movement for a few weeks, and watch it daily at the start.
```

## What can go wrong in a migration?

- Old addresses return "not found" because nobody mapped them.
- Pages that brought in traffic are left behind as unimportant.
- The new site launches with the setting that hides it from search engines still on.
- Titles, descriptions and headings get lost between systems.
- Analytics and forms stop working, and nobody notices for a week.

All five are preventable, and none of them is a design problem.

| What changes | Risk for search traffic | Redirects needed |
|---|---|---|
| Look only, same addresses | Low | No |
| Platform, same addresses | Medium | Only for gaps |
| Addresses or structure | High | Yes, one for each page |
| Domain | High | Yes, plus Change of Address |
| Several at once | Highest, and hard to trace | Yes |

The levels are our judgment from the number of things that can break. If you can choose, change one thing at a time.

## What are the steps of a safe migration?

1. **List every address.** Use a crawl, Search Console and analytics together, because each one misses some.
2. **Decide for each page:** keep, improve, merge or remove.
3. **Map old to new.** One permanent redirect each, straight to the matching page.
4. **Move the content** with its titles, descriptions, pictures and structured data.
5. **Test on a preview** that search engines can't see.
6. **Launch at a quiet time** and submit the new sitemap.
7. **Watch for four weeks:** errors, indexing, rankings and conversions.

```flow
# The four phases
Prepare | List pages, decide, map old to new.
Build | Move content, set up redirects.
Test | Check every address on a preview.
Watch | Errors, indexing and leads for four weeks.
```

```file
# Part of a redirect map (example)
Old address            Decision   New address
/features/payroll      keep       /payroll
/blog/payroll-guide    improve    /guides/payroll
/blog/news-2019        remove     (410, gone)
/payroll-usa           merge      /payroll
```

A spreadsheet with these three columns is the most valuable document of the whole project. Add visits and links for each page, and the discussion about what to keep becomes short.

## How long do rankings take to settle?

Google says a small or medium site can take [a few weeks for most pages to move](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes), and that some change in ranking is normal meanwhile. It also says that permanent redirects don't cause a loss in PageRank, and that they should stay for at least a year.

A drop that lasts longer than that usually has a cause you can find: a missing redirect, a page that lost its content or a template that blocks indexing.

## What should you check on launch day?

```short
# In this order, in the first hour
The setting that hides the site from search engines is off
The 20 most visited old addresses open the right new page
Each form sends a message that someone receives
Analytics counts your own visit
The new sitemap is in Search Console
The old site is saved somewhere you can reach
```

Write down the numbers from the week before: visits, leads, indexed pages. Without them, nobody can say later whether something went wrong.

## When should you migrate?

```pair
+ Good reasons
The platform limits what you can publish or test
Costs rise with every page, seat or visit
The site is slow and can't be fixed where it is
You merged, renamed or changed domain
- Weak reasons
A competitor changed theirs
The site looks dated, which is a redesign
A new team prefers other tools
```

Avoid moving in the month before a launch or a fundraise. You want attention for the news, not for redirects.

## How does Synq handle migrations?

Synq maps every address before any design work, moves the content with its metadata and checks each redirect on a preview before launch. After launch we watch Search Console and fix what appears. If you are on Webflow, start with the page on [moving to Astro](/migrations/webflow-to-astro). To do it yourself, get your address list and redirects from the free [migration planner](/tools/migration-planner), then follow our steps to [migrate a website with Claude Code](/insights/migrate-website-with-claude-code). Other platforms are under [website migrations](/services#website-migrations).

## Common questions about website migrations

### Will I lose my Google rankings?

Expect some movement for a few weeks. If every page has a matching new address and its content stays at least as good, rankings usually return.

### Should I redesign and migrate at the same time?

It is common and it saves money, but it makes problems harder to trace. If search traffic is a large part of your pipeline, keep the content and structure stable and change the look.

### Do I need the Change of Address tool?

Only when the domain or subdomain changes. Google says it isn't needed for a change of path or a move from HTTP to HTTPS.
