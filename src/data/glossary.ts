// The glossary: every term is one Markdown file in src/data/glossary/. The file name is the address (/glossary/<name>).
// Front matter: term, abbr (optional), lines (the title in two lines), title and description (search results), lede, definition (one or two
// sentences: the first paragraph, the card on /glossary and the structured data), category, related, service, sources, updated.
// The text may hold figures (charts, steps, comparisons) as fenced blocks: see src/data/figures.ts.
import type { MarkdownInstance } from 'astro';
export interface Term { term: string; abbr?: string; lines: string[]; title: string; description: string; lede: string; definition: string;
  category: CategoryId; related: string[]; service: { label: string; href: string }; sources: { name: string; url: string }[]; updated: string }
export type CategoryId = 'search' | 'website' | 'ai' | 'design' | 'growth';
export const categories: { id: CategoryId; label: string }[] = [
  { id: 'search', label: 'Search and AI answers' },
  { id: 'website', label: 'Website and code' },
  { id: 'ai', label: 'AI' },
  { id: 'design', label: 'Design and brand' },
  { id: 'growth', label: 'Growth' },
];
const files = import.meta.glob<MarkdownInstance<Term>>('./glossary/*.md', { eager: true });
export const entries = Object.entries(files).map(([path, m]) => {
  const slug = path.split('/').pop()!.replace('.md', '');
  const name = m.frontmatter.term;
  return { slug, ...m.frontmatter, href: `glossary/${slug}.html`, letter: /^[a-z]/i.test(name) ? name[0]!.toUpperCase() : '#', compiledContent: m.compiledContent, headings: m.getHeadings() };
}).sort((a, b) => a.term.localeCompare(b.term, 'en', { sensitivity: 'base' }));
export const bySlug = (slug: string) => {
  const e = entries.find(x => x.slug === slug);
  if (!e) throw new Error(`Glossary: there is no term "${slug}"`);
  return e;
};
export const updated = entries.map(e => e.updated).sort().at(-1)!;
export const dateLabel = (d: string) => new Date(d + 'T00:00:00Z').toLocaleDateString('en-US', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
export const dayLabel = (d: string) => new Date(d + 'T00:00:00Z').toLocaleDateString('en-US', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
export const monthLabel = (d: string) => new Date(d + 'T00:00:00Z').toLocaleDateString('en-US', { month: 'long', year: 'numeric', timeZone: 'UTC' });
