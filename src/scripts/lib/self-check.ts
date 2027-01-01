import { $, $$ } from './dom';

/** Self check: shows the answer that fits the ticked signs and fills the meter. Nothing is stored or sent. */
export const selfCheck = (root: HTMLElement) => root.addEventListener('change', () => {
  const on = $$<HTMLInputElement>('input', root).filter(i => i.checked), n = on.length;
  const id = on.some(i => i.dataset.urgent !== undefined) ? 'urgent' : n > 2 ? 'many' : n ? 'few' : 'none';
  root.dataset.count = String(n);
  $('.self-meter b', root)!.textContent = String(n);
  $$('.self-meter i', root).forEach((e, i) => e.classList.toggle('is-on', i < n));
  $$('.self-answer', root).forEach(e => { e.hidden = e.dataset.result !== id; });
});
