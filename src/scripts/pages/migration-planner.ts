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
  const run = async () => {
    if (busy) return;
    const pasted = list.value.trim();
    if (!site.value.trim() && !pasted) { say((await rules()).problem('address'), true); site.focus(); return; }
    busy = true; send.setAttribute('aria-disabled', 'true'); form.setAttribute('aria-busy', 'true');
    say('Reading robots.txt, your sitemap and a few pages…');
    let wrong = '';
    try {
      if (pasted) { scan = (await rules()).fromList(pasted); if (!scan) wrong = 'list'; }
      else {
        const r = await fetch('/api/plan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ site: site.value }) });
        const answer = await r.json() as Scan & { error?: string };
        if (answer.pages) scan = answer; else wrong = answer.error || 'other';
      }
    } catch { wrong = 'other'; }
    busy = false; send.removeAttribute('aria-disabled'); form.removeAttribute('aria-busy');
    if (wrong) { say((await rules()).problem(wrong), true); if (wrong !== 'address') $('details', form)!.setAttribute('open', ''); site.focus(); return; }
    await draw();
    say('Your plan is ready.');
    byId('planner-name')!.focus({ preventScroll: true });
    board.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' });
  };
  form.addEventListener('submit', e => { e.preventDefault(); void run(); });
  form.addEventListener('focusin', () => void rules(), { once: true });
  form.addEventListener('change', e => { if ((e.target as HTMLElement).matches('[name="to"],select')) void draw(); });
  site.addEventListener('input', () => { if (error.textContent) say(calm ?? ''); });

  $$<HTMLButtonElement>('[data-do]', board).forEach(b => {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      const said = await (await rules()).deliver(await plan(), b.dataset.do ?? '');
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
