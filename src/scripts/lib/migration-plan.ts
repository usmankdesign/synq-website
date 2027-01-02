/* Migration plan: turns the public addresses of a website into a plan for another platform. Pure functions without the DOM, so the same code
 * draws the example while the page is built (src/components/MigrationPlanner.astro) and a visitor's own plan in the browser
 * (src/scripts/pages/migration-planner.ts, which loads this file when the form is used). The facts come from functions/api/plan.ts.
 * The rules follow each platform's own help pages; their links are in src/data/migration-planner.json. Recheck both together. */

import iPlug from '../../icons/service/plugs.svg?raw';
import { logoIn } from './platform-names';

export type Source = 'wordpress' | 'webflow' | 'framer' | 'wix' | 'squarespace' | 'shopify' | 'hubspot' | 'ghost' | 'drupal' | 'astro' | 'nextjs';
export type Target = 'webflow' | 'framer' | 'astro' | 'nextjs';
export interface Read { path: string; status: number; title: string; description: string; h1: boolean; schema: boolean; noindex: boolean; canonical: string; forms: string[]; links: string[]; tools?: string[]; types?: string[] }
export interface Test { path: string; status: number; hops: number; end: string }
export interface Host { from: string; hops: number; end: string }
export interface Scan {
  site: string; origin: string; platform: Source | null; pages: [path: string, hint: string][]; slashes: number; capped: boolean; sitemaps: number; robots: boolean; llms: boolean; blocked: string[];
  gtm: string; tools: string[]; languages: number;
  reads?: Read[];                                      // key pages, read in full
  tests?: Test[];                                      // links on those pages that no sitemap lists
  old?: { known: number; tests: Test[] };              // addresses the visitor pasted beside the website, that no sitemap lists
  hosts?: Host[];                                      // http, https, with and without www
  consent?: string; early?: string[];                  // the cookie banner, and trackers that start without waiting for it
  tags?: string[];                                     // tools inside the Google Tag Manager container
  list?: boolean;                                      // pasted by the visitor: only the addresses are known
}
/** What the visitor did with the plan: issues and steps ticked off, and a new URL chosen for a path on one platform. Kept in their browser (lib/migration-work.ts). */
export interface Work { done: string[]; routes: Partial<Record<Target, Record<string, string>>> }
type Action = 'keep' | 'redirect' | 'check';
export interface Row { from: string; to: string; action: Action; why: string; group: string; mine?: boolean }
/** An URL that waits for a decision, with our suggestion if we have a good one. */
interface Ask { path: string; why: string; to: string; old: boolean }
interface Group { name: string; pattern: string; rows: Row[]; kind: string }
type Level = 'high' | 'medium' | 'low' | 'good';
interface Finding { id: string; done: boolean; points: number; level: Level; title: string; text: string; fix: string; items: string[]; total: number; show?: Action }
interface Key { path: string; job: string; links: number; of: number; read?: Read; row: Row }
interface Tool { name: string; job: string; seen: string; now: Action | 'again'; how: string }
interface Repair { path: string; now: string; to: string }      // an URL or a redirect that fails today, and the page to lead it to; to is empty when none comes close
interface Check { name: string; saw: string; ok: boolean | null; fix?: number }      // null: a fact without a verdict
export interface Plan {
  site: string; from: Source | null; to: Target; rows: Row[]; groups: Group[]; redirects: Row[]; findings: Finding[]; keys: Key[]; tools: Tool[]; checks: Check[]; repairs: Repair[]; asks: Ask[]; before: number; dead: [number, number, string] | null; steps: Set<string>; stays: Record<Target, number>; runs: string; score: number | null; how: string[]; todo: { when: string; week: string; items: string[] }[];
  size: 'Small' | 'Medium' | 'Large'; why: string; templates: number; time: string; price: string; count: Record<Action, number>; reads: Read[];
}
export const NAMES: Record<Source, string> = { wordpress: 'WordPress', webflow: 'Webflow', framer: 'Framer', wix: 'Wix', squarespace: 'Squarespace', shopify: 'Shopify', hubspot: 'HubSpot', ghost: 'Ghost', drupal: 'Drupal', astro: 'Astro', nextjs: 'Next.js' };
const LIMITS: Record<Target, number> = { webflow: 1000, framer: 1000, astro: 2000, nextjs: 2048 };

const FILE = /\.(pdf|jpe?g|png|webp|svg|gif|avif|zip|docx?|xlsx?|pptx?|mp4|webm|csv|txt|xml|json)$/i;
const DATED = /^\/(?:[\w-]+\/)?\d{4}\/\d{2}(?:\/\d{2})?\/([^/]+)$/;
const BLOG = /^(blog|news|insights|articles?|posts?|stories|journal|magazine)$/i;
const ARCHIVE = /(^|\/)(tags?|categor(y|ies)|authors?|topics?)\/[^/]|\/page\/\d+$/i;
const LANGUAGE = /^\/[a-z]{2}(-[a-z]{2})?(?=\/)/i;      // /en/pricing: the language is a folder in front
const LEGAL = /(privacy|terms|cookie|legal|imprint|gdpr|disclaimer|dpa|accessibility-statement)/i;
const SHOP = /^\/(products?|shop|store|collections)(\/|$)/i;
const SELLS = /^\/(shop|store|collections|cart|basket|checkout|my-account)(\/|$)/i;      // /product/… alone is no shop: software companies use it for features
const plural = (n: number, one: string, many = one + 's') => `${n.toLocaleString('en-US')} ${n === 1 ? one : many}`;
const human = (s: string) => { const t = decode(s).replace(/[-_]+/g, ' '); return t.charAt(0).toUpperCase() + t.slice(1); };
const decode = (s: string) => { try { return decodeURIComponent(s); } catch { return s; } };

