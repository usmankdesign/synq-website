import { $, $$ } from './dom';
import { reviewCards } from './review-strip';

const EDGE = 48;          // px kept free above and below an open card, clear of the faded edges

/** Review columns: the Pause button, and "Read more" on a card. Opening one makes its column longer, so the column's
 *  clock is moved to keep that card where it was, or to bring it into view. All columns stand still while one is open. */
export function reviewColumns(root: HTMLElement): void {
  const view = $('.review-columns-view', root), pause = $<HTMLButtonElement>('.review-columns-pause', root);
  if (!view) return;
  pause?.addEventListener('click', () => pause.setAttribute('aria-pressed', String(root.classList.toggle('is-paused'))));
  const cards = $$('.review-card', root), open = reviewCards(root, cards);

  const moveTo = (card: HTMLElement, top: number): void => {
    const track = card.closest<HTMLElement>('.review-columns-track'), loop = track?.getAnimations()[0];
    if (!track || !loop) return;                                   // reduced motion: nothing moves
    const timing = loop.effect?.getComputedTiming(), duration = Number(timing?.duration ?? 0), half = track.offsetHeight / 2;
    if (!duration || !half) return;
    const change = (card.getBoundingClientRect().top - top) / half * duration * (timing?.direction === 'reverse' ? -1 : 1);
    loop.currentTime = (((Number(loop.currentTime ?? 0) + change) % duration) + duration) % duration;
  };

  cards.forEach(card => $('.review-card-more', card)?.addEventListener('click', () => {
    const closing = card.classList.contains('is-open'), track = card.closest('.review-columns-track');
    const top = card.getBoundingClientRect().top;
    // both copies in the column open together, so the loop stays seamless
    open(c => !closing && c.dataset.review === card.dataset.review && c.closest('.review-columns-track') === track);
    const box = view.getBoundingClientRect(), last = box.bottom - EDGE - card.offsetHeight;
    moveTo(card, Math.max(box.top + EDGE, Math.min(top, last)));
  }));
  root.addEventListener('keydown', e => { if (e.key === 'Escape') open(() => false); });
  // a card reached with the keyboard comes into the window
  root.addEventListener('focusin', e => {
    const b = e.target as HTMLElement, card = b.closest<HTMLElement>('.review-card');
    view.scrollTop = 0;
    if (card && b.matches(':focus-visible')) moveTo(card, view.getBoundingClientRect().top + EDGE);
  });
}
