/* Migration work: what a visitor does with their plan. Ticks and decisions stay in their own browser, one entry for each website; nothing is sent.
 * The launch check opens the URLs of the plan on the new website (/api/plan) and holds them against it. Loaded with lib/migration-plan.ts. */
import { $, $$, byId } from './dom';
import { decideForm, renderLanded, renderPlan, type Landed, type Plan, type Row, type Target, type Test, type Work } from './migration-plan';

const KEY = 'synq-planner:';
const words = (v: unknown): v is Record<string, string> => !!v && typeof v === 'object' && Object.values(v).every(x => typeof x === 'string');
export const loadWork = (site: string): Work => {
  try {
    const kept = JSON.parse(localStorage.getItem(KEY + site) ?? '{}') as Partial<Work>;
    return { done: Array.isArray(kept.done) ? kept.done.filter(d => typeof d === 'string') : [], routes: Object.fromEntries(Object.entries(kept.routes ?? {}).filter(([, r]) => words(r))) };
  } catch { return { done: [], routes: {} }; }
};
/** Storage can be full or switched off: the plan then works until the page is closed. */
export const keepWork = (site: string, work: Work): void => { try { localStorage.setItem(KEY + site, JSON.stringify(work)); } catch { /* see above */ } };

/** What a visitor typed as the new URL: a path, or a full address on another domain. Empty if it is neither. */
export const cleanPath = (text: string): string => {
  const t = text.trim();
  if (!t || /\s/.test(t)) return '';
  if (/^https?:\/\//i.test(t)) return URL.canParse(t) ? t : '';
  return t.startsWith('/') ? t : `/${t}`;
};

const MOST = 80, GROUP = 20;
const plain = (path: string) => { try { path = decodeURIComponent(path); } catch { /* as it is */ } return path.replace(/^https?:\/\/(www\.)?/, '').replace(/(.)\/+$/, '$1').toLowerCase(); };
/** Key pages first, then redirects, then pages from all over the list. Open decisions are left out: there is nothing to hold them against. */
const sample = (p: Plan): Row[] => {
  const rest = p.rows.filter(r => r.action === 'keep'), picked = new Map<string, Row>();
  for (const r of [...p.keys.map(k => k.row).filter(r => r.action !== 'check'), ...p.redirects.slice(0, MOST / 2)]) picked.set(r.from, r);
  const room = MOST - picked.size, step = Math.max(1, rest.length / room);
  for (let i = 0; i < rest.length && picked.size < MOST; i += step) { const r = rest[Math.floor(i)]!; picked.set(r.from, r); }
  return [...picked.values()];
};
/** Opens the URLs of the plan on the new website. null: the website didn't answer. */
export const launchCheck = async (plan: Plan, site: string): Promise<Landed | null> => {
  const rows = sample(plan), groups = Array.from({ length: Math.ceil(rows.length / GROUP) }, (_, i) => rows.slice(i * GROUP, (i + 1) * GROUP));
  const answers = (await Promise.all(groups.map(async g => {
    try { const r = await fetch('/api/plan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ site, test: g.map(x => x.from) }) }); return r.ok ? await r.json() as Test[] : []; } catch { return []; }
  }))).flat();
  if (!answers.length) return null;
  const by = new Map(answers.map(a => [plain(a.path), a])), wrong: Landed['wrong'] = [];
  let tested = 0;
  for (const r of rows) {
    const a = by.get(plain(r.from));
    if (!a) continue;
    tested++;
    if (a.status >= 400) wrong.push({ path: r.from, want: r.to, got: `Error ${a.status}` });
    else if (plain(a.end) !== plain(r.to)) wrong.push({ path: r.from, want: r.to, got: `Opens ${a.end}` });
  }
  return tested ? { tested, wrong } : null;
};

/** The page's side of the plan, for the work on it. */
interface Desk { plan: () => Promise<Plan>; draw: () => Promise<void>; filter: () => Promise<void>; press: (b: HTMLElement) => void; fill: (e: HTMLElement, html: string) => void; keep: () => Promise<void>; work: () => Work; target: () => Target; scanned: () => boolean }
export const startWork = (board: HTMLElement, { plan, draw, filter, press, fill, keep, work, target, scanned }: Desk): void => {
  const find = byId<HTMLInputElement>('planner-find')!;
  /* a tick changes the numbers around it and leaves the cards alone, so nothing under the pointer moves */
  const ticked = async () => {
    await keep();
    const parts = renderPlan(await plan());
    $$('[data-part="sum"],[data-part="facts"],[data-part="did"],[data-part="first"],[data-part="live"],[data-part="nfixes"],[data-part="nmove"],[data-part="card"]').forEach(e => fill(e, parts[e.dataset.part as 'sum']));
  };
  /* new places for URLs: the whole plan follows, the list keeps its search and filter */
  const decide = async (to: Record<string, string>) => {
    const { routes } = work(); routes[target()] = { ...routes[target()], ...to };
    await keep();
    const text = find.value, shown = $('[data-show][aria-pressed="true"]', board)?.dataset.show;
    await draw();
    find.value = text;
    if (shown) press($(`[data-show="${shown}"]`, board)!);
    await filter();
  };
  // with the tabs stuck to the top, another tab opens at its beginning; the tabs themselves stay where they are
  const nav = $('.planner-nav', board)!;
  nav.addEventListener('click', () => { const over = $('.planner-panel:not([hidden])', board)!.getBoundingClientRect().top - nav.getBoundingClientRect().bottom; if (over < 0) scrollBy({ top: over, behavior: 'instant' }); });
  board.addEventListener('change', e => {
    const box = e.target as HTMLInputElement, id = box.dataset.done;
    if (!id) return;
    const w = work(); w.done = box.checked ? [...w.done, id] : w.done.filter(d => d !== id);
    void ticked();
  });
  board.addEventListener('submit', async e => {
    const f = e.target as HTMLFormElement, field = $<HTMLInputElement>('input', f)!;
    e.preventDefault();
    if (f.id === 'planner-launch') {
      const say = byId('planner-launch-say')!, out = $('[data-part="landed"]', board)!, b = $('button', f)!;
      if (b.ariaDisabled === 'true') return;
      const wrong = (text?: string) => { say.textContent = text ?? ''; field.setAttribute('aria-invalid', String(!!text)); if (text) field.focus(); };
      if (!scanned()) { wrong(f.dataset.first); return; }
      if (!field.value.trim()) { wrong(f.dataset.empty); return; }
      b.ariaDisabled = 'true'; wrong(); say.textContent = 'Opening the URLs of your plan…';
      const landed = await launchCheck(await plan(), field.value);
      b.removeAttribute('aria-disabled');
      if (!landed) { wrong(f.dataset.none); return; }
      say.textContent = ''; fill(out, renderLanded(landed));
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
    if (b.dataset.edit !== undefined) { const row = p.rows.find(r => r.from === b.dataset.edit)!, cell = b.closest('tr')!.cells[2]!; cell.innerHTML = decideForm(row.from, row.to, false); $<HTMLInputElement>('input', cell)!.select(); b.hidden = true; return; }
    await decide(Object.fromEntries(p.asks.filter(a => a.to).map(a => [a.path, a.to])));
    $('[data-part="decide"] h3', board)?.focus({ preventScroll: true });
  });
  // a box that was ticked while this file was still loading
  $$<HTMLInputElement>('[data-done]:checked', board).filter(b => !work().done.includes(b.dataset.done!)).forEach(b => b.dispatchEvent(new Event('change', { bubbles: true })));
};
