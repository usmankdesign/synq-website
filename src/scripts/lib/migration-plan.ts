/* Migration plan: turns the public addresses of a website into a plan for another platform. Pure functions without the DOM, so the same code
 * draws the example while the page is built (src/components/MigrationPlanner.astro) and a visitor's own plan in the browser
 * (src/scripts/pages/migration-planner.ts, which loads this file when the form is used). The facts come from functions/api/plan.ts.
 * The rules follow each platform's own help pages; their links are in src/data/migration-planner.json. Recheck both together. */

import iPath from '../../icons/service/path.svg?raw';
import iEye from '../../icons/service/magnifier.svg?raw';
import iWrench from '../../icons/service/wrench.svg?raw';
import iShield from '../../icons/service/shield.svg?raw';
import iGauge from '../../icons/service/gauge.svg?raw';
import iLink from '../../icons/service/repeat.svg?raw';
import iSign from '../../icons/service/signpost.svg?raw';
import iHand from '../../icons/service/checklist.svg?raw';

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
type Action = 'keep' | 'redirect' | 'check';
interface Row { from: string; to: string; action: Action; why: string; group: string }
interface Group { name: string; pattern: string; rows: Row[]; kind: string }
type Level = 'high' | 'medium' | 'low' | 'good';
interface Finding { level: Level; title: string; text: string; fix: string; items: string[]; total: number; show?: Action }
interface Key { path: string; job: string; links: number; of: number; read?: Read; row: Row }
interface Tool { name: string; job: string; seen: string; now: Action | 'again'; how: string }
interface Check { name: string; saw: string; ok: boolean | null; fix?: number }      // null: a fact without a verdict
export interface Plan {
  site: string; from: Source | null; to: Target; rows: Row[]; groups: Group[]; redirects: Row[]; findings: Finding[]; keys: Key[]; tools: Tool[]; checks: Check[]; team: string[]; score: number | null; how: string[]; todo: { when: string; week: string; items: string[] }[];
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
  if (FILE.test(clean)) return ['file', 'Files', '/….pdf, .jpg'];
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
/** What is different for the people who look after the site. */
const TEAM: Record<Target, string[]> = {
  webflow: ['Marketing changes text, pictures and CMS items in the browser.', 'Hosting and the certificate are part of the site plan.', 'New page types need someone who knows Webflow.'],
  framer: ['Marketing changes pages and CMS items in the browser.', 'Hosting and the certificate are part of the site plan.', 'The site runs on Framer only, so keep a copy of your content.'],
  astro: ['You own the code and can host it almost anywhere.', 'Choose how people edit: a CMS, or files in the repository.', 'New page types need a developer or an AI assistant.'],
  nextjs: ['You own the code and can host it almost anywhere.', 'Choose how people edit: a CMS, or files in the repository.', 'Someone keeps the framework up to date.'],
};

const COST: Record<Level, number> = { high: 8, medium: 4, low: 1, good: 0 };      // points each finding takes off the score
export const buildPlan = (scan: Scan, to: Target, from: Source | null = scan.platform): Plan => {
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
    if (taken.has(r.to) || ends.has(r.to)) { r.action = 'check'; r.why = 'Another page already has this URL'; } else ends.set(r.to, r);
  }
  const count = { keep: 0, redirect: 0, check: 0 };
  for (const r of rows) count[r.action]++;
  const order = ['page', 'post', 'collection', 'shop', 'archive', 'legal', 'file', 'query'];
  const sorted = [...groups.values()].sort((a, b) => order.indexOf(a.kind) - order.indexOf(b.kind) || b.rows.length - a.rows.length);
  const redirects = rows.filter(r => r.action === 'redirect');

  const single = sorted.filter(g => g.kind === 'page').reduce((n, g) => n + g.rows.length, 0), sets = sorted.filter(g => ['post', 'collection', 'shop'].includes(g.kind)).length;
  const size = single > 60 || rows.length > 800 || sets > 6 ? 'Large' : single > 15 || rows.length > 120 || sets > 2 ? 'Medium' : 'Small';
  const shop = groups.has('shop'), n = (x: number) => x.toLocaleString('en-US');

