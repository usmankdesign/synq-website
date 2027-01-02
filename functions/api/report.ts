/**
 * /api/report: the migration plan by email, from /tools/migration-planner (Cloudflare Pages Function).
 *
 *   GET    { ready }: true when a request can arrive. The page shows the form only then.
 *   POST   { email, site, to, score, counts }: sends the visitor the main numbers and a link that opens the plan again, and tells the studio
 *          about the request. Without RESEND_API_KEY only the studio gets it, and answers the visitor itself: the reply is then { ok, byHand: true }.
 *          Nothing is stored here.
 *
 * Email to visitors goes through Resend (RESEND_API_KEY; CONTACT_FROM defaults to "Synq <hello@synq.design>"). The contact-mail Worker can't do it:
 * it only reaches the studio's own address. It carries the note to the studio (CONTACT_MAIL).
 * Anybody can enter any address, so the email holds no text from the request: a domain name, a platform from a list, and numbers.
 */
import { publicUrl } from './plan';

interface Env { RESEND_API_KEY?: string; CONTACT_FROM?: string; CONTACT_MAIL?: { fetch: typeof fetch } }
type Ctx = { request: Request; env: Env };
const PLATFORMS: Record<string, string> = { webflow: 'Webflow', framer: 'Framer', astro: 'Astro', nextjs: 'Next.js' };
const EMAIL = /^[^\s@<>"',;:\\]+@[^\s@<>"',;:\\]+\.[^\s@<>"',;:\\]+$/, MOST = 3;      // emails one visitor can ask for in ten minutes
const json = (status: number, body: unknown) => new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });

const tooMany = async (request: Request): Promise<boolean> => {
  const cache = (globalThis as { caches?: { default?: Cache } }).caches?.default;
  if (!cache) return false;
  const key = new URL(`/api/report-count/${encodeURIComponent(request.headers.get('CF-Connecting-IP') ?? 'none')}/${Math.floor(Date.now() / 600_000)}`, request.url).href;
  const n = Number(await (await cache.match(key))?.text() ?? 0);
  await cache.put(key, new Response(String(n + 1), { headers: { 'Cache-Control': 'max-age=600' } }));
  return n >= MOST;
};
const whole = (x: unknown, most: number) => typeof x === 'number' && Number.isInteger(x) && x >= 0 && x <= most ? x : null;

export const onRequestPost = async ({ request, env }: Ctx): Promise<Response> => {
  const origin = request.headers.get('Origin');
  if (!origin || !URL.canParse(origin) || new URL(origin).host !== new URL(request.url).host) return json(403, { error: 'origin' });
  const body = (await request.json().catch(() => null) ?? {}) as { email?: unknown; site?: unknown; to?: unknown; score?: unknown; counts?: unknown; fax?: unknown };
  if (body.fax) return json(200, { ok: true });      // honeypot: pretend success to bots
  const email = typeof body.email === 'string' ? body.email.trim() : '', site = typeof body.site === 'string' ? publicUrl(body.site)?.hostname : undefined, platform = typeof body.to === 'string' && Object.hasOwn(PLATFORMS, body.to) ? body.to : '';
  const score = whole(body.score, 100), [all, keep, redirect, check] = (Array.isArray(body.counts) ? body.counts : []).map(x => whole(x, 100_000));
  if (email.length > 254 || !EMAIL.test(email)) return json(422, { error: 'email' });
  if (!site || !platform || score === null || all == null || keep == null || redirect == null || check == null) return json(422, { error: 'plan' });
  if (!env.RESEND_API_KEY && !env.CONTACT_MAIL) return json(503, { error: 'not-configured' });
  if (await tooMany(request)) return json(429, { error: 'busy' });

  const name = PLATFORMS[platform]!, link = `https://synq.design/tools/migration-planner?${new URLSearchParams({ site, to: platform })}`;
  const rows: [string, string][] = [['Website', site], ['Moving to', name], ['Ready to move', `${score} of 100`], ['URLs', String(all)], ['Keep their URL', String(keep)], ['Need a redirect', String(redirect)], ['Need a decision', String(check)]];
  const html = (lead: string, end: string) => `<p>${lead}</p><table cellpadding="6">${rows.map(([k, v]) => `<tr><th align="left">${k}</th><td>${v}</td></tr>`).join('')}</table><p><a href="${link.replaceAll('&', '&amp;')}">Open the plan</a></p><p>${end}</p>`;
  const text = (lead: string, end: string) => `${lead}\n\n${rows.map(([k, v]) => `${k}: ${v}`).join('\n')}\n\nOpen the plan: ${link}\n\n${end}`;
  const mine: [string, string] = ['Here is the migration plan you made on synq.design.', 'The link reads the website again, so the plan is always up to date. Questions, or want us to do the move? Reply to this email.<br>Synq'];
  const sent = !!env.RESEND_API_KEY && await fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: env.CONTACT_FROM ?? 'Synq <hello@synq.design>', to: [email], reply_to: 'hello@synq.design', subject: `Migration plan for ${site}`, html: html(...mine), text: text(mine[0], mine[1].replace('<br>', '\n')) }),
  }).then(r => r.ok, () => false);
  const ours: [string, string] = ['Somebody asked for a migration plan by email. A reply goes to them.', sent ? 'The plan was sent to them.' : 'The plan was not sent to them, so they wait for your answer. Reply to this email with the plan.'];
  const told = await (env.CONTACT_MAIL?.fetch('https://contact-mail/', { method: 'POST', body: JSON.stringify({ reply_to: email, subject: `Migration plan for ${site}, to ${name}`, html: html(...ours), text: text(...ours) }) }).then(r => r.ok, () => false) ?? false);
  return sent || told ? json(200, { ok: true, byHand: !sent }) : json(502, { error: 'delivery' });
};
export const onRequestGet = ({ env }: Ctx): Response => json(200, { ready: !!(env.RESEND_API_KEY || env.CONTACT_MAIL) });
export const onRequest = (): Response => json(405, { error: 'method' });
