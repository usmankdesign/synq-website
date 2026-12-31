/* Glossary: search and topic filter over the terms, kept in ?q= and ?f=. Without this script every term shows. */
import { $, $$, byId } from '../lib/dom';

const input = byId<HTMLInputElement>('term-search');
const topics = $$<HTMLButtonElement>('.filter button');
const cards = $$('.term-group-list>li').map(el => ({ el, topic: el.dataset.c, name: ($('h3', el)?.textContent ?? '').toLowerCase(), text: (el.textContent ?? '').toLowerCase() }));
const groups = $$('.term-group');
const letters = $$<HTMLAnchorElement>('.term-letters a');
const count = byId('term-count');
const empty = byId('term-empty');
let topic = 'all';

function apply(keep = true): void {
  const q = (input?.value ?? '').trim().toLowerCase();
  const words = q.split(/\s+/).filter(Boolean);
  let shown = 0;
  cards.forEach(c => {
    // one or two letters look at the start of the words in the name, so "ai" doesn't find "maintain"
    const hit = words.every(w => w.length < 3 ? c.name.split(/[^a-z0-9]+/).some(n => n.startsWith(w)) : c.text.includes(w));
    const on = hit && (topic === 'all' || topic === c.topic);
    c.el.hidden = !on;
    if (on) shown++;
  });
  groups.forEach(g => {
    g.hidden = !$('li:not([hidden])', g);
    const link = letters.find(a => a.hash === `#${g.id}`);
    if (g.hidden) link?.setAttribute('aria-disabled', 'true'); else link?.removeAttribute('aria-disabled');
    if (link) link.tabIndex = g.hidden ? -1 : 0;
  });
  topics.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.f === topic)));
  if (count) count.textContent = `Showing ${shown} of ${cards.length} terms`;
  if (empty) empty.hidden = shown > 0;
  if (!keep) return;
  const u = new URL(location.href);
  if (q) u.searchParams.set('q', q); else u.searchParams.delete('q');
  if (topic !== 'all') u.searchParams.set('f', topic); else u.searchParams.delete('f');
  history.replaceState(null, '', u);
}

input?.addEventListener('input', () => apply());
topics.forEach(b => b.addEventListener('click', () => { topic = b.dataset.f ?? 'all'; apply(); }));
byId('term-reset')?.addEventListener('click', () => { topic = 'all'; if (input) { input.value = ''; input.focus(); } apply(); });
const from = new URLSearchParams(location.search);
const f = from.get('f');
if (f && topics.some(b => b.dataset.f === f)) topic = f;
if (input && from.get('q')) input.value = from.get('q') ?? '';
if (from.has('q') || from.has('f')) apply(false);

// the row of letters is a pill while it sticks
const bar = $('.term-letters');
if (bar) {
  const mark = () => bar.classList.toggle('is-stuck', scrollY > 0 && bar.getBoundingClientRect().top <= parseFloat(getComputedStyle(bar).top) + 1);
  addEventListener('scroll', mark, { passive: true });
  mark();
}
