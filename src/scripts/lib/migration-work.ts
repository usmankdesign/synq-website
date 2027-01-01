/* Migration work: what a visitor does with their plan. Ticks and decisions stay in their own browser, one entry for each website; nothing is sent.
 * The launch check opens the URLs of the plan on the new website (/api/plan) and holds them against it. Loaded with lib/migration-plan.ts. */
import type { Landed, Plan, Row, Test, Work } from './migration-plan';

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
