import { $$, byId } from './dom';
/** Price picker: one option open at a time. On a phone the details open under the row, so the row keeps its place on screen. */
export const pricePicker = (root: HTMLElement): void => {
  const options = $$<HTMLButtonElement>('.price-option', root);
  const open = (chosen: HTMLButtonElement): void => {
    const top = chosen.getBoundingClientRect().top;
    options.forEach(o => {
      o.setAttribute('aria-pressed', String(o === chosen));
      byId(o.getAttribute('aria-controls') ?? '')?.classList.toggle('is-active', o === chosen);
    });
    const moved = chosen.getBoundingClientRect().top - top;
    if (moved) scrollBy({ top: moved, behavior: 'instant' });
  };
  options.forEach(o => o.addEventListener('click', () => open(o)));
  const fromHash = (): void => {
    const o = options.find(x => x.id === location.hash.slice(1));
    if (!o) return;
    open(o);
    o.scrollIntoView();
  };
  addEventListener('hashchange', fromHash);
  fromHash();
};
