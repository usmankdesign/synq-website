import { $$, byId } from './dom';
/** Schedule: the switch shows one plan at a time. */
export const schedule = (root: HTMLElement): void => {
  const options = $$<HTMLButtonElement>('.schedule-option', root);
  options.forEach(o => o.addEventListener('click', () => options.forEach(x => {
    const on = x === o, plan = byId(x.getAttribute('aria-controls') ?? '');
    x.setAttribute('aria-pressed', String(on));
    if (plan) plan.hidden = !on;
  })));
};
