/* Migration planner: reads the website step by step (lib/migration-scan.ts), or takes the pasted list, and puts the plan in place of the example.
 * The rules and the markup of the plan (lib/migration-plan.ts) load when the form is first used. */
import { $, $$, byId, reducedMotion } from '../lib/dom';
import { tabSwitch } from '../lib/tab-switch';
import type { Scan, Source, Target } from '../lib/migration-plan';

const form = byId<HTMLFormElement>('planner-form'), board = byId('planner'), card = byId('planner-card');
if (form && board && card) {
  const rules = () => import('../lib/migration-plan');
  const example = async () => (await import('../../data/migration-planner.json')).example as unknown as Scan;
  const site = byId<HTMLInputElement>('planner-site')!, list = byId<HTMLTextAreaElement>('planner-list')!, from = byId<HTMLSelectElement>('planner-from')!;
  const status = byId('planner-status')!, error = byId('planner-site-error')!, send = $<HTMLButtonElement>('[type="submit"]', form)!, result = $('[data-part]', card)!, tag = byId('planner-tag')!, mine = $('[data-tag]', board)!, find = byId<HTMLInputElement>('planner-find')!;
  const target = () => $<HTMLInputElement>('[name="to"]:checked', form)!.value as Target;
  let scan: Scan | null = null, busy = false;

  const plan = async () => {
    const { buildPlan } = await rules(), facts = scan ?? await example();
    return buildPlan(facts, target(), scan && from.value ? (from.value === 'other' ? null : from.value as Source) : facts.platform);
  };
  const draw = async () => {
    const parts = (await rules()).renderPlan(await plan());
    $$('[data-part]').forEach(e => { if (!busy || e !== result) e.innerHTML = parts[e.dataset.part as keyof typeof parts]; });
    if (!busy) { tag.textContent = scan ? 'Your result' : 'Example'; result.style.minHeight = ''; }
    mine.textContent = scan ? 'Your plan' : 'Example'; find.value = '';
    $$('[data-to]', board).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.to === target())));
    $$('[data-do="link"],[data-do="mail"]', board).forEach(b => { b.hidden = !scan || !!scan.list; });
    if (scan && !scan.list) history.replaceState(null, '', `?site=${encodeURIComponent(scan.site)}&to=${target()}`);
  };
  /* the address list: one decision, and some text */
  const filter = async () => { $('[data-part="rows"]', board)!.innerHTML = (await rules()).renderRows(await plan(), $('[data-show][aria-pressed="true"]', board)?.dataset.show, find.value); };
  const press = (b: HTMLElement) => $$('button', b.parentElement!).forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  const say = (text: string, wrong = false) => {
    site.closest('.field')!.classList.toggle('is-invalid', wrong);
    site.setAttribute('aria-invalid', String(wrong));
    error.textContent = wrong ? text : '';
    status.textContent = wrong ? '' : text;
  };
  const show = () => { const r = card.getBoundingClientRect(); if (r.top < 0 || r.top > innerHeight / 2) card.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' }); };
  const run = async () => {
    if (busy) return;
    const pasted = list.value.trim(), address = site.value.trim(), { problem, fromList, renderScan, STEPS } = await rules();
    if (!address && !pasted) { say(problem('address'), true); site.focus(); return; }
    busy = true; send.setAttribute('aria-disabled', 'true'); form.setAttribute('aria-busy', 'true'); board.setAttribute('aria-busy', 'true');
    say('');
    let wrong = '', next: Scan | null = null;
    try {
      if (pasted) { next = fromList(pasted); if (!next) wrong = 'list'; }
      if (address && !wrong) {
        const { scanSite } = await import('../lib/migration-scan'), name = address.replace(/^https?:\/\/|\/.*$/gi, '');
        result.style.minHeight = `${result.offsetHeight}px`; tag.textContent = 'Reading'; show();
        const answer = await scanSite(address, next?.pages.map(([p]) => p) ?? [], (done, found) => { result.innerHTML = renderScan(name, done, found); status.textContent = STEPS[done] ?? ''; });
        if (!('error' in answer)) next = answer; else if (!next) wrong = answer.error;      // a pasted list still makes a plan
      }
    } catch { wrong = 'other'; }
    busy = false; send.removeAttribute('aria-disabled'); form.removeAttribute('aria-busy'); board.removeAttribute('aria-busy');
    scan = next ?? scan;
    await draw();
    if (wrong) { say(problem(wrong), true); if (wrong !== 'address') $('details', form)!.setAttribute('open', ''); site.focus(); return; }
    say('Your plan is ready.');
    card.focus({ preventScroll: true }); show();
  };
  form.addEventListener('submit', e => { e.preventDefault(); void run(); });
  form.addEventListener('focusin', () => void rules(), { once: true });
  form.addEventListener('change', e => { if ((e.target as HTMLElement).matches('[name="to"],select')) void draw(); });
  site.addEventListener('input', () => { if (error.textContent) say(''); });

  $$<HTMLButtonElement>('[data-do]', board).forEach(b => {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      const said = await (await rules()).deliver(await plan(), b.dataset.do ?? '');
      b.textContent = said; byId('planner-done')!.textContent = said;
      setTimeout(() => { b.textContent = label; }, 2000);
    });
  });
  tabSwitch($('.planner-nav', board)!);
  find.addEventListener('input', () => void filter());
  // a key page stays open beside the list: closing it would leave an empty half
  board.addEventListener('click', e => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-show],[data-to]');
    if (b?.dataset.show) { press(b); void filter(); }
    if (b?.dataset.to) { $<HTMLInputElement>(`[name="to"][value="${b.dataset.to}"]`, form)!.checked = true; void draw(); }
  });
  /* a number or a finding leads to its place in the workspace */
  document.addEventListener('click', e => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-go]');
    if (!b) return;
    const { go, fix, with: only } = b.dataset;
    byId(`tab-plan-${go}`)!.click();
    if (fix) { const d = $<HTMLDetailsElement>(`[data-nth="${fix}"]`, board)!; d.open = true; byId('plan-fixes')!.scrollTop = d.parentElement!.offsetTop - 16; }
    if (only) $(`[data-show="${only}"]`, board)?.click();
    byId(`tab-plan-${go}`)!.focus({ preventScroll: true });
    if (!board.contains(b)) board.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth' });
  });
  board.addEventListener('change', e => { if ((e.target as HTMLElement).matches('[type="checkbox"]')) $('[data-part="ntodo"]', board)!.textContent = `${$$('#plan-todo :checked').length} of ${$$('#plan-todo [type="checkbox"]').length}`; });
  board.addEventListener('click', e => { if (innerWidth > 760 && (e.target as HTMLElement).closest('.planner-keys [open] > summary')) e.preventDefault(); });

  const one = byId<HTMLInputElement>('check-path'), samples = $$('[data-sample]');
  const check = async () => {
    const all = (await rules()).checkOne(one!.value);
    $$('#check-result [data-on]').forEach(r => { const { to, what } = all[r.dataset.on!]!; r.children[1]!.innerHTML = to; r.children[2]!.innerHTML = what; });
  };
  one?.addEventListener('input', () => { samples.forEach(s => s.setAttribute('aria-pressed', String(s.dataset.sample === one.value))); void check(); });
  one?.form!.addEventListener('submit', e => e.preventDefault());
  samples.forEach(s => s.addEventListener('click', () => { one!.value = s.dataset.sample!; press(s); void check(); }));

  // a shared link, or the address from the field of another page
  const asked = new URLSearchParams(location.search), to = asked.get('to');
  if (to) $$<HTMLInputElement>('[name="to"]', form).forEach(r => { r.checked = r.value === to || (r.checked && !['webflow', 'framer', 'astro', 'nextjs'].includes(to)); });
  if (asked.get('site')) { site.value = asked.get('site')!; void run(); } else if (target() !== 'framer') void draw();
}
