import { $, $$, reducedMotion } from './dom';
/** Runs the illustrations (.art): each moves only while it is on screen; the button on any of them stops or starts all.
    Drawings that follow the scroll (.art--scroll) are run by their own script.
    With reduced motion they stay on the finished drawing until the visitor presses play. */
let ready = false;
export const art = (): void => {
  if (ready) return;
  ready = true;
  const all = $$('.art:not(.art--scroll)');
  let wanted = !reducedMotion();
  const show = (): void => all.forEach(a => {
    a.classList.toggle('is-playing', wanted);
    if (wanted) a.classList.add('has-motion');
    $('.art-button', a)?.setAttribute('aria-label', `${wanted ? 'Pause' : 'Play'} the illustrations`);
  });
  const io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('is-onscreen', e.isIntersecting)), { threshold: .1 });
  all.forEach(a => {
    io.observe(a);
    const b = $<HTMLButtonElement>('.art-button', a);
    if (!b) return;
    b.hidden = false;
    b.addEventListener('click', () => { wanted = !wanted; show(); });
  });
  show();
};
