import { $$, byId } from './dom';
/** Tab switch: one panel at a time. A link to an element inside a closed panel opens that panel first. */
export const tabSwitch = (root: HTMLElement): void => {
  const tabs = $$<HTMLButtonElement>('[role="tab"]', root);
  const panel = (t: HTMLElement): HTMLElement | null => byId(t.getAttribute('aria-controls') ?? '');
  const show = (to: number, focus = false): void => {
    root.style.setProperty('--tab-open', String(to));
    tabs.forEach((t, i) => {
      const on = i === to, p = panel(t);
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      if (p) p.hidden = !on;
      if (on && focus) t.focus({ preventScroll: true });
    });
  };
  tabs.forEach((t, i) => t.addEventListener('click', () => show(i)));
  root.addEventListener('keydown', e => {
    const open = tabs.findIndex(t => t.getAttribute('aria-selected') === 'true');
    const to = { ArrowRight: open + 1, ArrowLeft: open - 1, ...(root.ariaOrientation === 'vertical' && { ArrowDown: open + 1, ArrowUp: open - 1 }), Home: 0, End: tabs.length - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault();
    show((to + tabs.length) % tabs.length, true);
  });
  const fromHash = (): void => {
    const target = byId(location.hash.slice(1)), i = target ? tabs.findIndex(t => panel(t)?.contains(target)) : -1;
    if (i < 0) return;
    show(i);
    target?.scrollIntoView();
  };
  addEventListener('hashchange', fromHash);
  fromHash();
};
