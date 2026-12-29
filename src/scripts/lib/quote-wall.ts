/** Quote wall: the filter shows the reviews of one kind, and "Read full review" opens the rest of a review in place. */
import { $, $$ } from './dom';

export function quoteWall(wall: HTMLElement): void {
  const buttons = $$<HTMLButtonElement>('.filter button', wall), items = $$('.quote-cards > li', wall), live = $('[data-live]', wall);
  buttons.forEach(b => b.addEventListener('click', () => {
    const kind = b.dataset.f ?? 'all';
    buttons.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    items.forEach(li => { li.hidden = kind !== 'all' && !(li.dataset.c ?? '').split(' ').includes(kind); });
    const shown = items.filter(li => !li.hidden).length;
    if (live) live.textContent = `${shown} ${shown === 1 ? 'review' : 'reviews'} shown.`;
  }));
  $$<HTMLButtonElement>('.quote-card-more', wall).forEach(b => b.addEventListener('click', () => {
    const rest = $('.quote-card-rest', b.closest('.quote-card') ?? wall), label = $('[data-label]', b);
    if (!rest) return;
    rest.hidden = !rest.hidden;
    b.setAttribute('aria-expanded', String(!rest.hidden));
    if (label) label.textContent = rest.hidden ? 'Read full review' : 'Show less';
  }));
}
