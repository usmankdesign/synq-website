import { $, $$, reducedMotion } from './dom';
/** The pictures in the homepage heading: each link moves on to its next case every few seconds, one link after the other.
 *  A pointer or the keyboard on a link holds it, so what the tag names is what a click opens. With reduced motion the first case stays. */
const TURN = 3200;
export const headingPictures = (root: HTMLElement): void => {
  if (reducedMotion()) return;
  $$<HTMLAnchorElement>('.hp', root).forEach((link, n, all) => {
    const pictures = $$<HTMLImageElement>('img', link), tag = $('.hp-tag', link);
    let on = 0;
    const next = (): void => {
      const to = pictures[(on + 1) % pictures.length];
      if (!to?.complete || document.hidden || link.matches(':hover,:focus-visible')) return;
      pictures.forEach(p => p.classList.remove('is-out'));
      pictures[on]?.classList.replace('is-on', 'is-out');
      to.classList.add('is-on');
      on = (on + 1) % pictures.length;
      const { case: slug = '', name = '', line = '' } = to.dataset;
      link.href = link.href.replace(/[^/]+?(\.html)?$/, `${slug}$1`);
      if (tag) Object.assign(tag.dataset, { name, line });
      link.setAttribute('aria-label', `${name} case study`);
    };
    setTimeout(() => { next(); setInterval(next, TURN); }, TURN + n * TURN / all.length);
  });
};
