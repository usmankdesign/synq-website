/** Typed DOM helpers shared by every script. Elements default to HTMLElement, the type the site works with. */
export const $ = <T extends Element = HTMLElement>(sel: string, root: ParentNode = document): T | null => root.querySelector<T>(sel);
export const $$ = <T extends Element = HTMLElement>(sel: string, root: ParentNode = document): T[] => [...root.querySelectorAll<T>(sel)];
export const byId = <T extends HTMLElement = HTMLElement>(id: string): T | null => document.getElementById(id) as T | null;
/** Media preferences, read once per page load. */
export const reducedMotion = (): boolean => matchMedia('(prefers-reduced-motion: reduce)').matches;
export const finePointer = (): boolean => matchMedia('(hover:hover) and (pointer:fine)').matches;

/** Load a script for the elements that match `sel` only when the first of them is close to the screen. */
export function whenNear(sel: string, load: (all: HTMLElement[]) => unknown): void {
  const all = $$(sel);
  const io = new IntersectionObserver(entries => {
    if (!entries.some(e => e.isIntersecting)) return;
    io.disconnect();
    load(all);
  }, { rootMargin: '600px' });
  all.forEach(e => io.observe(e));
}

/** Count the figures in `root` ([data-to], with data-pre and data-suf) up from zero, once, when `root` comes into view. */
export function countUp(root: HTMLElement, onStart?: () => void): void {
  if (matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  const nums = [...root.querySelectorAll<HTMLElement>('[data-to]')];
  const io = new IntersectionObserver(entries => {
    if (!entries[0]?.isIntersecting) return;
    io.disconnect();
    onStart?.();
    const start = performance.now(), duration = 1600;
    const frame = (now: number) => {
      const k = Math.min(1, Math.max(0, (now - start) / duration)), eased = 1 - Math.pow(1 - k, 4);
      nums.forEach(n => { n.textContent = (n.dataset.pre ?? '') + Math.round(Number(n.dataset.to) * eased) + (n.dataset.suf ?? ''); });
      if (k < 1) requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }, { threshold: .5 });
  io.observe(root);
}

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