  const findings: Finding[] = [], find = (level: Level, title: string, text: string, fix = '', items: string[] = [], total = items.length) => { findings.push({ level, title, text, fix, items: items.slice(0, 8), total }); };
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
  if (broken.length) find('medium', `${plural(broken.length, 'link')} on your pages ${broken.length === 1 ? 'is' : 'are'} broken`, 'Visitors reach a dead end today, and a rebuild copies the links along.', 'Correct them while the content moves.', broken.map(t => t.path));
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
  const score = scan.reads ? Math.max(5, 100 - findings.reduce((sum, f) => sum + COST[f.level], 0) - Math.round(share * 10)) : null;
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
    { when: 'Launch', week: big ? 'Last' : 'Week 4', items: [redirects.length ? IMPORT[to] : 'Open your ten most visited pages on the new site before you switch the domain.', 'Send Google the new sitemap, then look for missing pages every day in the first two weeks.', 'Keep the redirects for at least a year, which is Google’s advice. We would never remove them.'] },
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
    scan.old ? see('Old URLs', `${old.length} from your list tested, ${gone.length} lead nowhere`, /already/) : fact('Old URLs', 'None given. Paste them under More options to test them'),
    see('Cookies', banner ? `${banner}${early.length ? '' : trackers.length ? ', and no tracker seen that starts before it' : ''}` : early.length ? 'No banner we know' : 'No banner, and no tracker that starts at once', /^Tracking/),
    see('Structured data', open.some(r => r.schema) ? listed([...new Set(open.flatMap(r => r.types ?? []))].slice(0, 4)) || 'On the pages we read' : 'None on the pages we read', /^No structured/),
    fact('llms.txt', scan.llms ? 'You have one' : 'Not there. It’s optional'),
  ];
  return { site: scan.site, from, to, rows, groups: sorted, redirects, findings, keys, tools: kit, checks, team: TEAM[to], score, how, reads, todo, size, templates: single + sets * 2, count,
    why: `${plural(single, 'single page')}${sets ? ` and ${plural(sets, 'set')} of CMS content` : ''}`,
    time: size === 'Large' ? 'Agreed on a call' : 'Three to four weeks', price: 'From $4,500' };
};
const listed = (a: string[]) => a.length < 2 ? a[0] ?? '' : a.slice(0, -1).join(', ') + ' and ' + a.at(-1);

