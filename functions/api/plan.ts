/**
 * POST /api/plan: reads the public side of a website for /tools/migration-planner (Cloudflare Pages Function).
 *
 * One scan is a few short calls, so the page can show each step and no call comes near the 50 requests a function may make:
 *   { site }                 robots.txt, the homepage, llms.txt and up to MAX_SITEMAPS sitemap files -> Scan
 *   { site, read: paths }    up to READS pages in full: title, description, indexing, headings, forms, links -> Read[]
 *   { site, test: paths }    up to TESTS addresses: does it open, how many redirects, where does it end -> Test[]
 *   { site, hosts: true }    the four ways to write the address (http, https, with and without www): where does each end -> Host[]
 *   { site, past: true }     the pages the Internet Archive remembers, without the files -> string[]; often slow, so no answer is normal
 *   { tags: 'GTM-…' }        the tools inside a public Google Tag Manager container -> string[]
 * src/scripts/lib/migration-scan.ts makes the calls, src/scripts/lib/migration-plan.ts turns the answers into a plan. Nothing is stored or logged.
 *
 * It only ever opens public web addresses: http(s), a real domain name, the usual port, no login in the address, and pages of that one
 * website. Every redirect is checked again before it is followed. Every answer is cut at a size and a time limit, and one visitor can make
 * each call only so often a minute (LIMITS). The answers hold facts about the pages, never the pages themselves.
 */
import type { Host, Read, Scan, Test } from '../../src/scripts/lib/migration-plan';

const UA = 'Mozilla/5.0 (compatible; MigrationPlanner/1.0; +https://synq.design/tools/migration-planner)';
const MAX_PAGES = 10_000, MAX_SITEMAPS = 36, READS = 8, TESTS = 20, REQUESTS = 44, TIME = 20_000;
const LIMITS = { scan: 6, read: 24, test: 24, hosts: 6, tags: 6, past: 6 };      // calls of one visitor in one minute
const json = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });

/** The address as a URL if it is a public website, otherwise null. */
export const publicUrl = (input: string): URL | null => {
  const text = input.trim();
  if (!text || text.length > 300) return null;
  const full = /^[a-z][a-z0-9+.-]*:\/\//i.test(text) ? text : 'https://' + text;
  if (!URL.canParse(full)) return null;
  const u = new URL(full), host = u.hostname.toLowerCase();
  const name = /^(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,61}[a-z0-9]$/;      // the last part starts with a letter, so no IP address fits
  if (!/^https?:$/.test(u.protocol) || u.port || u.username || u.password || !name.test(host)) return null;
  if (/(^|\.)(localhost|local|internal|intranet|lan|corp|home|arpa|test|invalid|example|onion)$/.test(host)) return null;
  return u;
};

