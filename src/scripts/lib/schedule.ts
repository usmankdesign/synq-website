import { $, $$, byId, reducedMotion } from './dom';
/** Schedule: the switch shows one plan at a time, bars grow in when the plan comes into view, and the line under the grid explains the step in focus. */
export const schedule = (root: HTMLElement): void => {
  const options = $$<HTMLButtonElement>('.schedule-option', root), plans = $$('.schedule-plan', root);

  if (!reducedMotion() && 'IntersectionObserver' in window) {
    plans.forEach(p => p.classList.add('is-armed'));
    // A hidden plan has no size, so it plays the first time the switch shows it.
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-playing'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -25% 0px' });
    plans.forEach(p => io.observe(p));
  }

  options.forEach(o => o.addEventListener('click', () => options.forEach(x => {
    const on = x === o, plan = byId(x.getAttribute('aria-controls') ?? '');
    x.setAttribute('aria-pressed', String(on));
    if (plan) plan.hidden = !on;
  })));

  plans.forEach(plan => {
    const line = $('.schedule-line', plan);
    if (!line) return;
    const rest = (): void => { line.textContent = line.dataset.hint ?? ''; };
    $$('.schedule-step', plan).forEach(step => {
      const bar = $('.schedule-bar', step);
      const card = $('.schedule-card', step), up = step.classList.contains('schedule-step--up');
      // The card opens on its usual side, or on the other one when the screen ends there.
      const place = (): void => {
        if (!bar || !card) return;
        const { top, bottom } = bar.getBoundingClientRect(), need = card.offsetHeight, above = top - need, below = innerHeight - bottom - need;
        step.classList.toggle('schedule-step--up', up ? above >= 0 || above >= below : below < 0 && above > below);
      };
      const show = (): void => {
        place();
        step.classList.remove('is-dismissed');
        const name = document.createElement('strong');
        name.textContent = bar?.dataset.name ?? '';
        line.replaceChildren(name, ` ${bar?.dataset.line ?? ''}`);
      };
      step.addEventListener('pointerenter', show);
      step.addEventListener('focusin', show);
      step.addEventListener('pointerleave', rest);
      step.addEventListener('focusout', rest);
    });
    // Escape closes the open card without moving the pointer or the focus.
    document.addEventListener('keydown', e => { if (e.key === 'Escape') $$('.schedule-step:is(:hover,:focus-within)', plan).forEach(s => s.classList.add('is-dismissed')); });
  });
};
