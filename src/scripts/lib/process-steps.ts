import { $, $$, reducedMotion } from './dom';
/** Process steps. From 901px the drawings share one sticky place and the step at the middle of the screen shows its own.
    Scrolling draws them: the clock of each drawing (--art-t) follows how far its step has been read, forwards and back.
    Without this script every drawing stays beside its step, finished; with reduced motion they are always finished. */
const FINISHED = .9;     // where a drawing is complete (css/components/art.css)
const DONE_AT = .75;     // the share of a step that is read when its drawing is complete
const share = (from: number, to: number, at: number): number => Math.min(1, Math.max(0, (at - from) / (to - from)));
let ready = false;
export const processSteps = (): void => {
  if (ready) return;
  ready = true;
  const wide = matchMedia('(min-width:901px)'), still = reducedMotion();
  $$('.process-steps').forEach(list => {
    const steps = $$('.process-step', list).map(el => ({ el, text: $('.process-step-text', el)!, art: $('.art', el)! }));
    list.classList.add('is-staged');
    let waiting = false;
    const update = (): void => {
      waiting = false;
      const h = innerHeight, tops = steps.map(s => s.text.getBoundingClientRect().top);
      const active = Math.max(0, tops.filter(t => t <= h / 2).length - 1);
      steps.forEach((s, i) => {
        s.el.classList.toggle('is-active', i === active);
        if (still) return;
        let read: number;
        if (wide.matches) {
          const top = tops[i]!, length = (tops[i + 1] ?? top + s.text.offsetHeight) - top;
          // the first drawing starts as it comes into view, the others when their step takes over
          read = share(i ? 0 : -h * .35, length * DONE_AT, h / 2 - top);
        } else {
          read = share(-h * .9, -h * .2, -s.art.getBoundingClientRect().top);
        }
        s.art.style.setProperty('--art-t', (read * FINISHED).toFixed(4));
      });
    };
    const ask = (): void => { if (!waiting) { waiting = true; requestAnimationFrame(update); } };
    addEventListener('scroll', ask, { passive: true });
    addEventListener('resize', ask, { passive: true });
    update();
  });
};