const PLATFORMS: [Scan['platform'], RegExp][] = [
  ['webflow', /data-wf-(site|page)=|generator"[^>]*content="Webflow/i],
  ['framer', /framerusercontent\.com|generator"[^>]*content="Framer/i],
  ['wix', /static\.wixstatic\.com|generator"[^>]*content="Wix/i],
  ['squarespace', /static1?\.squarespace\.com|squarespace-cdn\.com/i],
  ['shopify', /cdn\.shopify\.com|Shopify\.theme/],
  ['hubspot', /generator"[^>]*content="HubSpot|\/hs\/hsstatic\//i],
  ['ghost', /generator"[^>]*content="Ghost/i],
  ['drupal', /generator"[^>]*content="Drupal|\/sites\/default\/files\//i],
  ['wordpress', /\/wp-(content|includes)\/|generator"[^>]*content="WordPress/i],
  ['astro', /generator"[^>]*content="Astro|<astro-island/i],
  ['nextjs', /\/_next\/static\//],
];
const TOOLS: [string, RegExp][] = [
  ['Google Tag Manager', /googletagmanager\.com\/gtm\.js|GTM-[A-Z0-9]{5,}/], ['Google Analytics', /gtag\/js\?id=G-|google-analytics\.com|["']G-[A-Z0-9]{8,12}["']/], ['Google Ads', /["']AW-\d{8,}/], ['TikTok Pixel', /analytics\.tiktok\.com/],
  ['HubSpot', /js\.hs-scripts\.com|hsforms\.net/], ['Segment', /cdn\.segment\.com/], ['PostHog', /posthog/i], ['Hotjar', /hotjar\.com/], ['Microsoft Clarity', /clarity\.ms/],
  ['Plausible', /plausible\.io/], ['LinkedIn Insight', /snap\.licdn\.com/], ['Meta Pixel', /connect\.facebook\.net/], ['Intercom', /intercom/i], ['Crisp', /client\.crisp\.chat/],
  ['Calendly', /calendly\.com/], ['Cal.com', /app\.cal\.com/], ['Marketo', /marketo\.(net|com)/], ['Typeform', /typeform\.com/],
];
/** Cookie banners, and the trackers that should wait for one. */
const CONSENT: [string, RegExp][] = [
  ['Cookiebot', /cookiebot\.com/], ['OneTrust', /onetrust|cookielaw\.org/i], ['CookieYes', /cookieyes\.com|cky-consent/], ['Complianz', /complianz|cmplz/], ['Usercentrics', /usercentrics/i], ['iubenda', /iubenda\.com/],
  ['Termly', /termly\.io/], ['Osano', /osano\.com/], ['Borlabs Cookie', /borlabs-cookie/i], ['Cookie Notice', /cookie-notice/], ['Finsweet Cookie Consent', /fs-cc-|finsweet.*cookie/i],
];
const TRACKERS = ['Google Analytics', 'Google Ads', 'TikTok Pixel', 'Hotjar', 'Microsoft Clarity', 'LinkedIn Insight', 'Meta Pixel'];
/** Trackers in scripts that run at once. A script held back until visitors agree has another type, such as text/plain. */
const early = (html: string): string[] => {
  const live = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)].filter(m => !/type=["']?(?!text\/javascript|module|application\/javascript)[\w/+-]+/i.test(m[1]!)).map(m => m[1]! + m[2]!).join('\n');
  return TOOLS.filter(([name, re]) => TRACKERS.includes(name) && re.test(live)).map(([name]) => name);
};
const FORMS: [string, RegExp][] = [
  ['Webflow', /class="[^"]*\bw-form\b/], ['Contact Form 7', /wpcf7/], ['Gravity Forms', /gform_wrapper/], ['WPForms', /wpforms-form/], ['Elementor', /elementor-form/], ['Ninja Forms', /nf-form-cont/],
  ['HubSpot', /hsforms\.(net|com)|hbspt\.forms/], ['Typeform', /typeform\.com/], ['Marketo', /mktoForm/], ['Calendly', /calendly\.com/], ['Squarespace', /sqs-block-form/], ['Framer', /framer[^>]*<form/],
];
const BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'PerplexityBot', 'Google-Extended', 'Googlebot'];

/** The crawlers that robots.txt keeps out of the whole site. */
export const blockedBots = (robots: string): string[] => {
  const groups: { agents: string[]; rules: [string, string][] }[] = [];
  let open = false;
  for (const raw of robots.split(/\r?\n/)) {
    const m = raw.replace(/#.*/, '').match(/^\s*(user-agent|allow|disallow)\s*:\s*(.*?)\s*$/i);
    if (!m) continue;
    const key = m[1]!.toLowerCase(), value = m[2]!;
    if (key === 'user-agent') {
      if (!open) groups.push({ agents: [], rules: [] });
      groups.at(-1)!.agents.push(value.toLowerCase()); open = true;
    } else if (groups.length) { groups.at(-1)!.rules.push([key, value]); open = false; }
  }
  return BOTS.filter(bot => {
    const own = groups.filter(g => g.agents.includes(bot.toLowerCase())), mine = own.length ? own : groups.filter(g => g.agents.includes('*'));
    const rules = mine.flatMap(g => g.rules);
    return rules.some(([k, v]) => k === 'disallow' && (v === '/' || v === '/*')) && !rules.some(([k, v]) => k === 'allow' && (v === '/' || v === '/*'));
  });
};
const SIGNS: Record<string, string> = { amp: '&', quot: '"', apos: "'", lt: '<', gt: '>', nbsp: ' ', ndash: '–', mdash: '—', hellip: '…', rsquo: '’', lsquo: '‘', rdquo: '”', ldquo: '“', middot: '·', bull: '•', reg: '®', trade: '™', copy: '©' };
const plain = (text: string) => text.replace(/&(#x?[\da-f]{1,6}|[a-z]{2,6});/gi, (all, s: string) => {
  const n = s[0] === '#' ? parseInt(s.slice(/x/i.test(s) ? 2 : 1), /x/i.test(s) ? 16 : 10) : 0;
  return n > 0 && n < 0x110000 ? String.fromCodePoint(n) : SIGNS[s.toLowerCase()] ?? all;
}).replace(/\s+/g, ' ').trim().slice(0, 300);
const title = (html: string) => plain(html.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1] ?? '');
const description = (html: string) => plain(html.match(/<meta\b(?=[^>]*\bname=["']?description["'\s])[^>]*?\bcontent=(["'])([\s\S]*?)\1/i)?.[2] ?? '');

/** One scan: a small browser with a budget. */
const scanner = (signal: AbortSignal) => {
  let left = REQUESTS;
  const get = async (url: URL, max = 400_000, hops = 4): Promise<{ status: number; url: URL; text: string; type: string; to?: string; hops: number; noindex: boolean } | null> => {
    if (left-- <= 0 || signal.aborted) return null;
    try {
      const r = await fetch(url, { redirect: 'manual', signal: AbortSignal.any([signal, AbortSignal.timeout(8000)]), headers: { 'User-Agent': UA, Accept: 'text/html,application/xml,text/plain,*/*;q=.5' } });
      const type = r.headers.get('Content-Type') ?? '', noindex = /noindex/i.test(r.headers.get('X-Robots-Tag') ?? '');
      if (r.status >= 300 && r.status < 400) {
        const where = r.headers.get('Location'), next = where && URL.canParse(where, url) ? publicUrl(new URL(where, url).href) : null;
        await r.body?.cancel();
        return hops > 0 && next ? await get(next, max, hops - 1) : { status: r.status, url, text: '', type, to: next?.href, hops, noindex };
      }
      let body = r.body;
      if (!body || !r.ok || !max) { await body?.cancel(); return { status: r.status, url, text: '', type, hops, noindex }; }
      if (/\.gz$/.test(url.pathname)) body = body.pipeThrough(new DecompressionStream('gzip') as unknown as TransformStream<Uint8Array<ArrayBuffer>, Uint8Array<ArrayBuffer>>);
      const reader = body.getReader(), dec = new TextDecoder();
      let text = '', size = 0;
      while (size < max) {
        const { done, value } = await reader.read();
        if (done) break;
        size += value.byteLength; text += dec.decode(value, { stream: true });
      }
      await reader.cancel().catch(() => undefined);
      return { status: r.status, url, text, type, hops, noindex };
    } catch { return null; }
  };
  return get;
};

export const scan = async (start: URL): Promise<Scan | { error: string }> => {
  const get = scanner(AbortSignal.timeout(TIME));
  let home = await get(new URL('/', start));
  if (!home && start.protocol === 'https:') home = await get(new URL('/', start.href.replace(/^https/, 'http')));
  if (!home) return { error: 'unreachable' };
  if (!home.text) return { error: [401, 403, 429, 503].includes(home.status) ? 'blocked' : 'unreachable' };
  const origin = home.url, base = origin.hostname.replace(/^www\./, '');
  const same = (u: URL) => u.hostname.replace(/^www\./, '') === base;
  const [robotsFile, llms] = await Promise.all([get(new URL('/robots.txt', origin), 100_000), get(new URL('/llms.txt', origin), 2_000)]);
  const robots = robotsFile && !/html/i.test(robotsFile.type) ? robotsFile.text : '';

  // addresses: the sitemaps robots.txt names, otherwise the usual places
  const pages = new Map<string, string>();      // path -> what its sitemap file says it is
  let slashes = 0;
  const add = (href: string, hint: string) => {
    if (pages.size >= MAX_PAGES || !URL.canParse(href, origin)) return;
    const u = new URL(href, origin);
    if (same(u) && /^https?:$/.test(u.protocol)) { const p = (u.pathname.replace(/(.)\/+$/, '$1')) + u.search; if (!pages.has(p)) { pages.set(p, hint); if (/.\/$/.test(u.pathname)) slashes++; } }
  };
  const hintOf = (file: string) => /(categor|tag|author)/i.test(file) ? 'archive' : /(posts?-?(type-)?(post|sitemap|\d)|blog)/i.test(file) ? 'post' : /product/i.test(file) ? 'product' : '';
  let sitemaps = 0, unread = false;
  const seen = new Set<string>();
  const readMaps = async (queue: URL[]) => {
    while (queue.length && sitemaps < MAX_SITEMAPS && pages.size < MAX_PAGES) {
      const batch = queue.splice(0, Math.min(6, MAX_SITEMAPS - sitemaps)).filter(u => !seen.has(u.href) && seen.add(u.href));
      for (const file of await Promise.all(batch.map(u => get(u, 1_500_000)))) {
        if (!file?.text || !/<(urlset|sitemapindex)/i.test(file.text)) continue;
        sitemaps++;
        const index = /<sitemapindex/i.test(file.text), hint = hintOf(file.url.pathname);
        for (const m of file.text.matchAll(/<loc>\s*(?:<!\[CDATA\[)?\s*([^<\]\s]+)/gi)) {
          const href = m[1]!.replaceAll('&amp;', '&');
          if (!index) add(href, hint);
          else { const u = publicUrl(href); if (u && same(u)) queue.push(u); }
        }
      }
    }
    unread ||= queue.length > 0;
  };
  const named = [...robots.matchAll(/^\s*sitemap\s*:\s*(\S+)/gim)].map(m => publicUrl(m[1]!)).filter((u): u is URL => !!u && same(u));
  await readMaps(named);
  for (const p of ['/sitemap.xml', '/sitemap_index.xml', '/wp-sitemap.xml']) if (!pages.size) await readMaps([new URL(p, origin)]);

  // without a sitemap: the links on the homepage and on the first pages behind it
  const html = home.text;
  const links = (text: string) => { for (const m of text.matchAll(/<a\b[^>]*\bhref=["']([^"'#]+)/gi)) add(m[1]!.replaceAll('&amp;', '&'), ''); };
  if (!pages.size) {
    links(html);
    const next = [...pages.keys()].filter(p => p !== '/').slice(0, 10);
    for (const page of await Promise.all(next.map(p => get(new URL(p, origin))))) if (page?.text) links(page.text);
  }
  const total = pages.size;
  add('/', '');

  return {
    site: origin.hostname.replace(/^www\./, ''), origin: origin.origin, slashes, platform: PLATFORMS.find(([, re]) => re.test(html))?.[0] ?? null,
    pages: [...pages], capped: total >= MAX_PAGES || unread, sitemaps, robots: !!robots, llms: !!llms?.text && !/html/i.test(llms.type), blocked: blockedBots(robots),
    gtm: html.match(/\bGTM-[A-Z0-9]{5,9}\b/)?.[0] ?? '', tools: TOOLS.filter(([, re]) => re.test(html)).map(([name]) => name),
    consent: CONSENT.find(([, re]) => re.test(html))?.[0] ?? '', early: /consent['"]\s*,\s*['"]default/.test(html) ? [] : early(html),
    languages: new Set([...html.matchAll(/hreflang=["']([a-z]{2})/gi)].map(m => m[1]!.toLowerCase())).size,
  };
};

/** The facts of a few pages. Only paths of the website itself are opened. */
const inside = (site: URL, paths: unknown, most: number): URL[] => (Array.isArray(paths) ? paths : []).slice(0, most)
  .filter((p): p is string => typeof p === 'string' && p.startsWith('/') && p.length < 600 && URL.canParse(p, site)).map(p => new URL(p, site)).filter(u => u.origin === site.origin);
const pathOf = (u: URL) => u.pathname.replace(/(.)\/+$/, '$1') + u.search;

const read = async (site: URL, paths: unknown): Promise<Read[]> => {
  const get = scanner(AbortSignal.timeout(TIME)), host = site.hostname.replace(/^www\./, '');
  const facts = await Promise.all(inside(site, paths, READS).map(async (u): Promise<Read | null> => {
    const r = await get(u, 900_000);
    if (!r) return null;
    const html = r.text, cut = html.length > 800_000 && !/<\/html>/i.test(html), canonical = html.match(/<link[^>]+rel=["']canonical["'][^>]*>/i)?.[0].match(/href=["']([^"']+)/i)?.[1] ?? '', links = new Set<string>();
    for (const m of html.matchAll(/<a\b[^>]*\bhref=["']([^"'#]+)/gi)) {
      if (links.size >= 250 || !URL.canParse(m[1]!.replaceAll('&amp;', '&'), r.url)) continue;
      const to = new URL(m[1]!.replaceAll('&amp;', '&'), r.url);
      if (/^https?:$/.test(to.protocol) && to.hostname.replace(/^www\./, '') === host && !/^\/(cdn-cgi|wp-admin|wp-login)/.test(to.pathname)) links.add(pathOf(to).slice(0, 300));
    }
    const own = /<form\b/i.test(html.replace(/<form[^>]*role=["']search["']/gi, '')), by = FORMS.filter(([, re]) => re.test(html)).map(([name]) => name);
    return {
      path: pathOf(u), status: r.status, title: title(html), description: description(html), h1: cut || /<h1\b/i.test(html), schema: cut || /application\/ld\+json/i.test(html),
      noindex: r.noindex || /<meta[^>]+name=["'](robots|googlebot)["'][^>]*noindex/i.test(html),
      canonical: URL.canParse(canonical, r.url) && new URL(canonical, r.url).hostname.replace(/^www\./, '') !== host ? new URL(canonical, r.url).hostname : '',
      forms: by.length ? by : own ? ['own code'] : [], links: [...links], tools: TOOLS.filter(([, re]) => re.test(html)).map(([name]) => name),
      types: [...new Set([...html.matchAll(/"@type"\s*:\s*"(\w{2,40})"/g)].map(m => m[1]!))].slice(0, 8),
    };
  }));
  return facts.filter(f => !!f);
};
const test = async (site: URL, paths: unknown): Promise<Test[]> => {
  const get = scanner(AbortSignal.timeout(TIME)), host = site.hostname.replace(/^www\./, '');
  const found = await Promise.all(inside(site, paths, TESTS).map(async (u): Promise<Test | null> => {
    const r = await get(u, 0);
    return r && { path: pathOf(u), status: r.status, hops: 4 - r.hops, end: r.url.hostname.replace(/^www\./, '') === host ? pathOf(r.url) : r.url.href.slice(0, 300) };
  }));
  return found.filter(f => !!f);
};
/** Where the four ways to write an address end: http and https, with and without www. */
const hosts = async (site: URL): Promise<Host[]> => {
  const get = scanner(AbortSignal.timeout(TIME)), base = site.hostname.replace(/^www\./, '');
  const found = await Promise.all(['http://', 'http://www.', 'https://', 'https://www.'].map(async (start): Promise<Host> => {
    const r = await get(new URL(start + base + '/'), 0);
    return { from: start + base, hops: r ? 4 - r.hops : 0, end: r && r.status < 400 ? r.url.origin : '' };
  }));
  return found;
};
/** Pages the Internet Archive has seen working. */
const past = async (site: URL): Promise<string[]> => {
  const q = new URLSearchParams({ url: site.hostname.replace(/^www\./, ''), matchType: 'host', output: 'json', fl: 'original', collapse: 'urlkey', limit: '4000' });
  q.append('filter', 'statuscode:200'); q.append('filter', 'mimetype:text/html');
  const noise = /[%"'<>\\]|\/\/|\/(feed|amp|embed|cdn-cgi|wp-|_next|assets|static|api)\b|\.(js|css|json|xml|txt|ico|png|jpe?g|gif|svg|webp|pdf|woff2?)$/i;
  try {
    const r = await fetch('https://web.archive.org/cdx/search/cdx?' + q, { headers: { 'User-Agent': UA }, signal: AbortSignal.timeout(15_000) });
    const rows: unknown = r.ok ? await r.json() : [];
    const urls = (Array.isArray(rows) ? rows.slice(1) : []).map(row => String(row?.[0])).filter(u => URL.canParse(u)).map(u => new URL(u)).filter(u => !u.search && !noise.test(u.pathname));
    return [...new Set(urls.map(pathOf))].filter(p => p.length < 300).slice(0, 3000);
  } catch { return []; }
};
/** What a public Tag Manager container loads. */
const tags = async (id: string): Promise<string[]> => {
  try {
    const r = await fetch('https://www.googletagmanager.com/gtm.js?id=' + id, { headers: { 'User-Agent': UA }, signal: AbortSignal.timeout(8000) });
    const code = r.ok ? (await r.text()).slice(0, 1_500_000) : '';
    return [...TOOLS.slice(1), ...CONSENT].filter(([, re]) => re.test(code)).map(([name]) => name);
  } catch { return []; }
};

/** True when this visitor has made this call too often in the last minute. The count lives in the cache of the data center for that minute. */
const tooMany = async (request: Request, step: keyof typeof LIMITS): Promise<boolean> => {
  const cache = (globalThis as { caches?: { default?: Cache } }).caches?.default;
  if (!cache) return false;
  const key = new URL(`/api/plan-count/${step}/${encodeURIComponent(request.headers.get('CF-Connecting-IP') ?? 'none')}/${Math.floor(Date.now() / 60_000)}`, request.url).href;
  const n = Number(await (await cache.match(key))?.text() ?? 0);
  await cache.put(key, new Response(String(n + 1), { headers: { 'Cache-Control': 'max-age=60' } }));
  return n >= LIMITS[step];
};

export const onRequestPost = async ({ request }: { request: Request }): Promise<Response> => {
  const origin = request.headers.get('Origin');
  if (!origin || !URL.canParse(origin) || new URL(origin).host !== new URL(request.url).host) return json(403, { error: 'origin' });
  const body = (await request.json().catch(() => null) ?? {}) as { site?: unknown; read?: unknown; test?: unknown; hosts?: unknown; past?: unknown; tags?: unknown };
  const step = body.read ? 'read' : body.test ? 'test' : body.hosts ? 'hosts' : body.past ? 'past' : body.tags ? 'tags' : 'scan';
  const site = typeof body.site === 'string' ? publicUrl(body.site) : null;
  const id = typeof body.tags === 'string' && /^GTM-[A-Z0-9]{5,9}$/.test(body.tags) ? body.tags : '';
  if (step === 'tags' ? !id : !site) return json(422, { error: 'address' });
  if (await tooMany(request, step)) return json(429, { error: 'busy' });
  if (step === 'tags') return json(200, await tags(id));
  if (step === 'read') return json(200, await read(site!, body.read));
  if (step === 'test') return json(200, await test(site!, body.test));
  if (step === 'hosts') return json(200, await hosts(site!));
  if (step === 'past') return json(200, await past(site!));
  const result = await scan(site!);
  return json('error' in result ? 502 : 200, result);
};

export const onRequest = (): Response => json(405, { error: 'method' });
