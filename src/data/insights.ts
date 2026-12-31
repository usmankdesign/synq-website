// Insights: every article is one Markdown file in src/data/insights/. The file name is the address (/insights/<name>).
// Front matter: name (the breadcrumb), lines (the title in two lines), title and description (search results), lede, intro (the direct answer: first
// paragraph and structured data), summary (the card on /insights), category, cover (a kind of components/visuals/InsightVisual), related (glossary terms),
// service, ask and offer (title and text of the card with the next step), sources, published, updated. For a list or a ranking also
// picked (how we chose: text, items, note) and changes (the changelog, newest first), shown under "Summarize with AI". A share picture of 1200 x 630 stands in public/og/<name>.png (tools/share_picture.cjs).
// The text may hold figures (src/data/figures.ts), as in the glossary.
import type { MarkdownInstance } from 'astro';
export interface Insight { name: string; lines: string[]; title: string; description: string; lede: string; intro: string; summary: string; category: string;
  cover: string; related: string[]; service: { label: string; href: string }; sources: { name: string; url: string }[]; ask: string; offer: string; published: string; updated: string;
  picked?: { text: string; items: string[]; note: string }; changes?: { date: string; text: string }[] }
const files = import.meta.glob<MarkdownInstance<Insight>>('./insights/*.md', { eager: true });
const WORDS_A_MINUTE = 230;
export const insights = Object.entries(files).map(([path, m]) => {
  const slug = path.split('/').pop()!.replace('.md', '');
  // code is copied, not read
  const words = m.rawContent().replace(/```prompt[\s\S]*?```/g, '').split(/\s+/).length;
  return { slug, ...m.frontmatter, href: `insights/${slug}.html`, headline: m.frontmatter.lines.join(' '), minutes: Math.round(words / WORDS_A_MINUTE),
    compiledContent: m.compiledContent, headings: m.getHeadings() };
}).sort((a, b) => b.published.localeCompare(a.published) || a.name.localeCompare(b.name));
export type InsightEntry = (typeof insights)[number];
export const bySlug = (slug: string) => {
  const e = insights.find(x => x.slug === slug);
  if (!e) throw new Error(`Insights: there is no article "${slug}"`);
  return e;
};
