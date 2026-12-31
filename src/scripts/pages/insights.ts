/* Insights: topic, year and order of the cards. The topic is kept in ?f=. Without this script every article shows, newest first. */
import { $, $$, byId } from '../lib/dom';

const grid = $('.insight-grid');
const cards = $$('.insight-grid>li');
const empty = byId('insight-empty');
const count = byId('insight-count');
const chosen = { topic: 'all', year: 'all', order: 'newest' };

function apply(): void {
  let shown = 0;
  (chosen.order === 'newest' ? cards : [...cards].reverse()).forEach(c => {
    c.hidden = (chosen.topic !== 'all' && c.dataset.topic !== chosen.topic) || (chosen.year !== 'all' && c.dataset.year !== chosen.year);
    if (!c.hidden) shown++;
    grid?.append(c);
  });
  if (empty) empty.hidden = shown > 0;
  if (count) count.textContent = `${shown} of ${cards.length} articles, ${chosen.order} first`;
}

(['topic', 'year', 'order'] as const).forEach(key => {
  const buttons = $$<HTMLButtonElement>({ topic: '.insight-topics button', year: '.insight-years button', order: '.insight-order button' }[key]);
  const choose = (id: string): void => {
    chosen[key] = id;
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.f === id)));
    apply();
  };
  buttons.forEach(b => b.addEventListener('click', () => {
    const id = b.dataset.f ?? 'all';
    choose(id);
    if (key !== 'topic') return;
    const u = new URL(location.href);
    if (id === 'all') u.searchParams.delete('f'); else u.searchParams.set('f', id);
    history.replaceState(null, '', u);
  }));
  const from = key === 'topic' ? new URLSearchParams(location.search).get('f') : null;
  if (from && buttons.some(b => b.dataset.f === from)) choose(from);
});
