import { $, reducedMotion } from './dom';

/** Ambient motion (collage, sync wave, location maps): moves only while it is on screen, and the button on any of them stops or starts all.
 *  With reduced motion everything stands still until the visitor presses play. draw: for canvases, called with the seconds played so far. */
interface Piece { root: HTMLElement; draw?: (seconds: number) => void; seen: boolean; time: number; last: number; frame: number }
const pieces: Piece[] = [];
let wanted = !reducedMotion();

const sync = (p: Piece): void => {
  const on = wanted && p.seen && !document.hidden;
  p.root.classList.toggle('is-playing', wanted);
  p.root.classList.toggle('is-onscreen', p.seen);
  $('.motion-clip-button', p.root)?.setAttribute('aria-label', wanted ? 'Pause the moving pictures' : 'Play the moving pictures');
  if (!p.draw) return;
  if (!on) { cancelAnimationFrame(p.frame); p.frame = 0; return; }
  if (p.frame) return;
  p.last = performance.now();
  const step = (now: number): void => {
    p.time += Math.min(now - p.last, 64) / 1000;
    p.last = now;
    p.draw?.(p.time);
    p.frame = requestAnimationFrame(step);
  };
  p.frame = requestAnimationFrame(step);
};

export function ambient(root: HTMLElement, draw?: (seconds: number) => void): void {
  const p: Piece = { root, draw, seen: false, time: 0, last: 0, frame: 0 }, button = $<HTMLButtonElement>('.motion-clip-button', root);
  pieces.push(p);
  if (button) {
    button.hidden = false;
    button.addEventListener('click', () => { wanted = !wanted; pieces.forEach(sync); });
  }
  if (draw) new ResizeObserver(() => draw(p.time)).observe(root);
  new IntersectionObserver(([e]) => { p.seen = Boolean(e?.isIntersecting); sync(p); }, { threshold: .1 }).observe(root);
  document.addEventListener('visibilitychange', () => sync(p));
  sync(p);
}

/** Size a canvas to its box at the screen's density and return its context, cleared and in CSS pixels. */
export function canvas2d(c: HTMLCanvasElement): CanvasRenderingContext2D | null {
  const g = c.getContext('2d'), d = Math.min(devicePixelRatio || 1, 2), w = Math.round(c.clientWidth * d), h = Math.round(c.clientHeight * d);
  if (!g || !w || !h) return null;
  if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
  g.setTransform(d, 0, 0, d, 0, 0);
  g.clearRect(0, 0, c.clientWidth, c.clientHeight);
  return g;
}