/** Pasted addresses: one a line, full or as paths, or a whole sitemap file. */
export const fromList = (text: string): Scan | null => {
  const found = [...new Set([...text.matchAll(/https?:\/\/[^\s<>"',;]+|(?:^|[\s,;])(\/[^\s<>"',;]*)/gim)].map(m => (m[1] ?? m[0]).trim()))].slice(0, 5000);
  const urls = found.filter(t => t.startsWith('/') || URL.canParse(t)).map(t => new URL(t, 'https://your-site/'));
  const hosts = urls.map(u => u.hostname.replace(/^www\./, '')).filter(h => h !== 'your-site'), site = hosts.sort((a, b) => hosts.filter(h => h === b).length - hosts.filter(h => h === a).length)[0];
  const own = urls.filter(u => [site, 'your-site'].includes(u.hostname.replace(/^www\./, '')));
  const pages = [...new Set(own.map(u => u.pathname.replace(/(.)\/+$/, '$1') + u.search))].filter(p => !/sitemap.*\.xml$/i.test(p));
  return pages.length ? { site: site ?? 'Your site', origin: '', platform: null, pages: pages.map(p => [p, '']), slashes: 0, capped: false, sitemaps: 0, robots: true, llms: true, blocked: [], gtm: '', tools: [], languages: 0, list: true } : null;
};

const kindOf = (path: string, hint: string, sections: Map<string, number>, sells: boolean): [kind: string, name: string, pattern: string] => {
  const clean = path.split('?')[0]!.replace(LANGUAGE, ''), parts = clean.split('/').filter(Boolean), top = parts[0] ?? '';
  if (path.includes('?')) return ['query', 'With a question mark', '/?…'];
  if (FILE.test(clean)) return ['file', 'Files', '*.pdf, *.jpg'];
  if (hint === 'archive' || ARCHIVE.test(clean)) return ['archive', 'Topic and author lists', '/category/…, /tag/…'];
  if (DATED.test(clean)) return ['post', 'Articles', '/2024/05/…'];
  if (parts.length > 1 && BLOG.test(top)) return ['post', 'Articles', `/${top}/…`];
  if (hint === 'post' && parts.length === 1 && !BLOG.test(top)) return ['post', 'Articles', '/…'];
  if (parts.length < 3 && LEGAL.test(clean)) return ['legal', 'Legal pages', '/privacy, /terms'];
  if (sells && SHOP.test(clean) && parts.length > 1) return ['shop', 'Products', `/${top}/…`];
  if (parts.length > 1 && (sections.get(top) ?? 0) > 2) return ['collection', human(top), `/${top}/…`];
  return ['page', 'Pages', '/…'];
};

/** What a page is for, if that makes it worth protecting first. */
const JOBS: [RegExp, string][] = [
  [/^\/$/, 'Homepage'], [/^\/(pricing|prices|plans)$/i, 'Pricing'], [/^\/[\w-]*(demo|contact|get-started|book|trial|sign-?up|quote)[\w.-]*$|\/(contact|demo)(-us)?$/i, 'Brings in leads'], [/^\/(products?|features?|platform|solutions?|services?)(\/[^/]+)?$/i, 'What you sell'],
  [/^\/(customers?|case-stud(y|ies)|work|projects|portfolio)(\/|$)/i, 'Proof'], [/(compare|-vs-|alternatives?)/i, 'Comparison'], [/^\/(integrations?|partners?)$/i, 'Integrations'], [/^\/(about|company|team)$/i, 'Company'], [/^\/(blog|news|insights|resources|articles)$/i, 'Articles'],
];
const jobOf = (path: string) => JOBS.find(([re]) => re.test(path.replace(LANGUAGE, '') || '/'));
/** The pages to read in full: the ones with a job first, then some from all over the list, so every page type is seen. */
export const keyPaths = (scan: Scan, most = 32): string[] => {
  const all = scan.pages.map(([p]) => p).filter(p => !FILE.test(p) && !p.includes('?'));
  const jobs = all.filter(p => !LANGUAGE.test(p) && jobOf(p)).sort((a, b) => JOBS.indexOf(jobOf(a)!) - JOBS.indexOf(jobOf(b)!) || a.length - b.length);
  const first: string[] = [], seen = new Map<string, number>();
  for (const p of jobs) { const job = jobOf(p)![1], n = seen.get(job) ?? 0; if (n < 3) { first.push(p); seen.set(job, n + 1); } }
  const rest = all.filter(p => !first.includes(p)), take = most - Math.min(first.length, 16);
  return [...new Set([...first.slice(0, 16), ...Array.from({ length: Math.min(take, rest.length) }, (_, i) => rest[Math.floor(i * rest.length / Math.min(take, rest.length))]!)])];
};
/** Links on the pages we read that lead to addresses no sitemap lists: the ones worth testing. */
export const strayLinks = (scan: Scan): string[] => {
  const known = new Set(scan.pages.map(([p]) => p)), stray = new Map<string, number>();
  for (const r of scan.reads ?? []) for (const l of r.links) if (!known.has(l) && !FILE.test(l)) stray.set(l, (stray.get(l) ?? 0) + 1);
  return [...stray].sort((a, b) => b[1] - a[1]).map(([p]) => p);
};

/** Where one address goes on the new platform, and why. */
const route = (path: string, kind: string, to: Target, blog: string): [to: string, action: Action, why: string] => {
  const code = to === 'astro' || to === 'nextjs';
  const [clean = '/'] = path.split('?'), depth = (p: string) => p.replace(LANGUAGE, '').split('/').filter(Boolean).length, lang = clean.match(LANGUAGE)?.[0] ?? '';
  if (kind === 'query') return [clean, 'check', code ? 'Redirect files match the path, not what follows the question mark' : 'Test this one by hand after the import'];
  if (kind === 'file') return code ? [path, 'keep', 'Files keep their path in the public folder'] : [path, 'check', `${NAMES[to]} gives uploaded files a new URL`];
  const list = /\/page\/\d+$/.test(clean) ? clean.replace(/\/page\/\d+$/, '') || '/' : '';
  if (list && (code || !ARCHIVE.test(list))) return [list, 'redirect', 'Page 2 and up lead to the list'];
  if (kind === 'archive' && !code) return [`${lang}/${blog}`, 'redirect', 'Topic lists lead to the articles'];
  let next = clean, why = '';
  if (/\.(html?|php|aspx?)$/i.test(next)) { next = next.replace(/(\/index)?\.(html?|php|aspx?)$/i, '') || '/'; why = 'The file ending goes'; }
  const dated = next.match(DATED);
  if (!code && dated) { next = `${lang}/${blog}/${dated[1]}`; why = 'CMS articles have no date in the URL'; }
  else if (!code && kind === 'post' && depth(clean) === 1) { next = `${lang}/${blog}${next.slice(lang.length)}`; why = 'CMS articles sit in a folder'; }
  if (to === 'webflow') {
    const plain = decode(next).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[_\s]+/g, '-').replace(/[^a-z0-9/-]/g, '').replace(/-{2,}/g, '-');
    if (plain !== next) { next = plain || '/'; why ||= 'Webflow uses small letters, numbers and hyphens'; }
  }
  if (!code && ['collection', 'post', 'shop'].includes(kind) && depth(next) > 2) return [next, 'check', 'Two folders deep: build it as a page, or shorten it'];
  if (!code && kind === 'shop') return [next, 'check', 'A shop is often better left where it is'];
  return next === clean ? [next, 'keep', 'Same URL'] : [next, 'redirect', why];
};

const EXPORT: Record<Source | 'other', string> = {
  wordpress: 'Export posts and pages under Tools, Export. Copy the uploads folder from your host as well, since the file only holds links to your pictures.',
  webflow: 'Download every CMS collection as a CSV file. The code export leaves out CMS content and form entries.',
  framer: 'Download the published site, and export each CMS collection with an export plugin.',
  wix: 'Copy text and pictures by hand or with a crawler: Wix says a site can’t be exported to another host.',
  squarespace: 'Export the site as an XML file. It holds pages and one blog, but no shop, portfolio or style settings.',
  shopify: 'Export products, customers and orders as CSV files, and decide first if the shop should stay on Shopify.',
  hubspot: 'Export blog posts and pages, and list every form and workflow that the site feeds.',
  ghost: 'Export posts as a JSON file from the settings, and save the pictures separately.',
  drupal: 'Export content by type, and copy the files folder from your host.',
  astro: 'The content is in your repository already. Copy the public folder too.', nextjs: 'List where the content lives: in the code, or in a CMS with its own export.',
  other: 'Ask for an export of every page, article and picture, and save a copy of the live pages.',
};
const IMPORT: Record<Target, string> = {
  webflow: 'Import the redirect file under Site settings, Publishing, 301 redirects, then publish. It replaces the redirects that are there.',
  framer: 'Add the redirects in the site settings, or import the file with the Redirect Sync plugin.',
  astro: 'Put the _redirects file in the public folder. Cloudflare Pages and Netlify read it on every build.',
  nextjs: 'Put the rules in vercel.json, or copy them into redirects() in next.config.js.',
};
const CONTENT: Record<Target, string> = {
  webflow: 'Make the CMS collections first, then import the content, starting with the collections others refer to.',
  framer: 'Make the CMS collections first, test the import with five articles, then bring in the rest.',
  astro: 'Turn the articles into content collections, and keep the folders equal to the old URLs.',
  nextjs: 'Connect the CMS or the content files, and keep the routes equal to the old URLs.',
};

/** What a tool is for. The second value: it follows visitors, so it waits for their yes. */
const JOB: Record<string, [string, boolean?]> = {
  'Google Tag Manager': ['Loads other tools'], 'Google Analytics': ['Counts visits', true], 'Google Ads': ['Measures ads', true], 'TikTok Pixel': ['Measures ads', true], 'LinkedIn Insight': ['Measures ads', true], 'Meta Pixel': ['Measures ads', true], HubSpot: ['CRM and forms', true], Segment: ['Sends data to other tools', true],
  PostHog: ['Product analytics', true], Hotjar: ['Records visits', true], 'Microsoft Clarity': ['Records visits', true], Plausible: ['Counts visits'], Intercom: ['Chat'], Crisp: ['Chat'], Calendly: ['Books calls'], 'Cal.com': ['Books calls'], Marketo: ['Marketing emails', true], Typeform: ['Form'],
  ...Object.fromEntries(['Cookiebot', 'OneTrust', 'CookieYes', 'Complianz', 'Usercentrics', 'iubenda', 'Termly', 'Osano', 'Borlabs Cookie', 'Cookie Notice', 'Finsweet Cookie Consent'].map(t => [t, ['Cookie banner']])),
};

/** What the team gets on the new platform, and what the company behind it states for large customers. Read on 2027-01-01; recheck with the rest. */
const TEAM: Record<Target, { items: string[]; who: string; large: string[]; href: string }> = {
  framer: { items: ['Marketing edits and publishes pages in Framer, without a developer.', 'The site, the content and the design files are yours.', 'Hosting and SSL are part of the plan. There is no server to look after.'], who: 'Framer Enterprise', large: ['SOC 2 Type II, ISO 27001, GDPR and CCPA', 'SSO, SCIM and roles', 'Uptime guarantee and priority support'], href: 'https://www.framer.com/enterprise' },
  webflow: { items: ['Marketing changes text, pictures and CMS content in Webflow, without a developer.', 'The site, the content and the design files are yours.', 'Hosting and SSL are part of the plan. There is no server to look after.'], who: 'Webflow Enterprise', large: ['SOC 2 Type II, and hosting in the EU if you need it', 'SSO, SCIM and custom roles', 'Uptime agreement of 99.99%'], href: 'https://webflow.com/enterprise' },
  astro: { items: ['Writers work in the CMS you choose. New layouts go through code.', 'The code, the content and the design files are yours, in your own repository.', 'The pages are plain files, so they run on any host and have no plugins to update.'], who: 'Cloudflare', large: ['SOC 2 Type II and ISO 27001', 'PCI DSS 4.0', 'Protection against attacks that flood a site'], href: 'https://www.cloudflare.com/trust-hub/compliance-resources/' },
  nextjs: { items: ['Writers work in the CMS you choose. New layouts go through code.', 'The code, the content and the design files are yours, in your own repository.', 'Website and product can share one codebase and one set of components.'], who: 'Vercel', large: ['SOC 2, ISO 27001 and PCI DSS', 'Encrypted at rest and on the way', 'DDoS protection on every deployment'], href: 'https://vercel.com/security' },
};
const words = (path: string) => decode(path).toLowerCase().replace(/\.\w+$/, '').split(/[^\p{L}\p{N}]+/u).filter(w => w.length > 2 && !/^(the|and|for|old|new|page|index|20\d\d)$/.test(w));
/** The page that comes closest to an URL that leads nowhere: more than half of the words have to agree. */
const closest = (path: string, rows: Row[]): Row | undefined => {
  const want = words(path);
  const all = rows.map(r => { const have = words(r.from), same = want.filter(w => have.includes(w)).length; return { r, fit: same / Math.max(1, new Set([...want, ...have]).size) }; }).sort((a, b) => b.fit - a.fit);
  return all[0] && all[0].fit > .5 ? all[0].r : undefined;
};

const COST: Record<Level, number> = { high: 8, medium: 4, low: 1, good: 0 };      // points each finding takes off the score
/** Every URL with its decision on one platform. */
const sortUrls = (scan: Scan, to: Target, from: Source | null, chosen: Record<string, string>) => {
  const sections = new Map<string, number>();
  for (const [p] of scan.pages) { const parts = p.replace(LANGUAGE, '').split('/').filter(Boolean); if (parts.length > 1) sections.set(parts[0]!, (sections.get(parts[0]!) ?? 0) + 1); }
  const blog = [...sections].filter(([s]) => BLOG.test(s)).sort((a, b) => b[1] - a[1])[0]?.[0].toLowerCase() ?? 'blog';      // the folder the articles are in, or will be
  const sells = from === 'shopify' || scan.pages.some(([p, hint]) => hint === 'product' || SELLS.test(p.replace(LANGUAGE, '')) || (from === 'wordpress' && /^\/product\//i.test(p)));
  const groups = new Map<string, Group>();
  const taken = new Set<string>();
  const rows: Row[] = scan.pages.map(([path, hint]) => {
    const [kind, name, pattern] = kindOf(path, hint, sections, sells), key = kind + (kind === 'collection' ? name : '');
    const [next, action, why] = route(path, kind, to, blog), row: Row = { from: path, to: next, action, why, group: name };
    if (action === 'keep') taken.add(next);
    const g = groups.get(key) ?? { name, pattern, kind, rows: [] };
    if (g.rows.length && kind === 'post' && g.pattern !== pattern) g.pattern = 'several patterns';
    g.rows.push(row); groups.set(key, g);
    return row;
  });
  // two old articles must not end at one new address
  const ends = new Map<string, Row>();
  for (const r of rows) if (r.action === 'redirect' && r.group === 'Articles') {
    if (taken.has(r.to) || ends.has(r.to)) { r.action = 'check'; r.why = TAKEN; } else ends.set(r.to, r);
  }
  for (const r of rows) { const mine = chosen[r.from]; if (mine !== undefined) Object.assign(r, { to: mine, action: mine === r.from ? 'keep' : 'redirect', why: 'Your decision', mine: true }); }
  const count = { keep: 0, redirect: 0, check: 0 };
  for (const r of rows) count[r.action]++;
  return { rows, groups, count };
};
export const TARGETS: Target[] = ['webflow', 'framer', 'astro', 'nextjs'];
const TAKEN = 'Another page already has this URL';
export const buildPlan = (scan: Scan, to: Target, from: Source | null = scan.platform, work: Work = { done: [], routes: {} }): Plan => {
  const chosen = work.routes[to] ?? {}, { rows, groups, count } = sortUrls(scan, to, from, chosen), done = new Set(work.done);
  const order = ['page', 'post', 'collection', 'shop', 'archive', 'legal', 'file', 'query'];
  const sorted = [...groups.values()].sort((a, b) => order.indexOf(a.kind) - order.indexOf(b.kind) || b.rows.length - a.rows.length);
  const listedUrls = new Set(rows.map(r => r.from));
  const redirects = [...rows.filter(r => r.action === 'redirect'), ...Object.entries(chosen).filter(([p, t]) => !listedUrls.has(p) && p !== t).map(([p, t]): Row => ({ from: p, to: t, action: 'redirect', why: 'Your decision', group: 'Old URLs', mine: true }))];

  const single = sorted.filter(g => g.kind === 'page').reduce((n, g) => n + g.rows.length, 0), sets = sorted.filter(g => ['post', 'collection', 'shop'].includes(g.kind)).length;
  const size = single > 60 || rows.length > 800 || sets > 6 ? 'Large' : single > 15 || rows.length > 120 || sets > 2 ? 'Medium' : 'Small';
  const shop = groups.has('shop'), n = (x: number) => x.toLocaleString('en-US');

  const findings: Finding[] = [], find = (level: Level, title: string, text: string, fix = '', items: string[] = [], total = items.length) => { findings.push({ points: 0, id: title.replace(/[\d,]+ ?/g, '').replace(NAMES[to], '').trim(), done: false, level, title, text, fix, items: items.slice(0, 8), total }); };
  const reads = scan.reads ?? [], open = reads.filter(r => r.status === 200), has = (test: (r: Read) => unknown) => open.filter(test).map(r => r.path), name = NAMES[to];
  const changing = count.redirect + count.check, share = changing / rows.length, dead = (t: Test) => t.status === 404 || t.status === 410 || t.status >= 500;
  const end = (t: Test) => t.end === '/' ? `${t.path} ends on the homepage` : t.path, tests = scan.tests ?? [], old = scan.old?.tests ?? [];
  const forms = [...new Set(open.flatMap(r => r.forms))], tools = [...new Set([...scan.tools, ...(scan.tags ?? [])])], hidden = (scan.tags ?? []).filter(t => !scan.tools.includes(t));
  const twice = has(r => r.title && !r.noindex && open.some(x => x !== r && x.title === r.title && !x.noindex));
  if (scan.blocked.includes('Googlebot')) find('high', 'Google can’t read your site', 'Your robots.txt keeps Googlebot out of every page.', 'Remove the rule now, and make sure it isn’t copied to the new site.');
  if (changing) find(share > .25 ? 'high' : 'medium', `${plural(changing, 'URL changes', 'URLs change')} on ${name}`, 'Old links and Google lead nowhere if one of them is missed.', `${count.redirect ? 'Upload the redirect file before launch day. ' : ''}${count.check ? `Decide on the ${n(count.check)} marked “check by hand”.` : ''}`, rows.filter(r => r.action !== 'keep').map(r => r.from));
  if (changing) findings.at(-1)!.show = count.redirect ? 'redirect' : 'check';
  const gone = old.filter(t => dead(t) || (t.end === '/' && t.path !== '/'));
  if (gone.length) find('high', `${plural(gone.length, 'old URL', 'old URLs')} already ${gone.length === 1 ? 'leads' : 'lead'} nowhere`, `${gone.length} of the ${old.length} we tested from your list end in an error or on the homepage.`, 'Give each one a redirect to its closest page. Other websites may still link to it.', gone.map(end));
  const closed = reads.filter(r => r.status >= 400);
  if (closed.length) find('high', `${plural(closed.length, 'page')} in your sitemap ${closed.length === 1 ? 'doesn’t' : 'don’t'} open`, 'Google is asked to visit pages that answer with an error.', 'Bring the page back or take it off the list, so it isn’t rebuilt by mistake.', closed.map(r => r.path));
  if (forms.length) find('high', 'Your forms have to be made again', `We saw ${forms[0] === 'own code' && forms.length === 1 ? 'a form in the site’s own code' : `forms by ${listed(forms.filter(f => f !== 'own code'))}`}. A copied form can look fine and send nothing.`, 'List each form with the inbox or CRM it feeds, rebuild it, and send yourself a test message on launch day.', has(r => r.forms.length));
  const unseen = has(r => r.noindex);
  if (unseen.length) find('high', `${plural(unseen.length, 'page')} ${unseen.length === 1 ? 'is' : 'are'} hidden from Google`, 'The page is in your sitemap but tells search engines to stay away.', 'Decide for each if that is meant. Then set it the same way on the new site.', unseen);
  const foreign = open.filter(r => r.canonical);
  if (foreign.length) find('high', 'Pages name another website as the original', 'Their canonical tag points to a different domain, so Google may show that one instead.', 'Point each tag to the page itself.', foreign.map(r => `${r.path} names ${r.canonical}`));
  if (!scan.list && !scan.sitemaps) find('high', 'No sitemap found', 'We followed the links on your pages instead, so some URLs may be missing.', 'Compare this list with the Pages report in Search Console before you start.');
  if (redirects.length > LIMITS[to]) find('high', 'Too many redirects for one file', to === 'webflow' ? 'Webflow advises up to 1,000.' : to === 'framer' ? 'Framer advises against thousands at once.' : `The limit is ${n(LIMITS[to])} on ${to === 'astro' ? 'Cloudflare Pages' : 'Vercel'}.`, 'Replace groups that move the same way with one rule.');
  const broken = tests.filter(dead);
  if (broken.length) find('medium', `${plural(broken.length, 'link')} on your pages ${broken.length === 1 ? 'is' : 'are'} broken`, 'Visitors reach a dead end today, and a rebuild copies the links along.', `Correct ${broken.length === 1 ? 'it' : 'them'} while the content moves.`, broken.map(t => t.path));
  const bots = scan.blocked.filter(b => b !== 'Googlebot');
  if (bots.length) find('medium', 'AI assistants are turned away', `Your robots.txt keeps out ${listed(bots)}. They can’t recommend what they can’t read.`, 'Decide if you want that, and write the robots.txt of the new site accordingly.');
  const bare = has(r => !r.noindex && (!r.title || !r.description));
  if (bare.length) find('medium', `${plural(bare.length, 'page')} without a title or description`, `We read ${open.length} pages. Google writes its own text where one is missing.`, 'Write them while the page is open anyway.', bare);
  if (hidden.length) find('medium', `${plural(hidden.length, 'tool')} hidden in Tag Manager`, `${listed(hidden)}: you don’t see them in the page, so they are easily forgotten.`, 'Move the container to the new site, then check each tool for one test visit.');
  if (scan.slashes > rows.length / 4) find('medium', 'Your URLs end with a slash', `${n(scan.slashes)} of ${n(rows.length)} do. For Google, /page and /page/ are two URLs.`, to === 'astro' ? 'Set trailingSlash to “always” in astro.config, and nothing changes.' : to === 'nextjs' ? 'Set trailingSlash to true in next.config.js, and nothing changes.' : `Open one on your ${name} staging site. If it doesn’t lead to the version without a slash, add one rule for all of them.`);
  if (scan.languages > 1) find('medium', `${scan.languages} languages`, 'Each has its own URLs and its own links between versions.', `Check what ${name} charges for languages, and test the links between them.`);
  if (shop) find('medium', 'You sell products here', 'A shop has a checkout, stock and customer accounts.', 'Often the website moves and the shop stays where it is.');
  const ways = scan.hosts ?? [], lost = ways.filter(h => h.end !== scan.origin), far = ways.filter(h => h.hops > 1 && h.end === scan.origin);
  if (lost.length) find('medium', `${plural(lost.length, 'version')} of your domain ${lost.length === 1 ? 'doesn’t' : 'don’t'} lead to your site`, 'People type it with and without www, and old links use http.', 'Lead all four to one address when you switch the domain.', lost.map(h => h.end ? `${h.from} ends at ${h.end}` : `${h.from} doesn’t open`));
  const trackers = tools.filter(t => JOB[t]?.[1]), banner = scan.consent || tools.find(t => JOB[t]?.[0] === 'Cookie banner') || '', early = scan.early ?? [];
  if (early.length && !scan.list) find('medium', banner ? 'Tracking may start before visitors agree' : 'Tracking without a cookie banner', banner ? `${listed(early)} ${early.length === 1 ? 'runs' : 'run'} as soon as the page opens, and we saw nothing that waits for ${banner}.` : `We saw ${listed(early)} but no cookie banner we know.`, 'Check it in a private window. Then set it up right on the new site instead of copying it.');
  const chains = [...tests, ...old].filter(t => t.hops > 1 && !dead(t) && !t.end.startsWith('http'));
  const stops = [...far.map(h => `${h.from} ends at ${h.end}`), ...chains.map(t => `${t.path} ends at ${t.end}`)];
  if (stops.length) find('low', `${plural(stops.length, 'redirect')} with a stop in between`, 'Each extra step costs time and can lose visitors.', 'Lead the first URL straight to the last one.', stops);
  if (twice.length) find('low', `${twice.length} pages share a title`, 'Google can’t tell them apart in its results.', 'Give each its own title.', twice);
  const headless = has(r => !r.h1);
  if (headless.length) find('low', `${plural(headless.length, 'page')} without a main heading`, 'Search engines and screen readers use it to see what a page is about.', 'Give each page one H1.', headless);
  if (tools.length) find('low', `${plural(tools.length, 'tool')} to bring along`, `We saw ${listed(tools)}.`, 'Add them with the same settings, or your numbers start at zero.');
  if (open.length && !open.some(r => r.schema)) find('low', 'No structured data', 'It tells search engines and AI assistants who you are.', 'Add it during the move, starting with the homepage.');
  if (scan.capped) find('low', `We stopped at ${plural(scan.pages.length, 'URL', 'URLs')}`, 'Your site has more.', 'Export the full list from Search Console before you start.');
  if (scan.list) find('low', 'You pasted the URLs', 'So we didn’t open your site.', 'Enter your website as well to see forms, tools and dead links.');
  if (from === to) find('low', `You are on ${name} already`, 'So this is a redesign rather than a move.', 'Keep every URL and change what people see.');
  if (!changing) find('good', 'Every URL can stay', `${name} can serve all of them as they are.`);
  if (!scan.list && scan.sitemaps) find('good', 'Your sitemap works', 'You can hold the new site against it. Send Google the new one on launch day.');
  if (!scan.list && scan.llms) find('good', 'You have an llms.txt file', 'Take it along, and update the links that change.');
  if (old.length && !gone.length) find('good', 'Your old URLs are looked after', `We tested ${old.length} from your list, and all of them lead to a page.`);

  const ranks: Level[] = ['high', 'medium', 'low', 'good'];
  findings.sort((a, b) => ranks.indexOf(a.level) - ranks.indexOf(b.level));
  // what is ticked off gives its points back; the issue about URLs that change also those for their share
  const points = (f: Finding) => COST[f.level] + (f.show ? Math.round(share * 10) : 0);
  for (const f of findings) f.points = points(f);
  for (const f of findings) f.done = f.level !== 'good' && done.has(f.id);
  const raw = 100 - findings.reduce((sum, f) => sum + points(f), 0), before = Math.max(5, raw);
  const score = scan.reads ? Math.max(before, raw + findings.reduce((sum, f) => sum + (f.done ? points(f) : 0), 0)) : null;
  const moves = new Map(rows.map(r => [r.from, r])), linked = (p: string) => reads.filter(r => r.path !== p && r.links.includes(p)).length;
  const keys: Key[] = rows.filter(r => !LANGUAGE.test(r.from)).map(r => ({ r, job: jobOf(r.from), links: linked(r.from) })).filter(k => k.job || k.links > 2)
    .sort((a, b) => (b.r.from === '/' ? 1 : 0) - (a.r.from === '/' ? 1 : 0) || b.links + (b.job ? 8 - JOBS.indexOf(b.job) : 0) - a.links - (a.job ? 8 - JOBS.indexOf(a.job) : 0)).slice(0, 10)
    .map(({ r, job, links }) => ({ path: r.from, job: job?.[1] ?? '', links, of: reads.length, read: open.find(x => x.path === r.from), row: moves.get(r.from)! }));
  const how = scan.list ? ['The list you pasted'] : [scan.sitemaps ? plural(scan.sitemaps, 'sitemap') : 'Links on your pages', `${plural(reads.length, 'page')} read in full`, `${plural(tests.length, 'link')} tested`, scan.old ? `${plural(scan.old.known, 'URL', 'URLs')} from your list, ${old.length} tested` : 'no old URLs pasted'];

  const places = (test: (r: Read) => unknown) => { const at = open.filter(test).length; return at ? `${at} of ${open.length} pages` : ''; };
  const code = to === 'astro' || to === 'nextjs', put = code ? 'Add the same code once, in the layout of all pages.' : `Paste the same code into the site settings of ${name}.`;
  const kit: Tool[] = [
    ...forms.map((f): Tool => ({ name: f === 'own code' ? 'Form in your own code' : `${f} form`, job: 'Form', seen: places(r => r.forms.includes(f)), ...(['HubSpot', 'Typeform', 'Marketo', 'Calendly'].includes(f) ? { now: 'keep' as const, how: 'Embed the same form, then send yourself a test.' } : { now: 'again' as const, how: f === 'own code' ? 'Find out where it sends its messages first.' : `It only works on ${f === 'Webflow' || f === 'Framer' || f === 'Squarespace' ? f : 'WordPress'}. Build it new and connect it.` }) })),
    ...[...new Set([...tools, ...(banner ? [banner] : [])])].filter(t => !forms.includes(t)).sort((a, b) => a.localeCompare(b)).map((t): Tool => {
      const job = JOB[t]?.[0] ?? 'Tool', seen = places(r => r.tools?.includes(t)) || (hidden.includes(t) ? 'Inside Tag Manager' : 'Homepage');
      return job === 'Cookie banner' ? { name: t, job, seen, now: 'check', how: 'Set it up before any tracking, and test both answers.' } : { name: t, job, seen, now: 'keep', how: hidden.includes(t) ? 'It moves with the Tag Manager container.' : put };
    }),
  ];

  const top = forms.length || scan.list ? 'Connect every form, and send yourself a test message from each one.' : 'Connect analytics and consent, and check that visits are counted.', big = size === 'Large';
  const todo = [
    { when: 'Prepare', week: big ? 'First' : 'Week 1', items: ['Export all pages with clicks from Search Console. They decide which URLs matter most.', EXPORT[from ?? 'other'], count.check ? `Decide on the ${plural(count.check, 'URL', 'URLs')} marked “check by hand”.` : 'Read the URL list once, and add what only you know, like campaign pages.'] },
    { when: 'Build', week: big ? 'Then' : 'Weeks 2 and 3', items: [CONTENT[to], 'Copy every page title, description and share picture, and compare them with the old page.', top] },
    { when: 'Launch', week: big ? 'Last' : 'Week 4', items: [redirects.length ? IMPORT[to] : 'Open your ten most visited pages on the new site before you switch the domain.', 'Send Google the new sitemap, then look for missing pages every day in the first two weeks.', 'Keep the old website until Search Console shows no new errors, and the redirects for at least a year, which is Google’s advice.'] },
  ];
  const at = (word: RegExp) => { const i = findings.findIndex(f => word.test(f.title)); return i < 0 ? undefined : i; };
  const see = (name: string, saw: string, word: RegExp): Check => { const fix = at(word); return { name, saw, ok: fix === undefined, fix }; }, fact = (name: string, saw: string): Check => ({ name, saw, ok: null });
  const checks: Check[] = scan.list ? [fact('URLs', `${n(rows.length)} from the list you pasted. Your site wasn’t opened.`)] : [
    see('Sitemaps', scan.sitemaps ? `${plural(scan.sitemaps, 'file')} with ${plural(rows.length, 'URL', 'URLs')}` : 'None found, so we followed your links', /^No sitemap/),
    see('Google and AI crawlers', scan.blocked.length ? `${listed(scan.blocked)} turned away by robots.txt` : scan.robots ? 'robots.txt lets all of them in' : 'No robots.txt, so all may come in', /Google can’t|AI assistants/),
    ...(ways.length ? [see('www and http', lost.length ? `${lost.length} of 4 versions don’t reach your site` : far.length ? `All four reach your site, ${far.length} with an extra stop` : 'All four versions lead straight to your site', /of your domain/)] : []),
    see('Key pages', `${plural(reads.length, 'page')} read in full, ${closed.length ? `${closed.length} didn’t open` : 'all of them open'}`, /in your sitemap/),
    see('Titles and descriptions', bare.length ? `Missing on ${bare.length} of ${open.length} pages` : `Complete on all ${open.length} pages`, /title or description/),
    see('Hidden from Google', unseen.length ? `${plural(unseen.length, 'page')} in the sitemap` : 'None of the pages we read', /hidden from Google/),
    see('Links on your pages', tests.length ? `${plural(tests.length, 'link')} outside the sitemap tested, ${broken.length} broken` : 'Every link we saw is in the sitemap', /broken$/),
    scan.old ? see('Old URLs', `${old.length} from your list tested, ${gone.length} lead nowhere`, /already/) : fact('Old URLs', 'None given. Paste them under Options to test them'),
    see('Cookies', banner ? `${banner}${early.length ? '' : trackers.length ? ', and no tracker seen that starts before it' : ''}` : early.length ? 'No banner we know' : 'No banner, and no tracker that starts at once', /^Tracking/),
    see('Structured data', open.some(r => r.schema) ? listed([...new Set(open.flatMap(r => r.types ?? []))].slice(0, 4)) || 'On the pages we read' : 'None on the pages we read', /^No structured/),
    fact('llms.txt', scan.llms ? 'You have one' : 'Not there. It’s optional'),
  ];
  const nowhere = [...gone, ...broken];
  const failing: Repair[] = [...nowhere.map(t => ({ path: t.path, now: dead(t) ? `Error ${t.status}` : 'Ends on the homepage', to: closest(t.path, rows)?.to ?? '' })),
    ...chains.map(t => ({ path: t.path, now: `${t.hops} stops`, to: moves.get(t.end)?.to ?? t.end })), ...lost.map(h => ({ path: h.from, now: h.end ? `Ends at ${h.end}` : 'Doesn’t open', to: scan.origin })), ...far.map(h => ({ path: h.from, now: `${h.hops} stops`, to: scan.origin }))];
  const repairs = failing.filter(f => !f.path.startsWith('/'));      // whole domains: a setting, not a line in the file
  const asks: Ask[] = [...new Map(failing.filter(f => f.path.startsWith('/') && chosen[f.path] === undefined).map(f => [f.path, { path: f.path, why: f.now.replace('Error', 'Fails today with error').replace(/^(\d+) stops$/, 'Takes $1 steps today'), to: f.to, old: true }])).values(),
    ...rows.filter(r => r.action === 'check' && !listedFailing(failing, r.from)).map(r => ({ path: r.from, why: r.why, to: r.why === TAKEN || r.to === r.from ? '' : r.to, old: false }))].sort((a, b) => +!!b.to - +!!a.to);
  const stays = Object.fromEntries(TARGETS.map(t => [t, t === to ? count.keep : sortUrls(scan, t, from, work.routes[t] ?? {}).count.keep])) as Record<Target, number>;
  const nogo: Plan['dead'] = old.length ? [gone.length, old.length, 'Old URLs that lead nowhere'] : tests.length ? [broken.length, tests.length, 'Broken links'] : null;
  return { repairs, asks, before, dead: nogo, steps: done, stays, runs: scan.list ? 'From the list you pasted' : `${from ? `Runs on ${NAMES[from]}, read` : 'Read'} from ${scan.sitemaps ? plural(scan.sitemaps, 'sitemap') : 'the links on your pages'}`, site: scan.site, from, to, rows, groups: sorted, redirects, findings, keys, tools: kit, checks, score, how, reads, todo, size, templates: single + sets * 2, count,
    why: `${plural(single, 'single page')}${sets ? ` and ${plural(sets, 'set')} of CMS content` : ''}`,
    time: size === 'Large' ? 'Agreed on a call' : 'Three to four weeks', price: 'From $4,500' };
};
const listedFailing = (all: Repair[], path: string) => all.some(f => f.path === path);
const listed = (a: string[]) => a.length < 2 ? a[0] ?? '' : a.slice(0, -1).join(', ') + ' and ' + a.at(-1);

/** The redirects in the form the new platform takes. */
export const redirectFile = ({ to, redirects }: Plan): { name: string; type: string; text: string } => {
  const csv = (s: string) => /[",\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
  if (to === 'webflow') return { name: 'webflow-redirects.csv', type: 'text/csv', text: redirects.map(r => `${csv(r.from.replace(/[%\-&*()=_+?]/g, '%$&'))},${csv(r.to)}`).join('\n') + '\n' };
  if (to === 'framer') return { name: 'framer-redirects.csv', type: 'text/csv', text: 'from,to\n' + redirects.map(r => `${csv(r.from)},${csv(r.to)}`).join('\n') + '\n' };
  if (to === 'astro') return { name: '_redirects', type: 'text/plain', text: redirects.map(r => r.from.includes('?') ? `# by hand, this file matches paths only: ${r.from} to ${r.to}` : `${r.from} ${r.to} 301`).join('\n') + '\n' };
  return { name: 'vercel.json', type: 'application/json', text: JSON.stringify({ redirects: redirects.map(r => ({ source: r.from.split('?')[0]!.replace(/[()[\]{}:*+?\\]/g, '\\$&'), destination: r.to, permanent: true, ...(r.from.includes('?') && { has: [...new URLSearchParams(r.from.split('?')[1])].map(([key, value]) => ({ type: 'query', key, value })) }) })) }, null, 2) + '\n' };
};
/** The same redirects for a domain on Cloudflare, whatever the site runs on: source, target, status, query string, subdomains such as www. */
const cloudflareFile = (p: Plan) => p.redirects.filter(r => !/[?,]/.test(r.from + r.to)).map(r => `${p.site}${r.from},https://${p.site}${r.to},301,,TRUE`).join('\n') + '\n';
/** Every address with its decision, for a spreadsheet. A cell that a spreadsheet would run as a formula gets a quote in front. */
export const addressFile = (plan: Plan): string => {
  const cell = (s: string) => `"${(/^[=+\-@\t]/.test(s) ? "'" + s : s).replaceAll('"', '""')}"`;
  return ['Old URL,New URL,What to do,Why,Group', ...plan.rows.map(r => [r.from, r.to, LABEL[r.action], r.why, r.group].map(cell).join(','))].join('\n') + '\n';
};
const LEVEL: Record<Level, string> = { high: 'High', medium: 'Medium', low: 'Low', good: 'Good' };
const LABEL: Record<Action, string> = { keep: 'Keep', redirect: '301 redirect', check: 'By hand' };
const DOES: Record<Tool['now'], string> = { keep: 'Carries over', redirect: '', check: 'Set up with care', again: 'Build again' };
const whyOf = (k: Key) => [k.job, k.links ? `linked from ${k.links} of ${k.of} pages` : ''].filter(Boolean).join(', ');
const nowOf = ({ row: r }: Key) => r.action === 'keep' ? 'Stays' : r.action === 'redirect' ? `Moves to ${r.to}` : 'Check by hand';
/** The plan as plain text: to paste into a document, or into Claude or ChatGPT as the brief for the move. */
export const planText = (p: Plan): string => {
  const route = `${p.from ? NAMES[p.from] + ' to ' : 'a move to '}${NAMES[p.to]}`;
  return [`# Migration plan: ${p.site}, ${route}`, '', `${p.rows.length} URLs: ${p.count.keep} stay, ${p.count.redirect} get a 301 redirect, ${p.count.check} to check by hand.`, `Size: ${p.size} (${p.why}).`,
    '', '## Rules for the move', '- Keep every URL as it is unless the list below says otherwise.', '- One 301 redirect for each changed URL, straight to its new place.', '- Keep titles, descriptions, canonicals and structured data the same on each page.', '- Change nothing in the copy during the move.',
    '', '## URLs by group', ...p.groups.map(g => `- ${g.name} (${g.pattern}): ${g.rows.length}`),
    ...(p.score === null ? [] : ['', `Ready to move: ${p.score} out of 100.`]), '', '## What we found', ...p.findings.flatMap(f => [`- [${f.done ? 'Done' : LEVEL[f.level]}] ${f.title}. ${f.text} ${f.fix}`.trim(), ...f.items.map(i => `  - ${i}`), ...(f.total > f.items.length ? [`  - and ${f.total - f.items.length} more`] : [])]),
    ...(p.keys.length ? ['', '## Pages to protect', ...p.keys.map(k => `- ${k.path} (${whyOf(k)}): ${nowOf(k)}`)] : []), ...(p.reads.length ? ['', '## Titles and descriptions to keep', ...p.reads.filter(r => r.status === 200).map(r => `- ${r.path} | ${r.title || 'no title'} | ${r.description || 'no description'}${r.types?.length ? ` | ${r.types.join(', ')}` : ''}`)] : []),
    ...(p.tools.length ? ['', '## Tools and forms', ...p.tools.map(t => `- ${t.name} (${t.job.toLowerCase()}, ${t.seen}): ${DOES[t.now]}. ${t.how}`)] : []),
    ...p.todo.flatMap(t => ['', `## ${t.when} (${t.week.toLowerCase()})`, ...t.items.map(i => `- [${p.steps.has(i) ? 'x' : ' '}] ${i}`)]),
    '', `## Redirects (${p.redirects.length})`, ...p.redirects.map(r => `${r.from} -> ${r.to}`), '', '## Check by hand', ...p.rows.filter(r => r.action === 'check').map(r => `${r.from}: ${r.why}`), '', 'Made with https://synq.design/tools/migration-planner', ''].join('\n');
};

/* The parts of the plan as markup. Everything that comes from a website passes esc(). */
const esc = (s: string) => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]!));
const num = (x: number) => x.toLocaleString('en-US');
/* The card beside the form and the summary on top of the plan say the same in the same order: a ring with the score, one sentence, how many issues of each weight, numbers, and what to fix first. */
const ring = (x: number, big: string, unit: string) => `<p class="planner-ring" style="--ring:${x}"><strong>${big}</strong><span>${unit}</span></p>`;
/* What happens to the URLs: one bar with a part for each decision, and the number under it. */
const bars = (rows: Row[]): string => `<div class="planner-bars" aria-hidden="true">${ACTIONS.map(a => [a, rows.filter(r => r.action === a).length] as const).filter(([, n]) => n).map(([a, n]) => `<i class="is-${a}" style="flex-grow:${n}"></i>`).join('')}</div>`;
const mapOf = (p: Plan): string => `${bars(p.rows)}<dl class="planner-split">${ACTIONS.map(a => `<div class="is-${a}"><dd>${num(p.count[a])}</dd><dt>${DECIDES[a]}</dt></div>`).join('')}</dl>`;
const routeOf = (p: Plan) => `${p.from ? NAMES[p.from] + ' to ' : 'Moving to '}${NAMES[p.to]}`;
const issuesOf = (p: Plan) => p.findings.filter(f => f.level !== 'good');
const openOf = (p: Plan) => issuesOf(p).filter(f => !f.done);
const verdict = (p: Plan): string => {
  const first = openOf(p).filter(f => f.level === 'high').length, todo = first ? `: ${plural(first, 'thing')} to fix first` : '';
  return p.score === null ? 'Your URLs are sorted' : (p.score >= 80 ? 'Ready to move' : p.score >= 50 ? 'Almost ready' : 'Not ready yet') + todo;
};
/** A word in a pill, colored by weight or by what happens. */
const pill = (tone: Level | Action | '', text: string) => `<span class="planner-pill${tone ? ` is-${tone}` : ''}">${text}</span>`;
const levels = (p: Plan) => `<p class="planner-levels">${issuesOf(p).length > openOf(p).length ? pill('keep', `${issuesOf(p).length - openOf(p).length} done`) : ''}${(['high', 'medium', 'low'] as Level[]).map(l => [l, openOf(p).filter(f => f.level === l).length] as const).filter(([, n]) => n).map(([l, n]) => pill(l, `${n} ${l}`)).join('')}</p>`;
/** Numbers in tiles: a label, the number, and what it is a part of. */
const facts = (tiles: [label: string, big: string, of?: string][]) => `<dl class="planner-facts">${tiles.map(([label, big, of]) => `<div><dt>${label}</dt><dd>${big}${of ? ` <span>${of}</span>` : ''}</dd></div>`).join('')}</dl>`;
const score = (p: Plan) => { const keep = Math.round(p.count.keep / p.rows.length * 100); return p.score === null ? ring(keep, `${keep}%`, 'can stay') : ring(p.score, String(p.score), 'of 100'); };
/** The card beside the form. */
const cardOf = (p: Plan) => `<p class="planner-sub">${esc(p.site)}, ${routeOf(p)}</p><div class="planner-verdict">${score(p)}<div><p class="planner-says">${verdict(p)}</p>${levels(p)}</div></div><div class="planner-site">${mapOf(p)}</div>`;
/** The card while a website is read. done: how many of the steps are finished. */
export const STEPS = ['Opening your website', 'Reading your sitemaps', 'Reading your key pages', 'Testing links and redirects', 'Putting your plan together'];
export const renderScan = (site: string, done: number, found: number, saw: string[] = []): string =>
  `<p class="planner-sub">${esc(site)}</p><div class="planner-verdict">${ring(Math.max(6, Math.round(done / STEPS.length * 100)), num(found), found === 1 ? 'URL' : 'URLs')}<div><p class="planner-says">Reading your public pages</p><p class="planner-sub">This takes about ten seconds.</p></div></div>`
  + `<ol class="planner-steps-now">${STEPS.map((s, i) => `<li class="${i < done ? 'is-done' : i === done ? 'is-now' : ''}"><strong>${s}</strong><span>${i < done ? esc(saw[i] || 'Done') : i === done ? 'Now' : ''}</span></li>`).join('')}</ol>`;

/** What happens to an address: a mark and the word, so the color never stands alone. */
const what = (a: Action) => pill(a, LABEL[a]);
const table = (head: string[], rows: string[][], label: string) => `<table aria-label="${label}"><thead><tr>${head.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => i ? `<td data-label="${head[i]!.replace(/<[^>]+>/g, '')}">${c}</td>` : `<th scope="row">${c}</th>`).join('')}</tr>`).join('')}</tbody></table>`;
const MOST = 100;      // rows drawn at once; the file has them all
const FIRST: Action[] = ['redirect', 'check', 'keep'];
/** The list of URLs: every row, or those with one decision and some text in them. What changes comes first. */
export const renderRows = (p: Plan, show = 'all', text = ''): string => {
  const q = text.trim().toLowerCase(), rows = p.rows.filter(r => (show === 'all' || r.action === show) && (!q || `${decode(r.from)} ${decode(r.to)}`.toLowerCase().includes(q))).sort((a, b) => FIRST.indexOf(a.action) - FIRST.indexOf(b.action));
  if (!rows.length) return '<p class="planner-more">No URL fits. Try another word, or show all.</p>';
  return table(['URL', 'Plan', 'New URL and reason', '<span class="sr-only">Change</span>'], rows.slice(0, MOST).map(r => [`<span class="planner-url">${esc(decode(r.from))}</span>`, what(r.action), r.action === 'keep' ? '<span class="planner-same">Same URL</span>' : `<span class="planner-url">${esc(decode(r.to))}</span><small>${esc(r.why)}</small>`, `<button type="button" class="link" data-edit="${esc(r.from)}">Change<span class="sr-only"> ${esc(decode(r.from))}</span></button>`]), 'URLs')
    + (rows.length > MOST ? `<p class="planner-more">The first ${MOST} of ${num(rows.length)}. The file has them all.</p>` : '');
};
/** Under the verdict, in one sentence. */
const first = (p: Plan): string => { const n = Math.min(3, openOf(p).length); return p.score === null ? summary(p) : n && p.score > p.before ? `Up from ${p.before}. ${n > 1 ? `These ${n === 2 ? 'two' : 'three'} come next.` : 'One more to go.'}` : n ? `All of it can be fixed before launch. ${n > 1 ? `Begin with these ${n === 2 ? 'two' : 'three'}.` : 'Begin with this one.'}` : issuesOf(p).length ? 'Everything is ticked off.' : 'Nothing stands in the way.'; };
/** What happens to the URLs, in one sentence. */
const summary = (p: Plan): string => {
  const { keep, redirect, check } = p.count, all = p.rows.length, name = NAMES[p.to];
  return keep === all ? `All ${num(all)} URLs can stay the same on ${name}.`
    : `${num(keep)} of ${num(all)} URLs can stay the same on ${name}${redirect ? `, ${num(redirect)} ${redirect === 1 ? 'needs' : 'need'} a redirect` : ''}${check ? `${redirect ? ' and' : ','} ${num(check)} ${check === 1 ? 'needs' : 'need'} a decision` : ''}.`;
};

/** The URLs by type and pattern, with what happens to each group. */
const ACTIONS: Action[] = ['keep', 'redirect', 'check'];
const inventory = (p: Plan): string => table(['Group', 'URLs', 'Keep', '301', 'By hand', '<span class="sr-only">Share</span>'], p.groups.map(g => [`${esc(g.name)}<small>${esc(g.pattern)}</small>`, num(g.rows.length), ...ACTIONS.map(a => { const n = g.rows.filter(r => r.action === a).length; return n ? num(n) : '<span class="planner-same">0</span>'; }), bars(g.rows)]), 'URLs by type');
const DECIDES: Record<Action, string> = { keep: 'keep their URL', redirect: 'need a redirect', check: 'need your decision' };
/** A platform with its logo, in a pill. */
const place = (name: string) => `<span class="planner-place"><span class="planner-tile" aria-hidden="true">${logoIn(name)}</span>${name}</span>`;
/** The top of the redirect plan: from where to where, what happens to the URLs in one sentence, the numbers, and the one rule that protects the traffic. */
const brief = (p: Plan): string => {
  const safe = p.keys.filter(k => k.row.action === 'keep').length, all = p.keys.length;
  return `<p class="planner-from">${p.from ? `${place(NAMES[p.from])}<i></i><span class="sr-only"> to </span>` : ''}${place(NAMES[p.to])}</p><h3>${summary(p)}${all ? ` ${safe === all ? 'Every key page stays where it is.' : `${safe} of ${all} key pages stay where they are.`}` : ''}</h3>`
    + facts([['URLs in the plan', num(p.rows.length)], ['Keep their URL', `${Math.round(p.count.keep / p.rows.length * 100)}%`], all ? ['Key pages that stay', num(safe), `of ${all}`] : ['Redirects in the file', num(p.redirects.length)], ['Time for the move', p.size === 'Large' ? 'On a call' : '3 to 4', p.size === 'Large' ? '' : 'weeks']])
    + `<div class="planner-site">${mapOf(p)}</div><p class="planner-warn"><strong>Keep the old website online</strong>${p.redirects.length ? ' until every redirect works and Search Console shows no new errors.' : ' until Search Console shows no new errors.'}</p>`;
};
/** One URL with a field for its new place. In the queue, and in the list after "Change". */
export const decideForm = (path: string, to: string, old: boolean): string => `<form class="planner-decide" data-path="${esc(path)}" novalidate><input aria-label="New URL for ${esc(decode(path))}" name="to" type="text" list="planner-urls" value="${esc(to)}" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="/new-page"><button type="submit">Redirect</button><button type="button" data-keep>${old ? 'Skip' : 'Keep URL'}</button></form>`;
const ASKS = 6;      // open decisions shown at once; the next one moves up
/** The URLs that wait for a decision: failing ones first. */
const queue = (p: Plan): string => {
  const n = p.asks.length, good = p.asks.filter(a => a.to).length, old = p.asks.filter(a => a.old).length;
  if (!n) return p.redirects.some(r => r.mine) ? '<div class="planner-box"><h3 tabindex="-1">Every URL has a place</h3><p class="planner-lede">Your decisions are in the redirect file below.</p></div>' : '';
  return `<div class="planner-box"><div class="planner-head"><h3 tabindex="-1">${n === 1 ? '1 URL needs' : `${num(n)} URLs need`} your decision</h3>${good > 1 ? `<button type="button" class="button button--sm" data-all>Use all ${num(good)} suggestions</button>` : ''}</div><p class="planner-lede">${[old ? `${num(old)} old ${old === 1 ? 'URL fails or takes' : 'URLs fail or take'} a detour today` : '', n > old ? `${num(n - old)} can’t move as ${n - old === 1 ? 'it is' : 'they are'}` : ''].filter(Boolean).join(', and ')}. Say where each one should lead, and it goes straight into your redirect file.</p><datalist id="planner-urls">${[...new Set(p.rows.filter(r => r.action !== 'check').map(r => r.to))].slice(0, 300).map(t => `<option value="${esc(t)}"></option>`).join('')}</datalist>`
    + `<ul class="planner-queue">${p.asks.slice(0, ASKS).map(a => `<li class="is-${a.old ? 'high' : 'check'}"><div>${url(a.path)}<small>${esc(a.why)}</small></div>${decideForm(a.path, a.to, a.old)}</li>`).join('')}</ul>${n > ASKS ? `<p class="planner-how">${num(n - ASKS)} more after these.</p>` : ''}</div>`;
};
const box = (title: string, text: string, body: string) => `<div class="planner-box"><h3>${title}</h3>${text && `<p class="planner-lede">${text}</p>`}${body}</div>`;
const ticks = (items: string[]) => `<ul class="planner-ticks">${items.map(t => `<li>${t}</li>`).join('')}</ul>`;
const url = (s: string) => `<span class="planner-url">${esc(decode(s))}</span>`;
/** Old URLs and redirects that fail today. Left out when there are none. */
const repair = (p: Plan): string => p.repairs.length ? box('Your domain takes a detour', 'Set this where you manage the domain, when you switch it to the new site.', `<div class="planner-table">${table(['Old URL', 'Today', 'Lead it to'], p.repairs.map(l => [url(l.path), esc(l.now), url(l.to)]), 'URLs to repair')}</div>`) : '';
const toolCards = (p: Plan): string => p.tools.length ? `<ul class="planner-tools">${p.tools.map(t => `<li><span class="planner-tile" aria-hidden="true">${logoIn(t.name) || iPlug}</span><div><h3>${esc(t.name)}</h3><span>${esc(t.job)}</span></div>${pill(t.now === 'again' ? 'high' : t.now === 'check' ? 'medium' : 'keep', DOES[t.now])}<p>${esc(t.how)} Seen ${t.seen === 'Homepage' ? 'on the homepage' : t.seen === 'Inside Tag Manager' ? 'inside Tag Manager' : `on ${esc(t.seen)}`}.</p></li>`).join('')}</ul>` : `<p class="planner-more">${p.score === null ? 'Enter your website instead of a list to see its forms and tools.' : 'We saw no forms or tools on the pages we read.'}</p>`;
/** How far the move is: the steps that are ticked off. */
const did = (p: Plan): string => { const all = p.todo.flatMap(t => t.items), n = all.filter(i => p.steps.has(i)).length; return `<strong>${n}</strong> of ${all.length} steps done<i style="--ring:${Math.round(n / all.length * 100)}"></i>`; };
/** When a phase is over, in one line. */
const ENDS = ['Every URL has a place and the content is saved.', 'The new site is complete on its staging URL.', 'The domain is switched and every redirect works.'];
/** The move as a schedule of four weeks, the three phases with their steps, and what the team gets. */
const move = (p: Plan): string => {
  const team = TEAM[p.to], large = p.size === 'Large';
  return `<div class="planner-box"><div class="planner-head"><h3>${large ? 'A large move, in three phases' : 'Three to four weeks, in three phases'}</h3><p class="planner-did-steps" data-part="did">${did(p)}</p></div><p class="planner-lede">${large ? 'The time is agreed on a call. ' : ''}Based on ${plural(p.rows.length, 'URL', 'URLs')}${p.tools.length ? ` and ${plural(p.tools.length, 'tool')}` : ''}${p.from ? `, and written for a move from ${NAMES[p.from]} to ${NAMES[p.to]}` : ''}.</p>`
    + (large ? '' : `<div class="planner-weeks" aria-hidden="true">${[1, 2, 3, 4].map(w => `<span>Week ${w}</span>`).join('')}${p.todo.map((t, i) => `<b class="is-phase-${i + 1}">${t.when}</b>`).join('')}<b>Old website stays online</b></div>`)
    + `<ol class="planner-steps">${p.todo.map((t, n) => `<li class="is-phase-${n + 1}"><div><h4>${t.when}</h4><span>${t.week}</span></div><ul class="planner-steplist">${t.items.map(i => `<li>${tick(i, p.steps.has(i), i)}</li>`).join('')}</ul><p><strong>Done when</strong>${ENDS[n]}</p></li>`).join('')}</ol></div>`
    + box('What changes for your team', '', `<div class="planner-team">${ticks(team.items)}<div><h4>If your security team asks</h4>${ticks(team.large)}<p class="planner-how">Stated by <a class="link" href="${team.href}" target="_blank" rel="noopener">${team.who}</a>, read in January 2027.</p></div></div>`);
};

/** Something to tick off: an issue or a step. */
const tick = (id: string, on: boolean, text: string, more = '') => `<label class="planner-tick"><input type="checkbox" data-done="${esc(id)}"${on ? ' checked' : ''}><span>${text}</span>${more}</label>`;
/** The result of the launch check (lib/migration-work.ts). */
export interface Landed { tested: number; wrong: { path: string; want: string; got: string }[] }
export const renderLanded = ({ tested, wrong }: Landed, example = false): string => {
  const right = tested - wrong.length;
  return `<div class="planner-landed"><p>${example ? pill('', 'Example') : ''}<strong>${right} of ${tested} land where planned</strong></p><div class="planner-bars" aria-hidden="true">${right ? `<i class="is-keep" style="flex-grow:${right}"></i>` : ''}${wrong.length ? `<i class="is-high" style="flex-grow:${wrong.length}"></i>` : ''}</div>`
    + (wrong.length ? `<div class="planner-table">${table(['Old URL', 'Should open', 'Today'], wrong.slice(0, 20).map(w => [url(w.path), url(w.want), esc(w.got)]), 'URLs that don’t land where planned')}</div>${wrong.length > 20 ? `<p class="planner-how">and ${wrong.length - 20} more</p>` : ''}` : '<p class="planner-sub">Nothing to correct.</p>') + '</div>';
};
const landedExample = (p: Plan): string => { const two = p.redirects.slice(0, 2); return renderLanded({ tested: Math.min(80, p.rows.length), wrong: two.map((r, i) => ({ path: r.from, want: r.to, got: i ? 'Opens /blog' : 'Error 404' })) }, true); };
/** The score that stays in view beside the tabs. */
const live = (p: Plan): string => { const all = issuesOf(p).length, n = all - openOf(p).length, share = p.score ?? Math.round(p.count.keep / p.rows.length * 100); return `<span>${p.score === null ? `<strong>${share}%</strong> can stay` : `<strong>${p.score}</strong> of 100`}</span><span>${n} of ${all} fixed</span><i style="--ring:${share}"></i>`; };

type Part = 'facts' | 'did' | 'first' | 'live' | 'decide' | 'landed' | 'nmove' | `stays-${Target}` | 'card' | 'route' | 'sum' | 'size' | 'count' | 'fixes' | 'brief' | 'repair' | 'types' | 'rows' | 'keys' | 'tools' | 'move' | 'checks' | 'how' | 'nfixes' | 'nrows' | 'nkeys' | 'ntools' | 'rule';
export const renderPlan = (p: Plan): Record<Part, string> => {
  const filters: [string, string, number][] = [['all', 'All', p.rows.length], ['keep', 'Keep', p.count.keep], ['redirect', 'Redirect', p.count.redirect], ['check', 'By hand', p.count.check]];
  const fixes = issuesOf(p), top = openOf(p).slice(0, 3), steps = p.todo.flatMap(t => t.items);
  const note = (f: Finding, i: number) => `<li class="is-${f.level}" data-nth="${i}" tabindex="-1"><div class="planner-what"><h4>${esc(f.title)}</h4><p>${esc(f.text)}</p>${f.items.length ? `<details><summary><span class="link">${f.total === 1 ? 'Show where' : f.total > f.items.length ? `Show the first ${f.items.length} of ${num(f.total)}` : `Show all ${num(f.total)}`}</span></summary><ul>${f.items.map(x => `<li class="planner-url">${esc(decode(x))}</li>`).join('')}${f.total > f.items.length ? `<li>and ${num(f.total - f.items.length)} more in the brief and the URL list</li>` : ''}</ul></details>` : ''}</div>${f.fix ? `<p class="planner-do"><strong>Do this</strong>${esc(f.fix)}</p>` : ''}${tick(f.id, f.done, `<span class="planner-todo">Mark as done${f.points && p.score !== null ? ` <b>+${f.points}</b>` : ''}</span><span class="planner-did">Done</span>`, `<span class="sr-only">: ${esc(f.title)}</span>`)}</li>`;
  const WHEN: [Level, string, string][] = [['high', 'Fix before you move', 'These can cost you visitors or leads on launch day.'], ['medium', 'Fix during the move', 'Easiest while each page is open anyway.'], ['low', 'Fix when you have time', 'Small things. None of them holds up the launch.']];
  const group = ([level, name, why]: (typeof WHEN)[number]) => { const all = fixes.filter(f => f.level === level), sum = all.reduce((n, f) => n + f.points, 0); return all.length ? `<section class="planner-group" aria-label="${name}"><div><h3>${name}</h3>${pill(level, `${all.length} ${level}`)}${sum && p.score !== null ? `<span>worth ${plural(sum, 'point')}</span>` : ''}</div><p class="planner-lede">${why}</p><ul class="planner-issues">${all.map(f => note(f, fixes.indexOf(f))).join('')}</ul></section>` : ''; };
  const line = (label: string, t: string) => `<div><dt>${label}</dt><dd>${t ? esc(t) : 'None yet. Write one while you move the page.'}</dd></div>`;
  const page = (k: Key, i: number) => `<li class="is-${k.row.action}"><details><summary><b>${i + 1}</b><span class="planner-page"><span class="planner-path">${esc(decode(k.path))}</span>${k.job ? pill('', k.job) : ''}<i style="--ring:${Math.round(k.links / Math.max(1, k.of) * 100)}"></i><small>${[k.links ? `Linked from ${k.links} of ${k.of} pages` : 'No links seen', k.row.action === 'keep' ? 'keeps its URL' : k.row.action === 'redirect' ? `moves to ${esc(decode(k.row.to))}` : 'needs your decision'].join(', ')}</small></span></summary>${k.read ? `<dl>${line('Title to keep', k.read.title)}${line('Description to keep', k.read.description)}</dl>` : '<p>We didn’t read this page in full. Copy its title and description by hand.</p>'}</details></li>`;
  return {
    card: cardOf(p), live: live(p), decide: queue(p), landed: landedExample(p), nmove: num(steps.filter(i => !p.steps.has(i)).length),
    ...Object.fromEntries(TARGETS.map(t => [`stays-${t}`, p.stays[t] === p.rows.length ? 'all stay' : `${num(p.stays[t])} stay`])) as Record<`stays-${Target}`, string>,
    route: `<strong>${esc(p.site)}</strong><span>${p.runs}</span>`,
    sum: `<div class="planner-verdict">${score(p)}<div><p class="planner-says">${verdict(p)}</p><p class="planner-sub">${first(p)}</p>${levels(p)}</div></div>`, facts: facts([['URLs found', num(p.rows.length)], ['Pages read in full', num(p.reads.length)], ['Issues to fix', num(openOf(p).length), `of ${fixes.length}`], p.dead ? [p.dead[2], num(p.dead[0]), `of ${p.dead[1]}`] : ['Need a redirect', num(p.redirects.length)]]), did: did(p),
    first: top.length ? `<h4>${p.score !== null && p.score > p.before ? 'Fix these next' : 'Fix these first'}</h4><ul>${top.map(f => `<li><button type="button" data-go="fixes" data-fix="${fixes.indexOf(f)}"><span>${pill(f.level, LEVEL[f.level])}${f.points && p.score !== null ? `<b>+${f.points}<span class="sr-only"> points</span></b>` : ''}</span><strong>${esc(f.title)}</strong><small>${esc(f.text)}</small></button></li>`).join('')}</ul>` : '',
    size: `Rather have us do it? ${p.price}`,
    types: inventory(p), brief: brief(p), repair: repair(p), tools: toolCards(p), move: move(p),
    rule: p.redirects.length ? `${plural(p.redirects.length, 'redirect')} in the file. ${p.to === 'framer' ? 'Framer advises against thousands at once.' : `${p.to === 'webflow' ? 'Webflow advises' : p.to === 'astro' ? 'Cloudflare Pages takes' : 'Vercel takes'} up to ${num(LIMITS[p.to])}.`}` : 'No URL has to change, so you need no redirect file.',
    count: filters.map(([id, label, n], i) => `<button type="button" data-show="${id}" aria-pressed="${!i}">${label} <strong>${num(n)}</strong></button>`).join(''),
    fixes: fixes.length ? WHEN.map(group).join('') : '<p class="planner-more">Nothing stands in the way.</p>',
    rows: renderRows(p),
    keys: p.keys.length ? `<ol class="planner-keys">${p.keys.map(page).join('')}</ol>` : '<p class="planner-more">Enter your website instead of a list, and we read your key pages.</p>',
    checks: `<ul class="planner-checks">${p.checks.map(c => `<li class="${c.ok === false ? 'is-wrong' : c.ok ? 'is-right' : ''}"><div><strong>${esc(c.name)}</strong><span class="sr-only">: </span><span>${esc(c.saw)}</span></div>${c.ok === false ? `<button type="button" class="link" data-go="fixes" data-fix="${c.fix}">See the fix</button>` : ''}</li>`).join('')}</ul>`,
    how: `We read public pages only and store nothing. Based on ${esc(p.how.join(', '))}.${p.score === null ? '' : ' <a class="link" href="#score">How the score works</a>'}`,
    nfixes: num(openOf(p).length), nrows: num(p.redirects.length + p.count.check), nkeys: num(p.keys.length), ntools: num(p.tools.length),
  };
};

const PROBLEMS: Record<string, string> = {
  address: 'Enter a website, like yourcompany.com.', unreachable: 'We couldn’t open this site. Check the spelling, or paste your list under Options.',
  blocked: 'This site turns automatic visitors away. Paste your URLs under Options instead.', busy: 'That was a lot of plans. Try again in a minute.',
  list: 'We found no URLs in your list. Put one on each line, like /pricing.', other: 'The scan didn’t work. Try again, or paste your URLs under Options.',
};
export const problem = (id: string) => PROBLEMS[id] ?? PROBLEMS.other!;

const save = (name: string, type: string, text: string) => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
};
/** What a button under the plan does; answers what the button says afterwards. */
export async function deliver(plan: Plan, job: string): Promise<string> {
  if (job === 'redirects') {
    if (!plan.redirects.length) return 'No redirects needed';
    const f = redirectFile(plan); save(f.name, f.type, f.text); return 'Downloaded';
  }
  if (job === 'cloudflare') { if (!plan.redirects.length) return 'No redirects needed'; save('cloudflare-bulk-redirects.csv', 'text/csv', cloudflareFile(plan)); return 'Downloaded'; }
  if (job === 'mail') { location.href = `mailto:?subject=${encodeURIComponent(`Migration plan for ${plan.site}`)}&body=${encodeURIComponent(`${summary(plan)}\n\n${issuesOf(plan).map(f => `- ${f.title}`).join('\n')}\n\n${location.href}`)}`; return 'Opening your email'; }
  if (job === 'addresses') { save('urls.csv', 'text/csv', addressFile(plan)); return 'Downloaded'; }
  if (job === 'text') { save(`migration-brief-${plan.site.replace(/[^a-z0-9.-]/gi, '-')}.md`, 'text/markdown', planText(plan)); return 'Downloaded'; }
  if (job === 'print') { const all = [...document.querySelectorAll<HTMLDetailsElement>('.planner details')]; const was = all.map(d => [d.getAttribute('name') ?? '', d.open] as const); all.forEach(d => { d.removeAttribute('name'); d.open = true; }); print(); all.forEach((d, i) => { d.open = was[i]![1]; d.setAttribute('name', was[i]![0]); }); return 'Save as PDF'; }
  try { await navigator.clipboard.writeText(location.href); return 'Copied'; } catch { return 'Copying was blocked'; }
}
