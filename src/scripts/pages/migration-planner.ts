/* Migration planner: sends the address to functions/api/plan.ts, or reads the pasted list, and puts the plan in place of the example.
 * The rules and the markup of the plan (lib/migration-plan.ts) load when the form is first used. */
import { $, $$, byId, reducedMotion } from '../lib/dom';
import { tabSwitch } from '../lib/tab-switch';
import type { Scan, Source, Target } from '../lib/migration-plan';

const form = byId<HTMLFormElement>('planner-form'), board = byId('planner');
if (form && board) {
  const rules = () => import('../lib/migration-plan');
  const example = async () => (await import('../../data/migration-planner.json')).example as unknown as Scan;
  const site = byId<HTMLInputElement>('planner-site')!, list = byId<HTMLTextAreaElement>('planner-list')!, from = byId<HTMLSelectElement>('planner-from')!;
  const status = byId('planner-status')!, error = byId('planner-site-error')!, send = $<HTMLButtonElement>('[type="submit"]', form)!, calm = status.textContent;
  const target = () => $<HTMLInputElement>('[name="to"]:checked', form)!.value as Target;
  let scan: Scan | null = null, busy = false;

  const plan = async () => {
    const { buildPlan } = await rules(), facts = scan ?? await example();
    return buildPlan(facts, target(), scan && from.value ? (from.value === 'other' ? null : from.value as Source) : facts.platform);
  };
  const draw = async () => {
    const parts = (await rules()).renderPlan(await plan());
    $$('[data-part]', board).forEach(e => { e.innerHTML = parts[e.dataset.part as keyof typeof parts]; });
    byId('planner-tag')!.textContent = scan ? 'Your plan' : 'Example';
    $('[data-do="link"]', board)!.hidden = !scan || !!scan.list;
    if (scan && !scan.list) history.replaceState(null, '', `?site=${encodeURIComponent(scan.site)}&to=${target()}`);
  };
  const say = (text: string, wrong = false) => {
    site.closest('.field')!.classList.toggle('is-invalid', wrong);
    site.setAttribute('aria-invalid', String(wrong));
    error.textContent = wrong ? text : '';
    status.textContent = wrong ? calm : text;
  };
  const WRONG: Record<string, string> = {
    address: 'Enter a public address, like yourcompany.com.', unreachable: 'We couldn’t open this site. Check the address, or paste your list below.',
    blocked: 'This site turns automatic visitors away. Paste your addresses below instead.', busy: 'That was a lot of plans. Try again in a minute.', other: 'The scan didn’t work. Try again, or paste your addresses below.',
  };
  const run = async () => {
    if (busy) return;
    const pasted = list.value.trim();
    if (!site.value.trim() && !pasted) { say(WRONG.address!, true); site.focus(); return; }
    busy = true; send.setAttribute('aria-disabled', 'true'); form.setAttribute('aria-busy', 'true');
    say('Reading robots.txt, your sitemap and a few pages…');
    let wrong = '';
    try {
      if (pasted) { scan = (await rules()).fromList(pasted); if (!scan) wrong = 'We found no addresses in your list. Put one on each line, like /pricing.'; }
      else {
        const r = await fetch('/api/plan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ site: site.value }) });
        const answer = await r.json() as Scan & { error?: string };
        if (answer.pages) scan = answer; else wrong = WRONG[answer.error ?? ''] ?? WRONG.other!;
      }
    } catch { wrong = WRONG.other!; }
    busy = false; send.removeAttribute('aria-disabled'); form.removeAttribute('aria-busy');
    if (wrong) { say(wrong, true); if (wrong !== WRONG.address) $('details', form)!.setAttribute('open', ''); site.focus(); return; }
    await draw();
    say('Your plan is ready.');
    byId('planner-name')!.focus({ preventScroll: true });
    board.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' });
  };
  form.addEventListener('submit', e => { e.preventDefault(); void run(); });
  form.addEventListener('focusin', () => void rules(), { once: true });
  form.addEventListener('change', e => { if ((e.target as HTMLElement).matches('[name="to"],select')) void draw(); });
  site.addEventListener('input', () => { if (error.textContent) say(calm ?? ''); });

  const save = (name: string, type: string, text: string) => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  $$<HTMLButtonElement>('[data-do]', board).forEach(b => {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      const r = await rules(), p = await plan(), job = b.dataset.do;
      let said = 'Copied';
      try {
        if (job === 'redirects') { const f = r.redirectFile(p); said = p.redirects.length ? 'Downloaded' : 'No redirects needed'; if (p.redirects.length) save(f.name, f.type, f.text); }
        else if (job === 'addresses') { save('addresses.csv', 'text/csv', r.addressFile(p)); said = 'Downloaded'; }
        else await navigator.clipboard.writeText(job === 'text' ? r.planText(p) : location.href);
      } catch { said = 'Copying was blocked'; }
      b.textContent = said; byId('planner-done')!.textContent = said;
      setTimeout(() => { b.textContent = label; }, 2000);
    });
  });
  $$('.tab-switch', board).forEach(tabSwitch);

  // a shared link, or the address from the field of another page
  const asked = new URLSearchParams(location.search), to = asked.get('to');
  if (to) $$<HTMLInputElement>('[name="to"]', form).forEach(r => { r.checked = r.value === to || (r.checked && !['webflow', 'framer', 'astro', 'nextjs'].includes(to)); });
  if (asked.get('site')) { site.value = asked.get('site')!; void run(); } else if (target() !== 'framer') void draw();
}
