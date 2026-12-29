import { $, $$, reducedMotion } from './dom';
/** Agent demos: each window plays its story once when it comes into view, then answers the visitor. With reduced motion it opens finished.
 *  The first press on a control ends the story, so nothing moves under the visitor's hand. */
const SAID: Record<string, string> = { live: 'Published.', changed: 'Claude made the change. The button is yellow now.', ready: 'Back to the draft, ready for review.', preview: 'Preview of the page with three new questions.' };
const END: Record<string, number> = { claude: 4000, system: 2600, slack: 4000 };

export const agentDemo = (root: HTMLElement): void => {
  const kind = root.dataset.demo ?? '', parts = $$('[data-at]', root), typed = $('[data-type]', root), full = typed?.textContent ?? '';
  const said = $('.agent-said', root), site = $('.agent-site', root), count = $('[data-count]', root), from = $('[data-from]', root);
  let timers: number[] = [], frame = 0;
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
  const arm = (): void => {
    stop();
    parts.forEach(p => p.classList.add('is-waiting'));
    if (kind === 'claude') { state('type'); if (typed) typed.textContent = ''; }
    if (kind === 'slack') state('work');
    if (kind === 'system') { choose('color', 'orange', false); choose('corner', 'square', false); if (count) count.textContent = '0'; }
  };
  const play = (): void => {
    arm();
    parts.forEach(p => later(Number(p.dataset.at), () => p.classList.remove('is-waiting')));
    if (kind === 'claude') {
      for (let i = 1; i <= full.length; i++) later(100 + i * 22, () => { if (typed) typed.textContent = full.slice(0, i); });
      later(1100, () => state('work'));
    }
    if (kind === 'system') { later(700, () => choose('color', 'blue')); later(1700, () => choose('corner', 'soft')); }
    else later(END[kind] ?? 4000, () => state('ready'));
  };

  $$('[data-act]', root).forEach(b => b.addEventListener('click', () => {
    finish();
    const to = { approve: 'live', undo: 'ready', change: 'changed', preview: root.dataset.state === 'preview' ? 'ready' : 'preview' }[b.dataset.act ?? ''] ?? 'ready';
    const held = document.activeElement === b;
    state(to, true);
    // The pressed button may be gone in the new state: move focus to the first one that is there.
    if (held && b.offsetParent === null) $$('[data-act]', root).find(x => x.offsetParent !== null)?.focus();
  }));
  $$('button[data-color],button[data-corner]', root).forEach(b => b.addEventListener('click', () => {
    finish();
    if (b.dataset.color) choose('color', b.dataset.color); else choose('corner', b.dataset.corner ?? 'soft');
    if (said) said.textContent = `${b.getAttribute('aria-label') ?? b.textContent ?? ''}. 12 pages updated.`;
  }));
  $('.agent-replay', root)?.addEventListener('click', () => {
    if (reducedMotion()) { finish(); state('ready'); choose('color', 'blue', false); choose('corner', 'soft', false); } else play();
  });

  if (reducedMotion()) return;
  arm();
  const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); play(); } }, { threshold: .4 });
  io.observe(root);
};
