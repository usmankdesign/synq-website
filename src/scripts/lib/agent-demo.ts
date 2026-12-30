import { $, $$, reducedMotion } from './dom';
/** Agent demos: each window plays its story again and again while it is in view. A press on a control, or keyboard focus on one, holds it,
 *  so nothing changes under the visitor's hand; it goes on some seconds later. The pause button stops it for good. With reduced motion it stands finished. */
const SAID: Record<string, string> = { live: 'Published.', changed: 'Claude made the change.', ready: 'Back to the draft, ready for review.', preview: 'Preview of the page with three new questions.' };
/** What happens after the story is told: the states a window passes through, and when it starts again (ms). */
const AFTER: Record<string, [string, number][]> = { claude: [['ready', 4000], ['preview', 5600], ['live', 8600], ['', 11000]], system: [['ready', 3600], ['changed', 5600], ['live', 7800], ['', 10200]], slack: [['ready', 4000], ['changed', 5800], ['live', 8000], ['', 10400]] };
const HOLD = 8000;

export const agentDemo = (root: HTMLElement): void => {
  const kind = root.dataset.demo ?? '', parts = $$('[data-at]', root), typed = $('[data-type]', root), full = typed?.textContent ?? '';
  const said = $('.agent-said', root);
  const pause = $('[data-pause]', root);
  let timers: number[] = [], seen = false, held = 0;
  const later = (ms: number, run: () => void): void => { timers.push(setTimeout(run, ms)); };

  const state = (to: string, tell = false): void => {
    root.dataset.state = to;
    if (to === 'changed') root.dataset.changed = ''; else if (to !== 'live') delete root.dataset.changed;
    $$('[data-in]', root).forEach(e => { e.hidden = !(e.dataset.in ?? '').split(' ').includes(to); });
    $$('[data-act="preview"]', root).forEach(b => b.setAttribute('aria-pressed', String(to === 'preview')));
    if (tell && said) said.textContent = SAID[to] ?? '';
  };
  const stop = (): void => { timers.forEach(clearTimeout); timers = []; };
  const finish = (): void => {
    stop();
    parts.forEach(p => p.classList.remove('is-waiting'));
    if (typed) typed.textContent = full;
  };
  const arm = (): void => {
    stop();
    parts.forEach(p => p.classList.add('is-waiting'));
    state(kind === 'claude' ? 'type' : 'work');
    if (typed) typed.textContent = '';
  };
  const play = (): void => {
    clearTimeout(held);
    if (!seen || root.classList.contains('is-paused')) return;
    arm();
    parts.forEach(p => later(Number(p.dataset.at), () => p.classList.remove('is-waiting')));
    if (kind === 'claude') {
      for (let i = 1; i <= full.length; i++) later(100 + i * 22, () => { if (typed) typed.textContent = full.slice(0, i); });
      later(1100, () => state('work'));
    }
    AFTER[kind]?.forEach(([to, ms]) => later(ms, () => { if (to) state(to); else play(); }));
  };
  /** The visitor has the window: show it finished, and go on after a while without a press. */
  const hold = (): void => {
    finish();
    clearTimeout(held);
    held = setTimeout(() => { if ($(':focus-visible:not([data-pause])', root)) hold(); else play(); }, HOLD);
  };

  $$('[data-act]', root).forEach(b => b.addEventListener('click', () => {
    hold();
    const to = { approve: 'live', undo: 'ready', change: 'changed', preview: root.dataset.state === 'preview' ? 'ready' : 'preview' }[b.dataset.act ?? ''] ?? 'ready';
    const focused = document.activeElement === b;
    state(to, true);
    // The pressed button may be gone in the new state: move focus to the first one that is there.
    if (focused && b.offsetParent === null) $$('[data-act]', root).find(x => x.offsetParent !== null)?.focus();
  }));
  if (reducedMotion()) return;
  pause?.addEventListener('click', () => {
    const off = root.classList.toggle('is-paused');
    pause.setAttribute('aria-label', (pause.getAttribute('aria-label') ?? '').replace(/^\w+/, off ? 'Play' : 'Pause'));
    if (off) { clearTimeout(held); stop(); } else play();
  });
  root.addEventListener('focusin', e => { if (e.target instanceof Element && e.target !== pause && e.target.matches(':focus-visible')) hold(); });
  arm();
  new IntersectionObserver(es => es.forEach(e => {
    if (seen === e.isIntersecting) return;
    seen = e.isIntersecting;
    if (seen) play(); else { clearTimeout(held); stop(); }
  }), { threshold: .3 }).observe(root);
};
