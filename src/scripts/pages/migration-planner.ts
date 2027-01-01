/* Migration planner: reads the website step by step (lib/migration-scan.ts), or takes the pasted list, and puts the plan in place of the example.
 * The rules and the markup of the plan (lib/migration-plan.ts) load when the form is first used. */
import { $, $$, byId, reducedMotion } from '../lib/dom';
import { tabSwitch } from '../lib/tab-switch';
import type { Scan, Source, Target, Work } from '../lib/migration-plan';

const form = byId<HTMLFormElement>('planner-form'), board = byId('planner'), card = byId('planner-card'), part = byId('plan');
if (form && board && card && part) {
  const rules = () => import('../lib/migration-plan'), desk = () => import('../lib/migration-work');
  const example = async () => (await import('../../data/migration-planner.json')).example as unknown as Scan;
  const site = byId<HTMLInputElement>('planner-site')!, list = byId<HTMLTextAreaElement>('planner-list')!, from = byId<HTMLSelectElement>('planner-from')!;
  const status = byId('planner-status')!, error = byId('planner-site-error')!, send = $<HTMLButtonElement>('[type="submit"]', form)!, result = $('[data-part]', card)!, tag = byId('planner-tag')!, mine = $('[data-tag]', board)!, find = byId<HTMLInputElement>('planner-find')!;
  const target = () => $<HTMLInputElement>('[name="to"]:checked', form)!.value as Target;
  let scan: Scan | null = null, busy = false, work: Work = { done: [], routes: {} };

  const plan = async () => {
    const { buildPlan } = await rules(), facts = scan ?? await example();
    return buildPlan(facts, target(), scan && from.value ? (from.value === 'other' ? null : from.value as Source) : facts.platform, work);
  };
  /* new markup for a part; a ring or bar in it moves from its old value to the new one */
  const fill = (e: HTMLElement, html: string) => {
    const was = $('[style*="--ring"]', e)?.style.getPropertyValue('--ring');
    e.innerHTML = html;
    const now = $('[style*="--ring"]', e), to = now?.style.getPropertyValue('--ring');
    if (now && was && to && was !== to) { now.style.setProperty('--ring', was); void now.offsetWidth; now.style.setProperty('--ring', to); }
  };
  const draw = async () => {
    const parts = (await rules()).renderPlan(await plan());
    $$('[data-part]').forEach(e => { if (!busy || e !== result) fill(e, scan && e.dataset.part === 'landed' ? '' : parts[e.dataset.part as keyof typeof parts]); });
    if (!busy) { tag.textContent = scan ? 'Your result' : 'Example'; result.style.minHeight = ''; }
    $('[data-try]', board)!.hidden = !!scan;
    if (scan) mine.textContent = `Migration scan, ${new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' })}`;
    find.value = '';
    $$('[data-to]', board).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.to === target())));
    $$('.planner-acts [data-do="link"],.planner-acts [data-do="mail"]', board).forEach(b => { b.hidden = !scan || !!scan.list; });
    if (scan && !scan.list) history.replaceState(null, '', `?site=${encodeURIComponent(scan.site)}&to=${target()}`);
  };
  /* the address list: one decision, and some text */
  const filter = async () => { $('[data-part="rows"]', board)!.innerHTML = (await rules()).renderRows(await plan(), $('[data-show][aria-pressed="true"]', board)?.dataset.show, find.value); };
  const keep = async () => { if (scan) (await desk()).keepWork(scan.site, work); };
  /* a tick changes the numbers around it and leaves the cards alone, so nothing under the pointer moves */
  const ticked = async () => {
    await keep();
    const parts = (await rules()).renderPlan(await plan());
    $$('[data-part="sum"],[data-part="live"],[data-part="nfixes"],[data-part="nmove"],[data-part="card"]').forEach(e => fill(e, parts[e.dataset.part as 'sum']));
  };
  /* new places for URLs: the whole plan follows, the list keeps its search and filter */
  const decide = async (to: Record<string, string>) => {
    work.routes[target()] = { ...work.routes[target()], ...to };
    await keep();
    const text = find.value, shown = $('[data-show][aria-pressed="true"]', board)?.dataset.show;
    await draw();
    find.value = text;
    if (shown) press($(`[data-show="${shown}"]`, board)!);
    await filter();
  };
  const press = (b: HTMLElement) => $$('button', b.parentElement!).forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  const say = (text: string, wrong = false) => {
    site.closest('.field')!.classList.toggle('is-invalid', wrong);
    site.setAttribute('aria-invalid', String(wrong));
    error.textContent = wrong ? text : '';
    status.textContent = wrong ? '' : text;
  };
  const see = (e: HTMLElement) => e.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' });
  const show = () => { const r = card.getBoundingClientRect(); if (r.top < 0 || r.top > innerHeight / 2) see(card); };
  const open = () => { part.hidden = false; board.focus({ preventScroll: true }); see(board); };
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
        const answer = await scanSite(address, next?.pages.map(([p]) => p) ?? [], (done, found, saw) => { fill(result, renderScan(name, done, found, saw)); status.textContent = STEPS[done] ?? ''; });
        if (!('error' in answer)) next = answer; else if (!next) wrong = answer.error;      // a pasted list still makes a plan
      }
    } catch { wrong = 'other'; }
    busy = false; send.removeAttribute('aria-disabled'); form.removeAttribute('aria-busy'); board.removeAttribute('aria-busy');
    if (next) { scan = next; work = (await desk()).loadWork(next.site); }
    await draw();
    if (wrong) { say(problem(wrong), true); if (wrong !== 'address') $('details', form)!.setAttribute('open', ''); site.focus(); return; }
    say('Your plan is ready.');
    open();
  };
  form.addEventListener('submit', e => { e.preventDefault(); void run(); });
  $('[data-try]', board)!.addEventListener('click', () => { form.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'center' }); site.focus({ preventScroll: true }); });
  byId('planner-example')!.addEventListener('click', open);
  form.addEventListener('focusin', () => void rules(), { once: true });
  form.addEventListener('change', e => { if ((e.target as HTMLElement).matches('[name="to"],select')) void draw(); });
  site.addEventListener('input', () => { if (error.textContent) say(''); });

  $$<HTMLButtonElement>('[data-do]', board).forEach(b => {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      const said = await (await rules()).deliver(await plan(), b.dataset.do ?? '', b.closest('.planner-mail') ? byId<HTMLInputElement>('planner-mail')!.value : '');
      b.textContent = said; byId('planner-done')!.textContent = said;
      setTimeout(() => { b.textContent = label; }, 2000);
    });
  });
  tabSwitch($('.planner-tabs', board)!);
  // with the tabs stuck to the top, another tab opens at its beginning; the tabs themselves stay where they are
  const nav = $('.planner-nav', board)!;
  nav.addEventListener('click', () => { const over = $('.planner-panel:not([hidden])', board)!.getBoundingClientRect().top - nav.getBoundingClientRect().bottom; if (over < 0) scrollBy({ top: over, behavior: 'instant' }); });
  board.addEventListener('change', e => {
    const box = e.target as HTMLInputElement, id = box.dataset.done;
    if (!id) return;
    work.done = box.checked ? [...work.done, id] : work.done.filter(d => d !== id);
    void ticked();
  });
  board.addEventListener('submit', async e => {
    const f = e.target as HTMLFormElement, field = $<HTMLInputElement>('input', f)!;
    e.preventDefault();
    const { cleanPath, launchCheck } = await desk();
    if (f.id === 'planner-launch') {
      const say = byId('planner-launch-say')!, out = $('[data-part="landed"]', board)!, b = $('button', f)!;
      if (b.ariaDisabled === 'true') return;
      const wrong = (text?: string) => { say.textContent = text ?? ''; field.setAttribute('aria-invalid', String(!!text)); if (text) field.focus(); };
      if (!scan) { wrong(f.dataset.first); return; }
      if (!field.value.trim()) { wrong(f.dataset.empty); return; }
      b.ariaDisabled = 'true'; wrong(); say.textContent = 'Opening the URLs of your plan…';
      const landed = await launchCheck(await plan(), field.value);
      b.removeAttribute('aria-disabled');
      if (!landed) { wrong(f.dataset.none); return; }
      say.textContent = ''; fill(out, (await rules()).renderLanded(landed));
      byId('planner-done')!.textContent = `${landed.tested - landed.wrong.length} of ${landed.tested} land where planned`;
      return;
    }
    const to = cleanPath(field.value);
    if (!to) { field.setAttribute('aria-invalid', 'true'); field.focus(); return; }
    await settle(f, { [f.dataset.path!]: to });
  });
  /* after a decision the next open one is ready; in the list the focus goes back to the row */
  const settle = async (f: HTMLElement, to: Record<string, string>) => {
    const queued = !!f.closest('.planner-queue'), path = f.dataset.path;
    await decide(to);
    byId('planner-done')!.textContent = 'Saved in your plan';
    (queued ? $('.planner-queue input', board) ?? $('[data-part="decide"] h3', board) : $$('[data-edit]', board).find(b => b.dataset.edit === path))?.focus({ preventScroll: true });
  };
  board.addEventListener('click', async e => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-keep],[data-all],[data-edit]');
    if (!b) return;
    const f = b.closest<HTMLElement>('form');
    if (f) { const path = f.dataset.path!; await settle(f, { [path]: path }); return; }
    const p = await plan();
    if (b.dataset.edit !== undefined) { const row = p.rows.find(r => r.from === b.dataset.edit)!, cell = b.closest('tr')!.cells[2]!; cell.innerHTML = (await rules()).decideForm(row.from, row.to, false); $<HTMLInputElement>('input', cell)!.select(); b.hidden = true; return; }
    await decide(Object.fromEntries(p.asks.filter(a => a.to).map(a => [a.path, a.to])));
    $('[data-part="decide"] h3', board)?.focus({ preventScroll: true });
  });
  find.addEventListener('input', () => void filter());
  board.addEventListener('click', e => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-show],[data-to]');
    if (b?.dataset.show) { press(b); void filter(); }
    if (b?.dataset.to) { $<HTMLInputElement>(`[name="to"][value="${b.dataset.to}"]`, form)!.checked = true; void draw(); }
  });
  /* a number, an issue or a check leads to its tab, and there to its row or filter */
  board.addEventListener('click', e => {
    const b = (e.target as HTMLElement).closest<HTMLElement>('[data-go]');
    if (!b) return;
    const { go, fix } = b.dataset, tab = byId(`tab-plan-${go}`)!;
    tab.click();
    if (!fix) { tab.focus({ preventScroll: true }); return; }
    const d = $(`[data-nth="${fix}"]`, board)!;
    d.focus({ preventScroll: true });
    d.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'center' });
  });

  // a shared link, or the address from the field of another page
  const asked = new URLSearchParams(location.search), to = asked.get('to');
  if (to) $$<HTMLInputElement>('[name="to"]', form).forEach(r => { r.checked = r.value === to || (r.checked && !['webflow', 'framer', 'astro', 'nextjs'].includes(to)); });
  if (asked.get('site')) { site.value = asked.get('site')!; void run(); } else if (target() !== 'framer') void draw();
}
