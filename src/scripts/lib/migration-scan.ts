/* Migration scan: the calls to functions/api/plan.ts, one after another, so the page can show each step. Only the first has to succeed: a later
 * step without an answer leaves its facts out, and the plan says so. Loaded with lib/migration-plan.ts when the form is used. */
import { keyPaths, strayLinks, type Read, type Scan, type Test } from './migration-plan';

const ask = async <T>(body: object): Promise<T | null> => {
  try {
    const r = await fetch('/api/plan', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    return r.ok ? await r.json() as T : null;
  } catch { return null; }
};
const inGroups = <T>(list: T[], size: number): T[][] => Array.from({ length: Math.ceil(list.length / size) }, (_, i) => list.slice(i * size, (i + 1) * size));
const spread = <T>(list: T[], most: number): T[] => list.length <= most ? list : Array.from({ length: most }, (_, i) => list[Math.floor(i * list.length / most)]!);

export const scanSite = async (address: string, step: (done: number, found: number) => void): Promise<Scan | { error: string }> => {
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
  step(2, found);
  const archive = ask<string[] | null>({ site, old: true }), container = scan.gtm ? ask<string[]>({ tags: scan.gtm }) : null;      // slow, so they start early
  scan.reads = (await Promise.all(inGroups(keyPaths(scan), 8).map(read => ask<Read[]>({ site, read })))).flatMap(x => x ?? []);
  step(3, found);
  const test = async (paths: string[]) => (await Promise.all(inGroups(paths, 20).map(group => ask<Test[]>({ site, test: group })))).flatMap(x => x ?? []);
  scan.tests = await test(strayLinks(scan).slice(0, 40));
  step(4, found);
  scan.tags = await container ?? [];
  const known = await archive, listed = new Set([...scan.pages.map(([p]) => p), ...strayLinks(scan)]);
  const gone = (known ?? []).filter(p => !listed.has(p));
  scan.old = known ? { known: gone.length, tests: await test(spread(gone, 40)) } : null;
  step(5, found);
  return scan;
};