/** The redirects in the form the new platform takes. */
export const redirectFile = ({ to, redirects }: Plan): { name: string; type: string; text: string } => {
  const csv = (s: string) => /[",\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
  if (to === 'webflow') return { name: 'webflow-redirects.csv', type: 'text/csv', text: redirects.map(r => `${csv(r.from.replace(/[%\-&*()=_+?]/g, '%$&'))},${csv(r.to)}`).join('\n') + '\n' };
  if (to === 'framer') return { name: 'framer-redirects.csv', type: 'text/csv', text: 'from,to\n' + redirects.map(r => `${csv(r.from)},${csv(r.to)}`).join('\n') + '\n' };
  if (to === 'astro') return { name: '_redirects', type: 'text/plain', text: redirects.map(r => `${r.from} ${r.to} 301`).join('\n') + '\n' };
  return { name: 'vercel.json', type: 'application/json', text: JSON.stringify({ redirects: redirects.map(r => ({ source: r.from.replace(/[()[\]{}:*+?\\]/g, '\\$&'), destination: r.to, permanent: true })) }, null, 2) + '\n' };
};
/** The same redirects for a domain on Cloudflare, whatever the site runs on: source, target, status, query string, subdomains such as www. */
const cloudflareFile = (p: Plan) => p.redirects.filter(r => !/[?,]/.test(r.from + r.to)).map(r => `${p.site}${r.from},https://${p.site}${r.to},301,,TRUE`).join('\n') + '\n';
/** Every address with its decision, for a spreadsheet. A cell that a spreadsheet would run as a formula gets a quote in front. */
export const addressFile = (plan: Plan): string => {
  const cell = (s: string) => `"${(/^[=+\-@\t]/.test(s) ? "'" + s : s).replaceAll('"', '""')}"`;
  return ['Old URL,New URL,What to do,Why,Group', ...plan.rows.map(r => [r.from, r.to, LABEL[r.action], r.why, r.group].map(cell).join(','))].join('\n') + '\n';
};
const LEVEL: Record<Level, string> = { high: 'High', medium: 'Medium', low: 'Low', good: 'Good' };
const LABEL: Record<Action, string> = { keep: 'Keep', redirect: '301 redirect', check: 'Check by hand' };
const DOES: Record<Tool['now'], string> = { keep: 'Carries over', redirect: '', check: 'Set up with care', again: 'Build again' };
const whyOf = (k: Key) => [k.job, k.links ? `linked from ${k.links} of ${k.of} pages` : ''].filter(Boolean).join(', ');
const nowOf = ({ row: r }: Key) => r.action === 'keep' ? 'Stays' : r.action === 'redirect' ? `Moves to ${r.to}` : 'Check by hand';
/** The plan as plain text: to paste into a document, or into Claude or ChatGPT as the brief for the move. */
export const planText = (p: Plan): string => {
  const route = `${p.from ? NAMES[p.from] + ' to ' : 'a move to '}${NAMES[p.to]}`;
  return [`# Migration plan: ${p.site}, ${route}`, '', `${p.rows.length} URLs: ${p.count.keep} stay, ${p.count.redirect} get a 301 redirect, ${p.count.check} to check by hand.`, `Size: ${p.size} (${p.why}).`,
    '', '## Rules for the move', '- Keep every URL as it is unless the list below says otherwise.', '- One 301 redirect for each changed URL, straight to its new place.', '- Keep titles, descriptions, canonicals and structured data the same on each page.', '- Change nothing in the copy during the move.',
    '', '## URLs by group', ...p.groups.map(g => `- ${g.name} (${g.pattern}): ${g.rows.length}`),
    ...(p.score === null ? [] : ['', `Ready to move: ${p.score} out of 100.`]), '', '## What we found', ...p.findings.flatMap(f => [`- [${LEVEL[f.level]}] ${f.title}. ${f.text} ${f.fix}`.trim(), ...f.items.map(i => `  - ${i}`), ...(f.total > f.items.length ? [`  - and ${f.total - f.items.length} more`] : [])]),
    ...(p.keys.length ? ['', '## Pages to protect', ...p.keys.map(k => `- ${k.path} (${whyOf(k)}): ${nowOf(k)}`)] : []), ...(p.reads.length ? ['', '## Titles and descriptions to keep', ...p.reads.filter(r => r.status === 200).map(r => `- ${r.path} | ${r.title || 'no title'} | ${r.description || 'no description'}${r.types?.length ? ` | ${r.types.join(', ')}` : ''}`)] : []),
    ...(p.tools.length ? ['', '## Tools and forms', ...p.tools.map(t => `- ${t.name} (${t.job.toLowerCase()}, ${t.seen}): ${DOES[t.now]}. ${t.how}`)] : []),
    ...p.todo.flatMap(t => ['', `## ${t.when} (${t.week.toLowerCase()})`, ...t.items.map(i => `- [ ] ${i}`)]),
    '', `## Redirects (${p.redirects.length})`, ...p.redirects.map(r => `${r.from} -> ${r.to}`), '', '## Check by hand', ...p.rows.filter(r => r.action === 'check').map(r => `${r.from}: ${r.why}`), '', 'Made with https://synq.design/tools/migration-planner', ''].join('\n');
};

/* The parts of the plan as markup. Everything that comes from a website passes esc(). */
const esc = (s: string) => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]!));
const pathOf = (s: string) => `<span class="planner-path">${esc(decode(s))}</span>`;
const verdict = (p: Plan) => p.score === null ? 'Your URLs are sorted' : p.score >= 80 ? 'Ready to move' : p.score >= 50 ? 'Almost ready to move' : 'Not ready to move yet';
const num = (x: number) => x.toLocaleString('en-US');
/* The card beside the form is one report with two states: reading and read. Both have the name on top, one large number with a sentence, a gauge and a list, so nothing jumps when the result arrives. */
const gauge = (x: number) => `<div class="planner-gauge" style="--gauge:${x}%" aria-hidden="true"></div>`;
const head = (site: string, text: string) => `<div class="planner-id"><p class="planner-says">${esc(site)}</p><p class="planner-sub">${esc(text)}</p></div>`;
const figure = (big: string, unit: string, title: string, text: string) => `<div class="planner-figure"><p class="planner-big"><strong>${big}</strong><span>${unit}</span></p><div><p class="planner-says">${title}</p><p class="planner-sub">${text}</p></div></div>`;
/** A plan: the score, three numbers, and what to fix first. */
const cardOf = (p: Plan): string => {
  const todo = p.findings.filter(f => f.level !== 'good'), high = todo.filter(f => f.level === 'high').length, keep = Math.round(p.count.keep / p.rows.length * 100);
  return head(p.site, `${p.from ? NAMES[p.from] + ' to ' : 'Moving to '}${NAMES[p.to]}`)
    + (p.score === null ? figure(num(p.rows.length), p.rows.length === 1 ? 'URL' : 'URLs', verdict(p), `${keep}% can keep their path`) + gauge(keep)
      : figure(String(p.score), 'of 100', verdict(p), todo.length ? `${plural(todo.length, 'issue')} to fix${high ? `, ${high} with high risk` : ''}` : 'Nothing to fix first') + gauge(p.score))
    + chips(p.score === null ? urlChips(p) : [urlChips(p)[0]!, ['checks', '', iEye, 'Pages checked in full', num(p.reads.length)], issueChip(p), keyChip(p)]);
};
/* Small number cards with an icon. Each leads to its part of the plan. */
type Chip = [go: string, show: string, icon: string, label: string, n: string];
const chips = (all: Chip[]) => `<ul class="planner-chips">${all.map(([go, show, icon, label, n]) => `<li><button type="button" data-go="${go}"${show ? ` data-with="${show}"` : ''}>${icon}<span>${label}</span><strong>${n}</strong></button></li>`).join('')}</ul>`;
const urlChips = (p: Plan): Chip[] => [['rows', 'all', iPath, 'URLs found', num(p.rows.length)], ['rows', 'keep', iLink, 'Keep their path', num(p.count.keep)], ['rows', 'redirect', iSign, 'Need a 301 redirect', num(p.count.redirect)], ['rows', 'check', iHand, 'Check by hand', num(p.count.check)]];
const issueChip = (p: Plan): Chip => ['fixes', '', iWrench, 'Issues found', num(p.findings.filter(f => f.level !== 'good').length)];
const keyChip = (p: Plan): Chip => ['keys', '', iShield, 'Pages to protect', num(p.keys.length)];
/** A word in a pill, colored by weight: rose, butter, gray, mint. */
const pill = (tone: Level | '', text: string) => `<span class="planner-pill${tone ? ` is-${tone}` : ''}">${text}</span>`;
/** The card while a website is read. done: how many of the steps are finished. */
export const STEPS = ['Opening your website', 'Reading your sitemaps', 'Reading your key pages', 'Testing links and redirects', 'Putting your plan together'];
export const renderScan = (site: string, done: number, found: number): string =>
  head(site, 'Reading your public pages') + figure(num(found), found === 1 ? 'URL' : 'URLs', 'Found so far', 'This takes about ten seconds') + gauge(Math.max(6, Math.round(done / STEPS.length * 100)))
  + `<ol class="planner-list planner-list--steps">${STEPS.map((s, i) => `<li class="${i < done ? 'is-done' : i === done ? 'is-now' : ''}"><strong>${s}</strong><span>${i < done ? 'Done' : i === done ? 'Now' : ''}</span></li>`).join('')}</ol>`;

