/* Migration plan: turns the public addresses of a website into a plan for another platform. Pure functions without the DOM, so the same code
 * draws the example while the page is built (src/components/MigrationPlanner.astro) and a visitor's own plan in the browser
 * (src/scripts/pages/migration-planner.ts, which loads this file when the form is used). The facts come from functions/api/plan.ts.
 * The rules follow each platform's own help pages; their links are in src/data/migration-planner.json. Recheck both together. */

export type Source = 'wordpress' | 'webflow' | 'framer' | 'wix' | 'squarespace' | 'shopify' | 'hubspot' | 'ghost' | 'drupal' | 'astro' | 'nextjs';
export type Target = 'webflow' | 'framer' | 'astro' | 'nextjs';
export interface Scan {
  site: string; platform: Source | null; pages: [path: string, hint: string][]; capped: boolean; sitemaps: number; robots: boolean; llms: boolean; blocked: string[];
  title: boolean; description: boolean; schema: boolean; forms: boolean; tools: string[]; languages: number;
  samples: { path: string; status: number; title: boolean; description: boolean; noindex: boolean }[];
  list?: boolean;      // pasted by the visitor: only the addresses are known
}
type Action = 'keep' | 'redirect' | 'check';
interface Row { from: string; to: string; action: Action; why: string; group: string }
interface Group { name: string; pattern: string; rows: Row[]; kind: string }
interface Note { tone: 'rose' | 'butter' | 'mint'; title: string; text: string }
export interface Plan {
  site: string; from: Source | null; to: Target; rows: Row[]; groups: Group[]; redirects: Row[]; notes: Note[]; todo: { when: string; items: string[] }[];
  size: 'Small' | 'Medium' | 'Large'; why: string; templates: number; time: string; price: string; count: Record<Action, number>;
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
  return pages.length ? { site: site ?? 'Your site', platform: null, pages: pages.map(p => [p, '']), capped: false, sitemaps: 0, robots: true, llms: true, blocked: [], title: true, description: true, schema: true, forms: false, tools: [], languages: 0, samples: [], list: true } : null;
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

/** Where one address goes on the new platform, and why. */
const route = (path: string, kind: string, to: Target, blog: string): [to: string, action: Action, why: string] => {
  const code = to === 'astro' || to === 'nextjs';
  const [clean = '/'] = path.split('?'), depth = (p: string) => p.replace(LANGUAGE, '').split('/').filter(Boolean).length, lang = clean.match(LANGUAGE)?.[0] ?? '';
  if (kind === 'query') return [clean, 'check', code ? 'Redirect files match the path, not what follows the question mark' : 'Test this one by hand after the import'];
  if (kind === 'file') return code ? [path, 'keep', 'Files keep their path in the public folder'] : [path, 'check', `${NAMES[to]} gives uploaded files a new address`];
  const list = /\/page\/\d+$/.test(clean) ? clean.replace(/\/page\/\d+$/, '') || '/' : '';
  if (list && (code || !ARCHIVE.test(list))) return [list, 'redirect', 'Page 2 and up lead to the list'];
  if (kind === 'archive' && !code) return [`${lang}/${blog}`, 'redirect', 'Topic lists lead to the articles'];
  let next = clean, why = '';
  if (/\.(html?|php|aspx?)$/i.test(next)) { next = next.replace(/(\/index)?\.(html?|php|aspx?)$/i, '') || '/'; why = 'The file ending goes'; }
  const dated = next.match(DATED);
  if (!code && dated) { next = `${lang}/${blog}/${dated[1]}`; why = 'CMS articles have no date in the address'; }
  else if (!code && kind === 'post' && depth(clean) === 1) { next = `${lang}/${blog}${next.slice(lang.length)}`; why = 'CMS articles sit in a folder'; }
  if (to === 'webflow') {
    const plain = decode(next).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[_\s]+/g, '-').replace(/[^a-z0-9/-]/g, '').replace(/-{2,}/g, '-');
    if (plain !== next) { next = plain || '/'; why ||= 'Webflow uses small letters, numbers and hyphens'; }
  }
  if (!code && ['collection', 'post', 'shop'].includes(kind) && depth(next) > 2) return [next, 'check', 'Two folders deep: build it as a page, or shorten it'];
  if (!code && kind === 'shop') return [next, 'check', 'A shop is often better left where it is'];
  return next === clean ? [next, 'keep', 'Same address'] : [next, 'redirect', why];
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
  astro: 'Turn the articles into content collections, and keep the folders equal to the old addresses.',
  nextjs: 'Connect the CMS or the content files, and keep the routes equal to the old addresses.',
};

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
    if (taken.has(r.to) || ends.has(r.to)) { r.action = 'check'; r.why = 'Another page already has this address'; } else ends.set(r.to, r);
  }
  const count = { keep: 0, redirect: 0, check: 0 };
  for (const r of rows) count[r.action]++;
  const order = ['page', 'post', 'collection', 'shop', 'archive', 'legal', 'file', 'query'];
  const sorted = [...groups.values()].sort((a, b) => order.indexOf(a.kind) - order.indexOf(b.kind) || b.rows.length - a.rows.length);
  const redirects = rows.filter(r => r.action === 'redirect');

  const single = sorted.filter(g => g.kind === 'page').reduce((n, g) => n + g.rows.length, 0), sets = sorted.filter(g => ['post', 'collection', 'shop'].includes(g.kind)).length;
  const size = single > 60 || rows.length > 800 || sets > 6 ? 'Large' : single > 15 || rows.length > 120 || sets > 2 ? 'Medium' : 'Small';
  const shop = groups.has('shop');

  const notes: Note[] = [], note = (tone: Note['tone'], title: string, text: string) => notes.push({ tone, title, text });
  if (!scan.list) {
    const bots = scan.blocked.filter(b => b !== 'Googlebot'), broken = scan.samples.filter(s => s.status >= 400 || s.status === 0), moved = scan.samples.filter(s => s.status >= 300 && s.status < 400), bare = scan.samples.filter(s => s.status === 200 && (!s.title || !s.description));
    if (scan.blocked.includes('Googlebot')) note('rose', 'Google can’t read your site', 'Your robots.txt keeps Googlebot out. Fix this before you plan anything else.');
    if (bots.length) note('rose', 'AI assistants are turned away', `Your robots.txt keeps out ${listed(bots)}. Decide if you want that on the new site, because they can’t cite what they can’t read.`);
    if (!scan.sitemaps) note('rose', 'No sitemap found', 'We followed the links on your pages instead, so some addresses may be missing. Compare the list with Search Console.');
    if (broken.length) note('rose', `${plural(broken.length, 'page')} didn’t open`, `We opened ${scan.samples.length} pages from your sitemap. ${listed(broken.slice(0, 2).map(s => s.path))} answered with an error.`);
    if (moved.length) note('butter', 'The sitemap lists old addresses', `${plural(moved.length, 'page')} of ${scan.samples.length} we opened already redirect. Send the old address straight to the last one, without a stop in between.`);
    if (bare.length) note('butter', 'Titles or descriptions are missing', `${bare.length} of ${scan.samples.length} pages we opened lack one. Write them while you move, since Google shows them in its results.`);
    if (scan.forms) note('butter', 'Your forms have to be connected again', 'A form belongs to the platform it was made on. List each one with the inbox or CRM it feeds, then test it on launch day.');
    if (scan.tools.length) note('butter', `${plural(scan.tools.length, 'tool')} to bring along`, `We saw ${listed(scan.tools)} on your homepage. Add them to the new site with the same settings, or your numbers start at zero.`);
    if (scan.languages > 1) note('butter', `${scan.languages} languages`, 'Each language has its own addresses and its own links between versions. Check what the new platform charges for languages.');
    if (!scan.schema) note('butter', 'No structured data on the homepage', 'It tells search engines and AI assistants who you are. A move is a good moment to add it.');
  } else note('butter', 'You pasted the addresses', 'So we didn’t open your site. Enter its address as well to see what else has to move, like forms and tools.');
  if (redirects.length > LIMITS[to]) note('rose', 'More redirects than one file should hold', to === 'webflow' ? 'Webflow advises up to 1,000. Replace groups that move the same way with one rule.' : to === 'framer' ? 'Framer advises against thousands at once. Replace groups that move the same way with one rule.' : `The limit is ${LIMITS[to].toLocaleString('en-US')} on ${to === 'astro' ? 'Cloudflare Pages' : 'Vercel'}. Replace groups that move the same way with one rule.`);
  if (shop) note('butter', 'You sell products here', 'A shop has a checkout, stock and customer accounts. Often the website moves and the shop stays.');
  if (from === to) note('butter', `You are on ${NAMES[to]} already`, 'Then this is a redesign rather than a move: keep every address and change what people see.');
  if (scan.capped) note('butter', `We stopped at ${plural(scan.pages.length, 'address', 'addresses')}`, 'Your site has more. Export the full list from Search Console before you start.');
  if (count.keep === rows.length) note('mint', 'Every address can stay', `${NAMES[to]} can serve all of them as they are, so nothing needs a redirect.`);
  else if (count.keep >= rows.length / 2) note('mint', `${Math.round(count.keep / rows.length * 100)}% of your addresses can stay`, 'Google and old links find these pages where they always were.');
  if (!scan.list && scan.sitemaps) note('mint', 'Your sitemap works', 'That gives you a list to compare the new site with. Send Google the new one on launch day.');
  if (!scan.list && scan.llms) note('mint', 'You have an llms.txt file', 'Update its links when addresses change, and take it with you.');

  const top = scan.forms || scan.list ? 'Connect every form, and send yourself a test message from each one.' : 'Connect analytics and consent, and check that visits are counted.';
  const todo = [
    { when: 'Before you start', items: ['Export all pages with clicks from Search Console. They decide which addresses matter most.', EXPORT[from ?? 'other'], count.check ? `Decide on the ${plural(count.check, 'address', 'addresses')} marked “check by hand”.` : 'Read the address list once, and add what only you know, like campaign pages.'] },
    { when: 'While you build', items: [CONTENT[to], 'Copy every page title, description and share picture, and compare them with the old page.', top] },
    { when: 'Launch and after', items: [redirects.length ? IMPORT[to] : 'Open your ten most visited pages on the new site before you switch the domain.', 'Send Google the new sitemap, then look for missing pages every day in the first two weeks.', 'Keep the redirects for at least a year, which is Google’s advice. We would never remove them.'] },
  ];
  return { site: scan.site, from, to, rows, groups: sorted, redirects, notes, todo, size, templates: single + sets * 2, count,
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
/** Every address with its decision, for a spreadsheet. A cell that a spreadsheet would run as a formula gets a quote in front. */
export const addressFile = (plan: Plan): string => {
  const cell = (s: string) => `"${(/^[=+\-@\t]/.test(s) ? "'" + s : s).replaceAll('"', '""')}"`;
  return ['Old address,New address,What to do,Why,Group', ...plan.rows.map(r => [r.from, r.to, LABEL[r.action], r.why, r.group].map(cell).join(','))].join('\n') + '\n';
};
const LABEL: Record<Action, string> = { keep: 'Stays', redirect: 'Redirect', check: 'Check by hand' };
/** The plan as plain text: to paste into a document, or into Claude or ChatGPT as the brief for the move. */
export const planText = (p: Plan): string => {
  const route = `${p.from ? NAMES[p.from] + ' to ' : 'a move to '}${NAMES[p.to]}`;
  return [`# Migration plan: ${p.site}, ${route}`, '', `${p.rows.length} addresses: ${p.count.keep} stay, ${p.count.redirect} get a 301 redirect, ${p.count.check} to check by hand.`, `Size: ${p.size} (${p.why}).`,
    '', '## Rules for the move', '- Keep every address as it is unless the list below says otherwise.', '- One 301 redirect for each changed address, straight to its new place.', '- Keep titles, descriptions, canonicals and structured data the same on each page.', '- Change nothing in the copy during the move.',
    '', '## Addresses by group', ...p.groups.map(g => `- ${g.name} (${g.pattern}): ${g.rows.length}`),
    '', '## What we found', ...p.notes.map(n => `- ${n.title}. ${n.text}`), ...p.todo.flatMap(t => ['', `## ${t.when}`, ...t.items.map(i => `- [ ] ${i}`)]),
    '', `## Redirects (${p.redirects.length})`, ...p.redirects.map(r => `${r.from} -> ${r.to}`), '', '## Check by hand', ...p.rows.filter(r => r.action === 'check').map(r => `${r.from}: ${r.why}`), '', 'Made with https://synq.design/tools/migration-planner', ''].join('\n');
};

/* The parts of the plan as markup. Everything that comes from a website passes esc(). */
const esc = (s: string) => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]!));
const pathOf = (s: string) => `<span class="planner-path">${esc(decode(s))}</span>`;
const SHOWN = 7;
export const renderPlan = (p: Plan): Record<'route' | 'count' | 'size' | 'addresses' | 'redirects' | 'found' | 'todo', string> => {
  const n = (x: number) => x.toLocaleString('en-US'), parts: [Action, string][] = [['keep', 'stay the same'], ['redirect', 'get a redirect'], ['check', 'to check by hand']];
  const table = (head: string[], rows: string[][], label: string) => `<table aria-label="${label}"><thead><tr>${head.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => i ? `<td data-label="${head[i]}">${c}</td>` : `<th scope="row">${c}</th>`).join('')}</tr>`).join('')}</tbody></table>`;
  const fit = p.groups.length > 8 ? 7 : 8, biggest = p.groups.slice(0, fit), others = p.groups.slice(fit);
  const cells = (g: { rows: Row[] }) => [n(g.rows.length), ...parts.map(([a]) => n(g.rows.filter(r => r.action === a).length))];
  const extra = others.length ? [[`Other<span>${others.length} small groups</span>`, ...cells({ rows: others.flatMap(g => g.rows) })]] : [];
  const few = p.redirects.filter((r, i, all) => i < SHOWN - 2 || all.findIndex(x => x.why === r.why) === i).slice(0, SHOWN);      // the first ones, and one of each kind
  return {
    route: `<strong>${esc(p.site)}</strong><span>${p.from ? NAMES[p.from] + ' to ' : 'Moving to '}${NAMES[p.to]}</span>`,
    count: `<p class="planner-total"><strong>${n(p.rows.length)}</strong> ${p.rows.length === 1 ? 'address' : 'addresses'} found</p><div class="planner-share" aria-hidden="true">${parts.filter(([a]) => p.count[a]).map(([a]) => `<i class="is-${a}" style="flex-grow:${p.count[a]}"></i>`).join('')}</div><ul>${parts.map(([a, label]) => `<li><i class="is-${a}" aria-hidden="true"></i><span><strong>${n(p.count[a])}</strong> ${label}</span></li>`).join('')}</ul>`,
    size: `<div><dt>Size of the move</dt><dd>${p.size}</dd><dd>${p.why}</dd></div><div><dt>Done by Synq</dt><dd>${p.price}</dd><dd>${p.time}</dd></div>`,
    addresses: table(['Group', 'Found', 'Stay', 'Move', 'Check'], [...biggest.map(g => [`${esc(g.name)}<span>${esc(g.pattern)}</span>`, ...cells(g)]), ...extra], 'Addresses by group'),
    redirects: p.redirects.length ? table(['Old address', 'New address', 'Why'], few.map(r => [pathOf(r.from), pathOf(r.to), esc(r.why)]), 'The first redirects') + (p.redirects.length > few.length ? `<p class="planner-more">${few.length} of ${n(p.redirects.length)} redirects. The file has them all.</p>` : '')
      : `<p class="planner-more">${p.count.check ? 'No address has to change by rule. Look at the ones to check by hand in the address list.' : `Nothing to redirect: ${NAMES[p.to]} can serve every address as it is.`}</p>`,
    found: `<ul class="planner-notes">${p.notes.slice(0, 8).map(x => `<li class="is-${x.tone}"><strong>${esc(x.title)}</strong><p>${esc(x.text)}</p></li>`).join('')}</ul>`,
    todo: `<ol class="planner-steps">${p.todo.map(t => `<li><h4>${t.when}</h4><ul>${t.items.map(i => `<li>${esc(i)}</li>`).join('')}</ul></li>`).join('')}</ol>`,
  };
};

const PROBLEMS: Record<string, string> = {
  address: 'Enter a public address, like yourcompany.com.', unreachable: 'We couldn’t open this site. Check the address, or paste your list below.',
  blocked: 'This site turns automatic visitors away. Paste your addresses below instead.', busy: 'That was a lot of plans. Try again in a minute.',
  list: 'We found no addresses in your list. Put one on each line, like /pricing.', other: 'The scan didn’t work. Try again, or paste your addresses below.',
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
  if (job === 'addresses') { save('addresses.csv', 'text/csv', addressFile(plan)); return 'Downloaded'; }
  try { await navigator.clipboard.writeText(job === 'text' ? planText(plan) : location.href); return 'Copied'; } catch { return 'Copying was blocked'; }
}
