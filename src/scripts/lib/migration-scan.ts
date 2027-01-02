/* Migration scan: the calls to functions/api/plan.ts, one after another, so the page can show each step. Only the first has to succeed: a later
 * step without an answer leaves its facts out, and the plan says so. Loaded with lib/migration-plan.ts when the form is used. */
import { NAMES, buildPlan, keyPaths, strayLinks, type Host, type Read, type Scan, type Test } from './migration-plan';

const ask = async <T>(body: object): Promise<T | null> => {
  try {
    const r = await fetch('/api/plan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    return r.ok ? await r.json() as T : null;
  } catch { return null; }
};
const inGroups = <T>(list: T[], size: number): T[][] => Array.from({ length: Math.ceil(list.length / size) }, (_, i) => list.slice(i * size, (i + 1) * size));
const spread = <T>(list: T[], most: number): T[] => list.length <= most ? list : Array.from({ length: most }, (_, i) => list[Math.floor(i * list.length / most)]!);

/** pasted: addresses the visitor added, for example from Search Console. They and the ones the Internet Archive remembers are tested when no sitemap lists them. */
export const scanSite = async (address: string, pasted: string[], tell: (done: number, found: number, saw: string[]) => void): Promise<Scan | { error: string }> => {
  const saw: string[] = [], step = (done: number, found: number) => tell(done, found, saw);      // what each finished step found
  step(0, 0);
  const later = setTimeout(() => step(1, 0), 900);
  let scan: Scan;
  try {
    const r = await fetch('/api/plan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ site: address }) });
    const answer = await r.json() as Scan & { error?: string };
    if (!answer.pages) return { error: answer.error ?? 'other' };
    scan = answer;
  } catch { return { error: 'other' }; } finally { clearTimeout(later); }
  const site = scan.origin, found = scan.pages.length;
  saw.push(scan.platform ? NAMES[scan.platform] : 'Done', `${found.toLocaleString('en-US')} URLs`);
  step(2, found);
  const container = scan.gtm ? ask<string[]>({ tags: scan.gtm }) : null;      // starts early, it can be slow
  const past = ask<string[]>({ site, past: true });                         // the Internet Archive, often slow: it gets the time the reading takes and two seconds more
  const ways = ask<Host[]>({ site, hosts: true });
  scan.reads = (await Promise.all(inGroups(keyPaths(scan), 8).map(read => ask<Read[]>({ site, read })))).flatMap(x => x ?? []);
  saw.push(`${scan.reads.length} pages`);
  step(3, found);
  const test = async (paths: string[]) => (await Promise.all(inGroups(paths, 20).map(group => ask<Test[]>({ site, test: group })))).flatMap(x => x ?? []);
  const stray = strayLinks(scan), listed = new Set([...scan.pages.map(([p]) => p), ...stray]), fresh = (p: string) => !listed.has(p), gone = pasted.filter(fresh);
  const memory = (await Promise.race([past, new Promise<null>(done => setTimeout(done, 2000, null))]) ?? []).filter(p => fresh(p) && !gone.includes(p));
  // the links show which pages matter most: the ones not read yet are read now
  const missed = buildPlan(scan, 'astro').keys.filter(k => !scan.reads!.some(r => r.path === k.path)).map(k => k.path).slice(0, 8);
  const [tests, old, more] = await Promise.all([test(stray.slice(0, 40)), test([...spread(gone, 60), ...spread(memory, Math.max(0, 60 - gone.length))]), missed.length ? ask<Read[]>({ site, read: missed }) : null]);
  scan.reads.push(...more ?? []);
  scan.tests = tests;
  if (pasted.length || memory.length) scan.old = { known: gone.length + memory.length, tests: old, archive: memory.length };
  saw.push(`${tests.length + old.length} tested`);
  step(4, found);
  scan.tags = await container ?? [];
  scan.hosts = await ways ?? [];
  step(5, found);
  return scan;
};