/** What happens to an address: a mark and the word, so the color never stands alone. */
const what = (a: Action) => `<span class="planner-do"><i class="is-${a}" aria-hidden="true"></i>${LABEL[a]}</span>`;
const table = (head: string[], rows: string[][], label: string) => `<table aria-label="${label}"><thead><tr>${head.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => i ? `<td data-label="${head[i]}">${c}</td>` : `<th scope="row">${c}</th>`).join('')}</tr>`).join('')}</tbody></table>`;
const MOST = 100;      // rows drawn at once; the file has them all
/** The address list: every row, or those with one decision and some text in them. */
export const renderRows = (p: Plan, show = 'all', text = ''): string => {
  const q = text.trim().toLowerCase(), rows = p.rows.filter(r => (show === 'all' || r.action === show) && (!q || `${decode(r.from)} ${decode(r.to)}`.toLowerCase().includes(q)));
  if (!rows.length) return '<p class="planner-more">No URL fits. Try another word, or show all.</p>';
  return table(['Old URL', `On ${NAMES[p.to]}`, 'What to do'], rows.slice(0, MOST).map(r => [pathOf(r.from), r.action === 'keep' ? '<span class="planner-same">Same URL</span>' : `${pathOf(r.to)}<small>${esc(r.why)}</small>`, what(r.action)]), 'URLs')
    + (rows.length > MOST ? `<p class="planner-more">The first ${MOST} of ${num(rows.length)}. The file has them all.</p>` : '');
};
/** One address on all four platforms. */
export const checkOne = (text: string): Record<string, { to: string; what: string }> => {
  const typed = text.trim().replace(/\s+/g, '%20'), scan = fromList(/^(https?:|\/)/.test(typed) ? typed : '/' + typed.replace(/^[^/]+\.[a-z]{2,}(?=\/)\//i, ''));
  const path = scan?.pages[0]?.[0] ?? '/', [kind] = kindOf(path, '', new Map(), SELLS.test(path));
  return Object.fromEntries((Object.keys(LIMITS) as Target[]).map(id => {
    const [next, action, why] = route(path, kind, id, 'blog');
    return [id, { to: `${pathOf(next)}<small>${esc(why)}</small>`, what: what(action) }];
  }));
};

/** The plan in two sentences. */
const summary = (p: Plan): string => {
  const { keep, redirect, check } = p.count, all = p.rows.length, first = p.findings.find(f => f.level === 'high' && !f.show);
  const stay = keep === all ? `All ${num(all)} URLs can stay on ${NAMES[p.to]}.` : `${num(keep)} of ${num(all)} URLs can stay on ${NAMES[p.to]}${redirect ? `, ${num(redirect)} ${redirect === 1 ? 'gets' : 'get'} a redirect` : ''}${check ? `${redirect ? ' and' : ','} ${num(check)} ${check === 1 ? 'needs' : 'need'} a decision` : ''}.`;
  return `${stay} ${first ? `Fix first: ${first.title.charAt(0).toLowerCase()}${first.title.slice(1)}.` : p.score !== null && p.score >= 80 ? 'Nothing big stands in the way.' : ''}`.trim();
};
/** The first part of the workspace: four numbers, what to fix first, and every URL by type. */
const overview = (p: Plan): string => {
  const parts: Action[] = ['keep', 'redirect', 'check'], bar = (c: Record<Action, number>) => `<span class="planner-share" aria-hidden="true">${parts.filter(a => c[a]).map(a => `<i class="is-${a}" style="flex-grow:${c[a]}"></i>`).join('')}</span>`;
  const issues = p.findings.filter(f => f.level !== 'good'), fit = p.groups.length > 6 ? 5 : 6, rest = p.groups.slice(fit);
  const shown = [...p.groups.slice(0, fit), ...(rest.length ? [{ name: 'Other', pattern: `${rest.length} small groups`, rows: rest.flatMap(g => g.rows) }] : [])];
  const groups = shown.map(g => {
    const c = { keep: 0, redirect: 0, check: 0 }; for (const x of g.rows) c[x.action]++;
    const words = parts.filter(a => c[a]).map(a => `${num(c[a])} ${a === 'keep' ? 'keep' : a === 'redirect' ? 'redirect' : 'by hand'}`).join(', ');
    return `<li><p><strong>${esc(g.name)}</strong><small>${esc(g.pattern)}</small></p>${bar(c)}<span>${words}</span></li>`;
  }).join('');
  return `<p class="planner-sum">${esc(summary(p))}</p>${chips(p.score === null ? urlChips(p) : [['checks', '', iGauge, 'Readiness score', `${p.score}<small>of 100</small>`], urlChips(p)[0]!, issueChip(p), keyChip(p)])}`
    + `<div class="planner-pair"><section><h4>Fix first</h4><ul class="planner-first">${issues.slice(0, 6).map((f, i) => `<li><button type="button" data-go="fixes" data-fix="${i}"><strong>${esc(f.title)}</strong>${pill(f.level, LEVEL[f.level])}</button></li>`).join('') || '<li>Nothing stands in the way.</li>'}</ul></section>`
    + `<section><h4>URL inventory</h4>${bar(p.count)}<div class="planner-legend">${parts.map(a => `<button type="button" data-go="rows" data-with="${a}"><i class="is-${a}" aria-hidden="true"></i>${LABEL[a]} <strong>${num(p.count[a])}</strong></button>`).join('')}</div><ul class="planner-types">${groups}</ul></section></div>`;
};

export const renderPlan = (p: Plan): Record<'card' | 'route' | 'overview' | 'count' | 'size' | 'fixes' | 'rows' | 'keys' | 'tools' | 'checks' | 'todo' | 'how' | 'nfixes' | 'nrows' | 'nkeys' | 'ntools' | 'ntodo', string> => {
  const filters: [string, string, number][] = [['all', 'All', p.rows.length], ['keep', 'Keep', p.count.keep], ['redirect', '301', p.count.redirect], ['check', 'By hand', p.count.check]];
  // an issue is a card: how much it can hurt, what it is, and below it what to do and where
  const note = (f: Finding, i: number) => `<li>${pill(f.level, `${LEVEL[f.level]} risk`)}<h4>${esc(f.title)}${f.total > 1 && !/\d/.test(f.title) ? ` <span class="planner-pill">${num(f.total)}</span>` : ''}</h4><p>${esc(f.text)}</p><details name="fix" data-nth="${i}"><summary><span class="link">How to fix it</span></summary><div><p>${esc(f.fix)}</p>${f.items.length ? `<h5>Where</h5><ul>${f.items.slice(0, 6).map(x => `<li class="planner-path">${esc(decode(x))}</li>`).join('')}${f.total > 6 ? `<li>and ${num(f.total - Math.min(6, f.items.length))} more</li>` : ''}</ul>` : ''}${f.show ? `<button type="button" class="button button--secondary button--sm" data-go="rows" data-with="${f.show}">See them in the list</button>` : ''}</div></details></li>`;
  // a key page: what it has today, so the new one can have the same
  const text = (label: string, t: string, best: string) => `<h5>${label}${t ? `, ${t.length} characters` : ''}</h5><p>${t ? esc(t) : best}</p>`;
  const page = (k: Key, i: number) => `<details name="key"${i ? '' : ' open'}><summary><strong class="planner-path">${esc(decode(k.path))}</strong><span>${k.job}</span></summary><div><h4>${esc(nowOf(k) === 'Stays' ? 'This URL keeps its path' : nowOf(k))}</h4><p>${k.links ? `Linked from ${k.links} of the ${k.of} pages we read.` : 'Worth protecting for what it does.'}${k.read?.forms.length ? ' It has a form.' : ''}</p>${k.read ? text('Title to keep', k.read.title, 'None yet. Write one while you move the page.') + text('Description to keep', k.read.description, 'None yet. Write one while you move the page.') + `<h5>Structured data to keep</h5><p>${k.read.types?.length ? esc(k.read.types.join(', ')) : k.read.schema ? 'Yes, copy it as it is.' : 'None yet.'}</p>` : '<h5>Title and description</h5><p>We didn’t read this page. Copy them by hand.</p>'}</div></details>`;
  const fixes = p.findings.filter(f => f.level !== 'good'), good = p.findings.filter(f => f.level === 'good');
  return {
    card: cardOf(p), overview: overview(p),
    route: `<strong>${esc(p.site)}</strong><span>${p.from ? NAMES[p.from] + ' to ' : 'Moving to '}${NAMES[p.to]}</span>`,
    count: filters.map(([id, label, n], i) => `<button type="button" data-show="${id}" aria-pressed="${!i}">${i ? `<i class="is-${id}" aria-hidden="true"></i>` : ''}${label} <strong>${num(n)}</strong></button>`).join(''),
    size: `<dt>${p.size} move</dt><dd>${p.why}</dd><dt>${p.price}</dt><dd>Done by Synq${p.size === 'Large' ? ', the time is agreed on a call' : ` in ${p.time.toLowerCase()}`}</dd>`,
    fixes: `<ul class="planner-issues">${fixes.map(note).join('')}</ul>${good.length ? `<ul class="planner-good" aria-label="What is good already">${good.map(f => `<li>${esc(f.title)}</li>`).join('')}</ul>` : ''}`,
    rows: renderRows(p),
    keys: p.keys.length ? `<div class="planner-fixes planner-keys">${p.keys.map(page).join('')}</div>` : '<p class="planner-more">Enter your website instead of a list, and we read your key pages.</p>',
    tools: p.tools.length ? table(['Tool', 'What it does', 'Seen on', `On ${NAMES[p.to]}`], p.tools.map(t => [esc(t.name), esc(t.job), esc(t.seen), `${pill(t.now === 'again' ? 'high' : t.now === 'check' ? 'medium' : 'good', DOES[t.now])}<small>${esc(t.how)}</small>`]), 'Tools and forms') : `<p class="planner-more">${p.score === null ? 'Enter your website instead of a list, and we look for forms and tools.' : 'We saw no form and no tool we know.'}</p>`,
    checks: table(['Check', 'What we saw', 'Result'], p.checks.map(c => [esc(c.name), esc(c.saw), c.ok === null ? '<span class="planner-same">Good to know</span>' : c.ok ? '<span class="planner-ok">Fine</span>' : `<button type="button" class="link" data-go="fixes" data-fix="${c.fix}">See the fix</button>`]), 'What we checked'),
    todo: `<ol class="planner-steps">${p.todo.map(t => `<li><h4>${t.when} <span>${t.week}</span></h4>${t.items.map(i => `<label><input type="checkbox"><span>${esc(i)}</span></label>`).join('')}</li>`).join('')}</ol><div class="planner-team"><h4>What changes for your team on ${NAMES[p.to]}</h4><ul>${p.team.map(t => `<li>${esc(t)}</li>`).join('')}</ul></div>`,
    how: `Based on: ${esc(p.how.join(' · '))}.${p.score === null ? '' : ' <a class="link" href="#score">How the score works</a>'}`,
    nfixes: num(fixes.length), nrows: num(p.rows.length), nkeys: num(p.keys.length), ntools: num(p.tools.length), ntodo: num(p.todo.reduce((n, t) => n + t.items.length, 0)),
  };
};

const PROBLEMS: Record<string, string> = {
  address: 'Enter a website, like yourcompany.com.', unreachable: 'We couldn’t open this site. Check the spelling, or paste your list under More options.',
  blocked: 'This site turns automatic visitors away. Paste your URLs under More options instead.', busy: 'That was a lot of plans. Try again in a minute.',
  list: 'We found no URLs in your list. Put one on each line, like /pricing.', other: 'The scan didn’t work. Try again, or paste your URLs under More options.',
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
  if (job === 'mail') { location.href = `mailto:?subject=${encodeURIComponent(`Migration plan for ${plan.site}`)}&body=${encodeURIComponent(`${summary(plan)}\n\n${location.href}`)}`; return 'Email it'; }
  if (job === 'addresses') { save('urls.csv', 'text/csv', addressFile(plan)); return 'Downloaded'; }
  if (job === 'text') { save(`migration-brief-${plan.site.replace(/[^a-z0-9.-]/gi, '-')}.md`, 'text/markdown', planText(plan)); return 'Downloaded'; }
  if (job === 'print') { const all = [...document.querySelectorAll<HTMLDetailsElement>('.planner details')]; const was = all.map(d => [d.getAttribute('name') ?? '', d.open] as const); all.forEach(d => { d.removeAttribute('name'); d.open = true; }); print(); all.forEach((d, i) => { d.open = was[i]![1]; d.setAttribute('name', was[i]![0]); }); return 'Save as PDF'; }
  try { await navigator.clipboard.writeText(location.href); return 'Copied'; } catch { return 'Copying was blocked'; }
}
