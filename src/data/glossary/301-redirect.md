---
term: 301 redirect
lines: ["What is a", "301 redirect?"]
title: "What is a 301 redirect? 301 vs 302 explained | Synq"
description: "A 301 redirect sends people and search engines to a page's new permanent address. When to use it, how long to keep it and mistakes to avoid."
lede: "A 301 is a change-of-address card for a web page. It is a small line of configuration that protects years of links."
definition: "A 301 redirect is a server response that says a page has moved permanently to a new address. Browsers go there automatically, and search engines treat the new address as the real one."
category: website
related: [website-migration, technical-debt, search-intent, schema-markup]
service: { label: "website migration service", href: "/services#website-migrations" }
sources:
  - { name: "Google Search Central: Redirects and Google Search", url: "https://developers.google.com/search/docs/crawling-indexing/301-redirects" }
  - { name: "Google Search Central: How to move a site", url: "https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes" }
updated: "2026-12-31"
---

The number is an HTTP status code, the short message a server sends with every page. 200 means "here it is", 404 means "not found" and 301 means "moved for good".

## Why do 301 redirects matter?

Links to your site live in places you don't control: articles, old emails, bookmarks, AI answers. When an address changes without a redirect, each of those links breaks, and so does the reputation the old page had built. Google says that permanent redirects [don't cause a loss in PageRank](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).

## 301 or 302: which one should you use?

Ask one question: will the old address ever come back?

| | 301 (permanent) | 302 (temporary) |
|---|---|---|
| Says | Moved for good | Moved for now |
| In search results | [The new address](https://developers.google.com/search/docs/crawling-indexing/301-redirects) | The old address stays |
| Use for | Renamed pages, new domain, merged content | A test, a short campaign, maintenance |

308 and 307 are their stricter relatives. They mean the same and also keep the type of request, which matters for forms and APIs more than for pages.

## How do you set up redirects well?

- Send each old page to the page that replaces it, not to the homepage. A pile of redirects to the homepage helps nobody.
- Go straight to the final address. Google advises keeping chains to [no more than three hops](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).
- Keep them for at least a year. Longer is better, and they cost almost nothing.
- Update your own links too, so visitors on your site never pass through a redirect.
- Keep the list in one file with the rest of the code, so the next team can see what was moved and why.

## How do you check that a redirect works?

Open the old address in a private window and look at where you end up. Then use your browser's network tab or a free redirect checker to confirm the code is 301 and that there is only one step. After a larger move, look at the "not found" report in Search Console every few days.

## How does Synq handle redirects?

Synq gives every old address a decision before launch: a new page, a merged page or a deliberate "gone". The list is tested automatically against the preview, so a broken one shows up before your visitors find it. This is part of every [website migration](/services#website-migrations).

## Common questions about 301 redirects

### Do 301 redirects hurt SEO?

No. A direct permanent redirect to a matching page is the right way to move it. Long chains, loops and redirects to unrelated pages are what cause trouble.

### How long should I keep a 301 redirect?

At least a year according to Google. If the old address still gets visits or links, keep it for good.

### Should I redirect deleted pages?

Only if a close replacement exists. If not, let the page return 404 or 410, so people and search engines know it is gone.
