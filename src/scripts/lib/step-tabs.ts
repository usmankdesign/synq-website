import { $, $$, byId, reducedMotion } from './dom';
/** Step tabs: one panel at a time, chosen with a tab, the arrow keys or the two buttons. The line runs up to the open tab. */
export const stepTabs = (root: HTMLElement): void => {
  const tabs = $$<HTMLButtonElement>('[role="tab"]', root), list = $('[role="tablist"]', root), count = $('[data-current]', root);
  const moves = $$<HTMLButtonElement>('[data-move]', root);
  const links = $$('[data-link]', root);
  let open = 0;
  const show = (to: number, focus = false): void => {
    open = Math.max(0, Math.min(tabs.length - 1, to));
    tabs.forEach((tab, i) => {
      tab.setAttribute('aria-selected', String(i === open));
      tab.tabIndex = i === open ? 0 : -1;
      tab.classList.toggle('is-done', i < open);
      byId(tab.getAttribute('aria-controls') ?? '')?.classList.toggle('is-active', i === open);
    });
    links.forEach((link, i) => link.classList.toggle('is-active', i === open));
    if (count) count.textContent = String(open + 1);
    moves.forEach(b => { const next = open + Number(b.dataset.move); b.setAttribute('aria-disabled', String(next < 0 || next >= tabs.length)); });
    const tab = tabs[open];
    if (!tab) return;
    // On a phone the tabs are wider than the screen: bring the open one into view without moving the page.
    if (list) list.scrollTo({ left: tab.offsetLeft - (list.clientWidth - tab.offsetWidth) / 2, behavior: reducedMotion() ? 'auto' : 'smooth' });
    if (focus) tab.focus({ preventScroll: true });
  };
  tabs.forEach((tab, i) => tab.addEventListener('click', () => show(i)));
  moves.forEach(b => b.addEventListener('click', () => show(open + Number(b.dataset.move))));
  list?.addEventListener('keydown', e => {
    const to = { ArrowRight: open + 1, ArrowLeft: open - 1, Home: 0, End: tabs.length - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault();
    show((to + tabs.length) % tabs.length, true);
  });
};
