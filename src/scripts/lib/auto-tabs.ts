import { $, $$, byId, reducedMotion } from './dom';
/** Auto tabs, for ValueTabs: one panel at a time, chosen with a tab or the arrow keys.
 *  While the block is in view it moves on by itself: the open tab's progress line fills (a CSS animation), and when it ends the next tab opens.
 *  A pointer on the block or the keyboard inside it holds it; a chosen tab stops it for good, as does the pause button. With reduced motion it never starts. */
export const autoTabs = (root: HTMLElement): void => {
  const tabs = $$<HTMLButtonElement>('[role="tab"]', root), list = $('[role="tablist"]', root), pause = $('[data-pause]', root);
  let open = 0;
  const show = (to: number, focus = false): void => {
    open = (to + tabs.length) % tabs.length;
    root.classList.add('is-changed'); // the first panel stands still; from here on panels arrive with their animation
    tabs.forEach((tab, i) => {
      tab.setAttribute('aria-selected', String(i === open));
      tab.tabIndex = i === open ? 0 : -1;
      tab.classList.toggle('is-done', i < open);
      byId(tab.getAttribute('aria-controls') ?? '')?.classList.toggle('is-active', i === open);
    });
    const tab = tabs[open];
    if (!tab) return;
    // On a phone the tabs can be wider than the screen: bring the open one into view without moving the page.
    if (list && list.scrollWidth > list.clientWidth) list.scrollTo({ left: tab.offsetLeft - (list.clientWidth - tab.offsetWidth) / 2, behavior: reducedMotion() ? 'auto' : 'smooth' });
    if (focus) tab.focus({ preventScroll: true });
  };
  const stop = (off = true): void => {
    root.classList.toggle('is-stopped', off);
    pause?.setAttribute('aria-label', (pause.getAttribute('aria-label') ?? '').replace(/^\w+/, off ? 'Play' : 'Pause'));
  };
  tabs.forEach((tab, i) => tab.addEventListener('click', () => { stop(); show(i); }));
  pause?.addEventListener('click', () => stop(!root.classList.contains('is-stopped')));
  list?.addEventListener('keydown', e => {
    const to = { ArrowRight: open + 1, ArrowDown: open + 1, ArrowLeft: open - 1, ArrowUp: open - 1, Home: 0, End: tabs.length - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault();
    stop();
    show(to, true);
  });
  root.addEventListener('animationend', e => { if (e.target instanceof Element && e.target.matches('[data-progress]')) show(open + 1); });
  root.classList.add('is-waiting'); // the first example starts to play when the block is first seen
  new IntersectionObserver(([e]) => {
    root.classList.toggle('is-seen', Boolean(e?.isIntersecting));
    if (e?.isIntersecting) root.classList.remove('is-waiting');
  }, { threshold: .3 }).observe(root);
};
