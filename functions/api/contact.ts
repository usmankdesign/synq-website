/**
 * POST /api/contact: the project form on /contact (Cloudflare Pages Function).
 *
 * A finished form posts once, as stage "project" with everything. A visitor who completes step 1 and then stops is
 * posted once as stage "details" when they leave, so the lead is kept. Each submission is validated, checked
 * against the honeypot, and delivered to every configured destination:
 *
 *   CONTACT_MAIL                    email through the contact-mail Worker (service binding, no key; see workers/)
 *   RESEND_API_KEY + CONTACT_TO     email through Resend (CONTACT_FROM defaults to "Synq <hello@synq.design>")
 *   CF_EMAIL_TOKEN + CF_ACCOUNT_ID + CONTACT_TO   email through Cloudflare Email Service (used when there is no
 *                                   Worker or Resend key; free to addresses verified in Email Routing)
 *   HUBSPOT_PORTAL_ID + HUBSPOT_FORM_ID   a HubSpot form submission (creates or updates the contact)
 *   TURNSTILE_SECRET (optional)     verifies the Cloudflare Turnstile token sent as cf-turnstile-response
 *
 * Secrets live in Cloudflare (Pages > Settings > Variables and Secrets), never in the repository.
 * With no destination configured it answers 503, so the page shows its email fallback instead of losing a lead.
 */
interface Env {
  CONTACT_MAIL?: { fetch: typeof fetch };
  RESEND_API_KEY?: string; CONTACT_TO?: string; CONTACT_FROM?: string;
  CF_EMAIL_TOKEN?: string; CF_ACCOUNT_ID?: string;
  HUBSPOT_PORTAL_ID?: string; HUBSPOT_FORM_ID?: string;
  TURNSTILE_SECRET?: string;
}
type Ctx = { request: Request; env: Env };

const LIMITS: Record<string, number> = { name: 120, email: 254, company: 160, website: 300, message: 5000, budget: 60, timeline: 60, heard: 160 };
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
// A reply to this email goes to the person who wrote in, with its subject and rows quoted, so every word here must
// read well to them too. The rows, in reading order:
const LABELS: [string, string][] = [['name', 'Name'], ['email', 'Email'], ['company', 'Company'], ['website', 'Website'], ['services', 'Services'],
  ['budget', 'Budget'], ['timeline', 'Preferred start'], ['message', 'Message'], ['heard', 'Heard about Synq from']];
const STARTED = 'Contact details received. The project questions are still open.';
const json = (status: number, body: Record<string, unknown>) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const esc = (s: string) => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]!));

export const onRequestPost = async ({ request, env }: Ctx): Promise<Response> => {
  const origin = request.headers.get('Origin');
  if (origin && (!URL.canParse(origin) || new URL(origin).host !== new URL(request.url).host)) return json(403, { ok: false, error: 'origin' });
  let form: FormData;
  try { form = await request.formData(); } catch { return json(400, { ok: false, error: 'body' }); }

  if (String(form.get('fax') ?? '')) return json(200, { ok: true });        // honeypot: pretend success to bots
  const stage = form.get('stage') === 'project' ? 'project' : 'details';
  const field = (k: string) => String(form.get(k) ?? '').trim().slice(0, LIMITS[k] ?? 200);
  const lead = {
    stage, name: field('name'), email: field('email'), company: field('company'), website: field('website'),
    services: form.getAll('services').map(String).slice(0, 10).join(', '),
    budget: field('budget'), timeline: field('timeline'), heard: field('heard'), message: field('message'),
  };
  if (!lead.name || !EMAIL.test(lead.email)) return json(422, { ok: false, error: 'invalid' });
  if (stage === 'project' && (!lead.services || !lead.budget)) return json(422, { ok: false, error: 'invalid' });

  if (env.TURNSTILE_SECRET) {
    const token = String(form.get('cf-turnstile-response') ?? '');
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
      method: 'POST', body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: token, remoteip: request.headers.get('CF-Connecting-IP') ?? '' }),
    });
    if (!((await r.json()) as { success?: boolean }).success) return json(403, { ok: false, error: 'challenge' });
  }

  const jobs: Promise<boolean>[] = [];
  if (env.CONTACT_MAIL || (env.CONTACT_TO && (env.RESEND_API_KEY || (env.CF_EMAIL_TOKEN && env.CF_ACCOUNT_ID)))) {
    const values: Record<string, string> = lead;
    const filled = LABELS.map(([k, label]) => [label, values[k] ?? ''] as const).filter(([, v]) => v);
    const note = stage === 'details' ? STARTED : '';
    const rows = filled.map(([k, v]) => `<tr><th align="left" valign="top">${esc(k)}</th><td>${esc(v).replace(/\n/g, '<br>')}</td></tr>`).join('');
    const line = (v: string) => v.replace(/[\r\n]+/g, ' ');
    const mail = {
      to: (env.CONTACT_TO ?? '').split(',').map(a => a.trim()).filter(Boolean), reply_to: lead.email,
      subject: line(`${stage === 'project' ? 'Your project inquiry to Synq' : 'Getting started with Synq'}: ${lead.name}${lead.company ? ', ' + lead.company : ''}`),
      html: `${note && `<p>${note}</p>`}<table cellpadding="6">${rows}</table>`, text: (note && note + '\n\n') + filled.map(([k, v]) => `${k}: ${v}`).join('\n'),
    };
    const send = (url: string, token: string, from: string) => fetch(url, {
      method: 'POST', headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ from, ...mail }),
    }).then(r => r.ok);
    // Cloudflare's example takes a plain address as "from"; Resend also takes a display name.
    jobs.push(env.CONTACT_MAIL
      ? env.CONTACT_MAIL.fetch('https://contact-mail/', { method: 'POST', body: JSON.stringify(mail) }).then(r => r.ok)
      : env.RESEND_API_KEY
      ? send('https://api.resend.com/emails', env.RESEND_API_KEY, env.CONTACT_FROM ?? 'Synq <hello@synq.design>')
      : send(`https://api.cloudflare.com/client/v4/accounts/${env.CF_ACCOUNT_ID}/email/sending/send`, env.CF_EMAIL_TOKEN!, env.CONTACT_FROM ?? 'hello@synq.design'));
  }
  if (env.HUBSPOT_PORTAL_ID && env.HUBSPOT_FORM_ID) {
    const fields = [['firstname', lead.name], ['email', lead.email], ['company', lead.company], ['website', lead.website], ['message',
      [lead.message, lead.services && `Services: ${lead.services}`, lead.budget && `Budget: ${lead.budget}`, lead.timeline && `Timeline: ${lead.timeline}`, lead.heard && `Heard: ${lead.heard}`].filter(Boolean).join('\n')]]
      .filter(([, v]) => v).map(([name, value]) => ({ objectTypeId: '0-1', name, value }));
    jobs.push(fetch(`https://api.hsforms.com/submissions/v3/integration/submit/${env.HUBSPOT_PORTAL_ID}/${env.HUBSPOT_FORM_ID}`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ fields, context: { pageUri: request.headers.get('Referer') ?? 'https://synq.design/contact', pageName: 'Contact' } }),
    }).then(r => r.ok));
  }
  if (!jobs.length) return json(503, { ok: false, error: 'not-configured' });
  const results = await Promise.allSettled(jobs);
  const delivered = results.some(r => r.status === 'fulfilled' && r.value);
  return delivered ? json(200, { ok: true }) : json(502, { ok: false, error: 'delivery' });
};

export const onRequest = (): Response => json(405, { ok: false, error: 'method' });
