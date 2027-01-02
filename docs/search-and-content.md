# Search and content standards

How every page on synq.design is planned, written and marked up so that people, search engines and AI assistants can find and trust it. `tools/seo_audit.py` enforces the parts a script can check; the rest is review.

## Before a page exists

Answer these first. If the first three have no good answer, improve an existing page instead.

1. Which buyer question or decision does it serve, and what do they search or ask?
2. Which existing page is closest, and why can't that page answer it?
3. What do we know first-hand that other pages on this topic don't say?
4. Which cluster does it belong to, and which pages link to it and from it?
5. What should the reader do next?

Then add it to `src/data/search-map.json` with one primary topic. Two pages never share a topic. We don't make a page per keyword variation: Google treats mass-produced variations as [scaled content abuse](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## Page types

URLs are lowercase and hyphenated. Service pages live in `src/pages/services/` and open at `/services/<service>` (Usman, 2026-12-29), migrations in `src/pages/migrations/` at `/migrations/<from>-to-<to>` (a route is a data file in `src/data/routes/`; `[route].astro` holds its sections) under the page `/migrations` (Usman, 2026-12-31), case studies in `src/pages/projects/` at `/projects/<company>`; every other page is flat. The folder or prefix groups them in reports. A published URL doesn't change; if it must, add a 301 in `public/_redirects`.

| Type | URL | Opens with | Must contain | JSON-LD | Leads to |
|---|---|---|---|---|---|
| Service | `/services/<service>` | what it is, for whom, price or range, time | scope, what's not included, process, proof, honest "not a fit if" | Service, BreadcrumbList | Book a call |
| Case study | `/projects/<company>` | the client, the problem, the reported result with its timeframe | what we made, decisions and why, real images | Article, BreadcrumbList | the matching service |
| Guide | `/guide-<topic>` | the direct answer in 2 or 3 sentences | first-hand numbers or examples, sources, author, date | Article, BreadcrumbList | the matching service |
| Insight article | `/insights/<topic>` | the direct answer in 2 or 3 sentences | steps or numbers with a source each, something the other results lack (a tested script, a comparison of published figures), limits, common questions, sources, author, date | Article, BreadcrumbList | the matching service and glossary terms |
| Glossary term | `/glossary/<term>` | the definition in one or two sentences | question headings, a comparison table or list, limits, how Synq handles it, common questions, sources, author, date | Article, DefinedTerm, BreadcrumbList | the matching service and related terms |
| Comparison | `/<a>-vs-<b>` | who should choose which | one table, cases where we are the wrong choice | Article, BreadcrumbList | the matching service |
| Industry | `/<industry>-website-design` | what is different about this industry | at least two relevant projects; without them the page waits | Service, BreadcrumbList | case studies |
| Tool | `/tools/<name>` | what you enter and what you get | a worked example in the page itself, the rules with their sources, what the tool can't see, what it reads and stores | WebApplication, BreadcrumbList | the matching service |
| Person | `/team/<name>` | who this person is, what they are good at, what they wrote | facts the person confirmed; never a made-up biography | ProfilePage, Person, BreadcrumbList | About, articles, service pages |

A glossary term gets a page when founders look it up before a decision we can help with, and when the page can say something beyond the definition. Add it as `src/data/glossary/<term>.md` (the fields are described in `src/data/glossary.ts`), then to the search map and `llms.txt`. The index, the letters, the counts and the sitemap follow by themselves.

An insight article is `src/data/insights/<topic>.md` (the fields are described in `src/data/insights.ts`). Add it to the search map and `llms.txt`, and draw its share picture with `tools/share_picture.cjs`. The index, the reading time and the sitemap follow by themselves. A topic filter comes when there are enough articles to filter.

A service gets its own page when it has its own buyer question, real proof and something first-hand to say. Until then it stays a row on `/services`.

## Writing

`design-system/content.md` sets the voice. On top of it:

- Answer first, then explain. Each section should make sense when quoted alone, with the subject named ("A Synq Website Build starts at $4,500"), but don't chop the text up for machines.
- Every number has a source, a date or "as reported by the client". No invented results, quotes, logos or authors. Unknown means left out, not a placeholder on a live page.
- Say what we would tell a friend, including when not to hire us.
- US spelling.
- Facts that appear in several places (prices, timelines, founder, locations) come from one data file. Check `llms.txt`, the JSON-LD and the FAQ whenever one changes.

## Metadata

- Title: the topic in plain words, then `| Synq`; 65 characters at most, unique.
- Description: what the reader gets, 70 to 160 characters, unique. `og:description` is written for that page too. A case study's share picture is cut from its cover by the build.
- One `h1`. Canonical is the clean URL without `.html`.
- `dateModified` in the JSON-LD changes only when the content does. The sitemap takes `lastmod` from it.

## Structured data

- One entity graph: the organization is `https://synq.design/#org` and the founder `https://synq.design/#founder`. `Page.astro` puts a short record of the organization on every other page; its facts must match the homepage's.
- Mark up only what is visible on the page or true of the company.
- No `Review` or `AggregateRating` markup on our own pages: Google doesn't show stars for [reviews a business publishes about itself](https://developers.google.com/search/docs/appearance/structured-data/review-snippet).
- Google [stopped showing FAQ rich results in May 2026](https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957). `FAQPage` stays on the pages that have it and isn't a reason to add an FAQ.
- `llms.txt` is a courtesy for other tools. Google [doesn't use it](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## Internal links

- Every page is linked from at least one other page in the text, not only the footer.
- Guides link to their service, services link to proof, case studies link to the services used.
- The link says where it goes ("Webflow to Astro migration"), never "learn more".

## Publishing

1. Topic in the search map, brief agreed, page built from the design system.
2. `python3 tools/check.py` passes, which includes the search audit. No new warnings.
3. A second read of every claim against its source.
4. Usman approves; merging to `main` publishes.
5. Request indexing, then review at 30 and 90 days: keep, improve or merge.

## Upkeep

- Monthly: prices, dates, availability ("Q1 2027") and tool facts.
- A page that loses a third of its clicks over 90 days gets a refresh. One with no impressions after six months is merged or removed with a redirect.
