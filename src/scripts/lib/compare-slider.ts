import { $ } from './dom';
/** Compare slider: the range input over the picture sets --compare-at, which moves the line and cuts the upper picture. */
export const compareSlider = (root: HTMLElement): void => {
  const stage = $('.compare-stage', root), range = $<HTMLInputElement>('.compare-range', root);
  if (!stage || !range) return;
  const set = (): void => {
    const v = Number(range.value);
    stage.style.setProperty('--compare-at', `${v}%`);
    range.setAttribute('aria-valuetext', `${range.dataset.before} ${v}%, ${range.dataset.after} ${100 - v}%`);
  };
  range.addEventListener('input', set);
  set();
};
