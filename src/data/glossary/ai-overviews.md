---
term: AI Overviews
lines: ["What are Google", "AI Overviews?"]
title: "What are Google AI Overviews? How sites get cited | Synq"
description: "AI Overviews are the AI-written summaries at the top of Google. How they pick sources, what they do to clicks and what makes a page eligible."
lede: "AI Overviews are the summaries Google writes above its results. Here is how they choose sources and what that means for your traffic."
definition: "AI Overviews are AI-generated summaries that Google Search shows above or among its regular results, with links to the web pages that support them."
category: search
related: [answer-engine-optimization, ai-citation, search-intent, e-e-a-t]
service: { label: "SEO and AEO service", href: "/services#seo-aeo" }
sources:
  - { name: "Google Search Central: Optimizing your website for generative AI features", url: "https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" }
  - { name: "Pew Research Center: Google users and AI summaries (July 2025)", url: "https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/" }
  - { name: "Ahrefs: AI Overview citations and the top 10 (March 2026)", url: "https://ahrefs.com/blog/ai-overview-citations-top-10" }
updated: "2026-12-31"
---

They are one of two generative features in Google Search. The other, AI Mode, is a full conversation where the whole page is an answer. Both read pages from Google's own index and link to them.

```short
# In short
Google writes a summary from pages in **its own index** and links to them.
Fewer people click below a summary, so pages must offer more than it can.
There is no special code for it. Clear answers and original facts decide.
```

## How do AI Overviews choose their sources?

Google explains two steps. First, a "query fan-out": the system runs several related searches at once, not only the words you typed. Then it [grounds the answer](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) in pages its core ranking systems return for those searches.

That is why the cited page is often not the one ranking first for the original query. Ahrefs looked at 4 million AI Overview links and found that [about 38% came from pages in the top 10](https://ahrefs.com/blog/ai-overview-citations-top-10) for the same search in early 2026, down from about 76% in its July 2025 study.

```chart
# Share of AI Overview sources that rank in Google's top 10 for the same search
July 2025 | 76 | about 76%
*Early 2026 | 37.9 | 37.9%
max: 100
^ Ahrefs, [two studies of AI Overview links](https://ahrefs.com/blog/ai-overview-citations-top-10). The method changed between them, so read it as a direction.
```

The practical lesson: ranking first is no longer the only way in. The questions around the main one matter as much. For "best payroll software for startups" these may be "payroll for contractors", "payroll cost per employee" and "how to switch payroll provider", and each can bring a different source.

## What do AI Overviews do to clicks?

They reduce them for many searches. Pew Research Center followed 900 US adults in March 2025 and found an AI summary on 18% of their Google searches. People clicked a regular result in [8% of visits with a summary and 15% without](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/), and clicked a link inside the summary in 1%.

Simple questions lose the most. Pages that help someone choose, compare prices or see real work still earn the visit, because a summary can't replace them.

```chart
# How often people clicked in Pew's study, by type of results page
No AI summary, a regular result | 15 | 15%
AI summary, a regular result | 8 | 8%
*AI summary, a link inside it | 1 | 1%
^ [Pew Research Center](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/), 900 US adults, searches in March 2025.
```

People also stopped sooner: 26% ended their session after a page with a summary, against 16% without one.

## Which searches show an AI Overview?

Longer ones and questions. In Pew's study only 8% of searches with one or two words had a summary, against 53% of those with ten words or more. Searches that began with a question word had one in 60% of cases. The typical summary was 67 words long.

| Kind of search | Summary likely? | What still earns the click |
|---|---|---|
| "What is" and "how to" | Yes | A tool, a template, an example |
| Comparisons | Often | Real experience and a clear verdict |
| Your company's name | Less often | Your own site, up to date |
| Ready to buy | Less often | Price, proof and an easy next step |

The table is our reading of the study, not a result from Pew.

## What makes a page eligible?

- It is indexed and allowed to show a snippet in Google Search.
- The site is included in Search's generative AI features in Search Console.
- It answers a question that comes up in the fan-out, not only the main keyword.
- It adds something the other results don't: a number, an example, a clear recommendation.

There is no special markup to add. Google says structured data isn't required for its AI features and that llms.txt has no effect in Search.

## How does Synq handle AI Overviews?

Synq plans pages around the questions behind a search, not only the search itself. For each topic we list what a buyer asks next, answer those questions on the page that owns them and check in Search Console how people arrive. More on this under [SEO and AEO](/services#seo-aeo).

## Common questions about AI Overviews

### Can I opt out of AI Overviews?

Google offers controls for how your content is used in its AI features, in Search Console and through preview rules such as nosnippet. Think twice first, because a snippet rule also changes your regular result.

### Do AI Overviews show for every search?

No. They appeared on 18% of the searches in Pew's March 2025 study. The share changes over time and differs by subject.

### Is AI Mode the same thing?

No. An AI Overview is a summary on the normal results page. AI Mode replaces the results page with a conversation. The way to be a source in both is the same.
