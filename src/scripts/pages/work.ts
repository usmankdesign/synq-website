/* Work page: project filter, with the choice kept in ?f= and announced in #wn. Shared behaviour lives in src/scripts/site.ts. */
import { $$, byId, reducedMotion } from '../lib/dom';

const buttons = $$<HTMLButtonElement>('.flt button');
const cards = $$('.project-card');
const live = byId('wn');
const RM = reducedMotion();
const NOTE = 'Full case studies are shared on request.';

function apply(filter: string, push = false): void {
  buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.f === filter)));
  let shown = 0;
  cards.forEach(c => {
    const on = filter === 'all' || (c.dataset.c ?? '').split(' ').includes(filter);
    if (on) shown++;
    if (on && c.hidden) {
      c.hidden = false;
      c.classList.add('is-filtered-out');
      requestAnimationFrame(() => requestAnimationFrame(() => c.classList.remove('is-filtered-out')));
    } else if (!on && !c.hidden) {
      if (RM) c.hidden = true;
      else {
        c.classList.add('is-filtered-out');
        setTimeout(() => { if (c.classList.contains('is-filtered-out')) c.hidden = true; }, 300);
      }
    }
  });
  const label = buttons.find(b => b.dataset.f === filter)?.firstChild?.textContent ?? '';
  if (live) live.textContent = filter === 'all' ? NOTE : `${shown} ${shown === 1 ? 'project' : 'projects'} in ${label}. ${NOTE}`;
  if (push) {
    const u = new URL(location.href);
    if (filter === 'all') u.searchParams.delete('f'); else u.searchParams.set('f', filter);
    history.replaceState(null, '', u);
  }
}

buttons.forEach(b => b.addEventListener('click', () => apply(b.dataset.f ?? 'all', true)));
const initial = new URLSearchParams(location.search).get('f');
if (initial && buttons.some(b => b.dataset.f === initial)) apply(initial);
