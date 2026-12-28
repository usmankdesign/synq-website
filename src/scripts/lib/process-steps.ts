import { $, $$ } from './dom';
/** Process steps: from 901px the drawings share one sticky place and the step at the middle of the screen shows its own.
    Without this script every drawing stays beside its step. */
let ready = false;
export const processSteps = (): void => {
  if (ready) return;
  ready = true;
  $$('.process-steps').forEach(list => {
    const steps = $$('.process-step', list);
    list.classList.add('is-staged');
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) steps.forEach(s => s.classList.toggle('is-active', s.contains(e.target)));
    }), { rootMargin: '-45% 0px -54% 0px' });
    steps.forEach(s => { const text = $('.process-step-text', s); if (text) io.observe(text); });
  });
};
