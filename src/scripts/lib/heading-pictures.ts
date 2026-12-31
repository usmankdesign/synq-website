import { $, $$, reducedMotion } from './dom';
/** The pictures in the homepage heading: each link moves on to its next case every few seconds, one link after the other.
 *  A pointer or the keyboard on a link holds it, so what the tag names is what a click opens. With reduced motion the first case stays. */
const TURN = 3200;
export const headingPictures = (): void => {
  if (!reducedMotion()) $$<HTMLAnchorElement>('.hp').forEach((link, n) => {
    const pictures = $$<HTMLImageElement>('img', link);
    let on = 0;
    const next = (): void => {
      const to = (on + 1) % pictures.length, { complete, dataset: { case: slug, name, line } } = pictures[to]!;
      if (!complete || document.hidden || link.matches(':hover,:focus-visible')) return;
      pictures.forEach((p, i) => { p.className = i === to ? 'is-on' : i === on ? 'is-out' : ''; });
      on = to;
      link.href = link.href.replace(/[^/.]+(\.html)?$/, slug + '$1');
      link.ariaLabel = name + ' case study';
      Object.assign($('.hp-tag', link)!.dataset, { name, line });
    };
    setTimeout(() => setInterval(next, TURN), n * TURN / 2);
  });
};
