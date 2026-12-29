import { $, $$ } from './dom';

/** Cards that show four lines of a review and a "Read more" button (the strip and the columns).
 *  Returns the call that opens the matching cards and closes the others. */
export function reviewCards(root: HTMLElement, cards: HTMLElement[]): (match: (card: HTMLElement) => boolean) => void {
  // the button shows only on reviews longer than the clamp; an open one keeps it
  const fit = (): void => cards.forEach(c => {
    const q = $('.review-card-quote', c), b = $<HTMLButtonElement>('.review-card-more', c);
    if (q && b && !c.classList.contains('is-open')) b.hidden = q.scrollHeight <= q.clientHeight + 1;
  });
  new ResizeObserver(fit).observe(root);
  void document.fonts.ready.then(fit);
  return match => {
    cards.forEach(c => {
      const on = match(c), b = $('.review-card-more', c), label = b && $('[data-label]', b);
      c.classList.toggle('is-open', on);
      b?.setAttribute('aria-expanded', String(on));
      if (label) label.textContent = on ? 'Read less' : 'Read more';
    });
    root.classList.toggle('is-open', cards.some(match));
    fit();
  };
}

/** Review strip: "Read more" opens the full review. The strip stands still while one is open, and the open or
 *  focused card slides fully into view by moving the marquee's own clock, so the loop never breaks. */

const EDGE = 16;          // px kept free beside a card that slides into view
const SLIDE = 400;        // ms

export function reviewStrip(strip: HTMLElement): void {
  const track = $('.review-strip-track', strip);
  if (!track) return;
  const cards = $$('.review-card', track);
  const buttonOf = (c: HTMLElement): HTMLButtonElement | null => $<HTMLButtonElement>('.review-card-more', c);
  const show = reviewCards(strip, cards);

  const reveal = (card: HTMLElement): void => {
    strip.scrollLeft = 0;                                          // focus may have scrolled the clipped panel
    const loop = track.getAnimations()[0], view = strip.getBoundingClientRect(), box = card.getBoundingClientRect();
    if (!loop) { card.scrollIntoView({ inline: 'nearest', block: 'nearest' }); return; }      // reduced motion: a plain scroller
    const past = box.left < view.left + EDGE ? box.left - view.left - EDGE : Math.max(0, box.right - view.right + EDGE);
    const duration = Number(loop.effect?.getComputedTiming().duration ?? 0), half = track.offsetWidth / 2;
    if (!past || !duration || !half) return;
    const from = Number(loop.currentTime ?? 0), change = past / half * duration, start = performance.now();
    const step = (now: number): void => {
      const t = Math.min((now - start) / SLIDE, 1), eased = 1 - (1 - t) ** 3;
      loop.currentTime = (from + change * eased + duration) % duration;
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  // every copy of a review opens together, so the loop stays seamless; one review is open at a time
  const open = (id: string | undefined): void => {
    show(c => id !== undefined && c.dataset.review === id);
    strip.classList.toggle('is-paused', id !== undefined);
  };

  cards.forEach(c => buttonOf(c)?.addEventListener('click', () => {
    const closing = c.classList.contains('is-open');
    open(closing ? undefined : c.dataset.review);
    if (!closing) reveal(c);
  }));
  strip.addEventListener('keydown', e => { if (e.key === 'Escape') open(undefined); });
  track.addEventListener('focusin', e => {
    const b = e.target as HTMLElement, card = b.closest<HTMLElement>('.review-card');
    if (card && b.matches(':focus-visible')) reveal(card);
  });
}
