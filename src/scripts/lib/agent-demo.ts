import { $, $$, reducedMotion } from './dom';
/** Agent demos: each window plays its story again and again while it is in view. A press on a control, or keyboard focus on one, holds it,
 *  so nothing changes under the visitor's hand; it goes on some seconds later. The pause button stops it for good. With reduced motion it stands finished. */
const SAID: Record<string, string> = { live: 'Published.', changed: 'Claude made the change. The button is yellow now.', ready: 'Back to the draft, ready for review.', preview: 'Preview of the page with three new questions.' };
/** What happens after the story is told: the states a window passes through, and when it starts again (ms). */
const AFTER: Record<string, [string, number][]> = { claude: [['ready', 4000], ['preview', 5600], ['live', 8600], ['', 11000]], slack: [['ready', 4000], ['changed', 5800], ['live', 8000], ['', 10400]] };
/** The tokens Claude picks, one every two seconds, in a loop. */
const PICKS = ['[data-corner=round]', '[data-color=gray]', '[data-corner=square]', '[data-color=black]', '[data-corner=soft]', '[data-color=yellow]'];
const HOLD = 8000;

export const agentDemo = (root: HTMLElement): void => {
  const kind = root.dataset.demo ?? '', parts = $$('[data-at]', root), typed = $('[data-type]', root), full = typed?.textContent ?? '';
  const said = $('.agent-said', root), site = $('.agent-site', root), count = $('[data-count]', root), from = $('[data-from]', root);
  const cursor = $('.agent-cursor', root), pause = $('[data-pause]', root);
  let timers: number[] = [], frame = 0, pick = 0, seen = false, held = 0;
  const later = (ms: number, run: () => void): void => { timers.push(setTimeout(run, ms)); };

  const state = (to: string, tell = false): void => {
    root.dataset.state = to;
    if (to === 'changed') root.dataset.button = 'yellow'; else if (to !== 'live') delete root.dataset.button;
    $$('[data-in]', root).forEach(e => { e.hidden = !(e.dataset.in ?? '').split(' ').includes(to); });
    $$('[data-act="preview"]', root).forEach(b => b.setAttribute('aria-pressed', String(to === 'preview')));
    if (tell && said) said.textContent = SAID[to] ?? '';
  };
  const stop = (): void => { timers.forEach(clearTimeout); timers = []; cancelAnimationFrame(frame); };
  /** Count the pages up, as they take the new value. */
  const pages = (): void => {
    const start = performance.now();
    cancelAnimationFrame(frame);
    const step = (now: number): void => {
      const k = Math.min(1, Math.max(0, now - start) / 900);
      if (count) count.textContent = String(Math.round(12 * k));
      if (k < 1) frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
  };
  const choose = (key: 'color' | 'corner', value: string, move = true): void => {
    if (!site) return;
    site.dataset[key] = value;
    $$(`button[data-${key}]`, root).forEach(b => b.setAttribute('aria-pressed', String(b.dataset[key] === value)));
    if (from) from.textContent = key === 'color' ? 'from one color change' : 'from one corner change';
    if (move && !reducedMotion()) pages(); else if (count) count.textContent = '12';
  };
  const finish = (): void => {
    stop();
    parts.forEach(p => p.classList.remove('is-waiting'));
    if (typed) typed.textContent = full;
    if (count) count.textContent = '12';
  };
  const point = (): void => {
    const target = $(`button${PICKS[pick]}`, root), box = cursor?.parentElement?.getBoundingClientRect();
    if (!target || !cursor || !box) return;
    const at = target.getBoundingClientRect();
    root.classList.add('is-pointing');
    cursor.classList.toggle('is-end', at.left - box.left > box.width - 100);
    cursor.style.transform = `translate(${at.left + at.width / 2 - box.left}px,${at.top + at.height / 2 - box.top}px)`;
    later(850, () => { cursor.classList.add('is-pressing'); choose(target.dataset.color ? 'color' : 'corner', target.dataset.color ?? target.dataset.corner ?? ''); });
    later(1000, () => cursor.classList.remove('is-pressing'));
    later(2200, () => { pick = (pick + 1) % PICKS.length; point(); });
  };
  const arm = (): void => {
    stop();
    if (kind === 'system') return;
    parts.forEach(p => p.classList.add('is-waiting'));
    state(kind === 'claude' ? 'type' : 'work');
    if (typed) typed.textContent = '';
  };
  const play = (): void => {
    clearTimeout(held);
    if (!seen || root.classList.contains('is-paused')) return;
    arm();
    if (kind === 'system') { later(400, point); return; }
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
    root.classList.remove('is-pointing');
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
  $$('button[data-color],button[data-corner]', root).forEach(b => b.addEventListener('click', () => {
    hold();
    if (b.dataset.color) choose('color', b.dataset.color); else choose('corner', b.dataset.corner ?? 'soft');
    if (said) said.textContent = `${b.getAttribute('aria-label') ?? b.textContent ?? ''}. 12 pages updated.`;
  }));
  if (reducedMotion()) return;
  pause?.addEventListener('click', () => {
    const off = root.classList.toggle('is-paused');
    pause.setAttribute('aria-label', (pause.getAttribute('aria-label') ?? '').replace(/^\w+/, off ? 'Play' : 'Pause'));
    if (off) { clearTimeout(held); stop(); if (count) count.textContent = '12'; } else play();
  });
  root.addEventListener('focusin', e => { if (e.target instanceof Element && e.target !== pause && e.target.matches(':focus-visible')) hold(); });
  arm();
  new IntersectionObserver(es => es.forEach(e => {
    if (seen === e.isIntersecting) return;
    seen = e.isIntersecting;
    if (seen) play(); else { clearTimeout(held); stop(); }
  }), { threshold: .3 }).observe(root);
};
