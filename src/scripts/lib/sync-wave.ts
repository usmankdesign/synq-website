import { $, $$ } from './dom';
import { ambient, canvas2d } from './ambient';

/** Sync wave: each line starts at its craft with its own height, length and pace, and bends into one shared wave that ends at the mark. */
const LOOSE = [
  { height: 15, length: 96, pace: 1.5, start: 0 },
  { height: 24, length: 168, pace: -1.1, start: 1.9 },
  { height: 11, length: 62, pace: 2.1, start: 4.1 },
  { height: 20, length: 128, pace: -1.7, start: 2.7 },
];
const SHARED = { height: 13, length: 132, pace: 2 };
const REST = .56;          // where the lines meet, as a share of the way, while the pointer is away
const REACH = .2;          // half the distance over which they bend together
const RAMP = 40;           // px over which a line leaves its craft and reaches the mark
const smooth = (a: number, b: number, v: number): number => { const k = Math.min(1, Math.max(0, (v - a) / (b - a))); return k * k * (3 - 2 * k); };

export function syncWave(root: HTMLElement): void {
  const canvas = $<HTMLCanvasElement>('.sync-wave-canvas', root), mark = $('.sync-wave-mark', root), crafts = $$('.sync-wave-crafts > *', root);
  if (!canvas || !mark) return;
  let aim = REST, meet = REST;
  root.addEventListener('pointermove', e => { const b = root.getBoundingClientRect(); aim = Math.min(.74, Math.max(.36, (e.clientX - b.left) / b.width)); });
  root.addEventListener('pointerleave', () => { aim = REST; });

  const draw = (t: number): void => {
    const g = canvas2d(canvas);
    if (!g) return;
    meet += (aim - meet) * .06;
    // full names: the build keeps only the tokens whose names it finds
    const css = getComputedStyle(root), color = (n: string): string => css.getPropertyValue(n).trim();
    const box = canvas.getBoundingClientRect(), end = mark.getBoundingClientRect(), x1 = end.left - box.left, mid = end.top - box.top + end.height / 2, W = box.width;
    const left = Math.min(...crafts.map(c => c.getBoundingClientRect().right)) - box.left, at = (v: number): number => left + (x1 - left) * v;
    const near = Math.min(1, W / 900), scale = .55 + .45 * near;       // smaller waves on a phone
    const shared = (x: number): number => mid + SHARED.height * scale * Math.sin(x / (SHARED.length * scale) * Math.PI * 2 - t * SHARED.pace) * smooth(0, RAMP, x1 - x);
    g.lineCap = 'round'; g.lineJoin = 'round';

    // the glow under the shared line
    const from = at(meet + REACH * .4), glow = g.createLinearGradient(from, 0, at(meet + REACH), 0), halo = color('--sync-wave-halo');
    glow.addColorStop(0, 'transparent'); glow.addColorStop(1, halo);
    g.strokeStyle = glow; g.lineWidth = 14 * scale; g.beginPath();
    for (let x = from; x <= x1; x += 3) g.lineTo(x, shared(x));
    g.stroke();

    crafts.forEach((c, i) => {
      const l = LOOSE[i % LOOSE.length]!, b = c.getBoundingClientRect(), x0 = b.right - box.left + 12, lane = b.top - box.top + b.height / 2;
      const ink = g.createLinearGradient(at(meet - REACH), 0, at(meet + REACH), 0);
      ink.addColorStop(0, color('--sync-wave-loose')); ink.addColorStop(1, color('--sync-wave-ink'));
      g.strokeStyle = ink; g.lineWidth = 2; g.beginPath();
      for (let x = x0; x <= x1; x += 3) {
        const k = smooth(at(meet - REACH), at(meet + REACH), x), own = lane + l.height * scale * Math.sin((x - x0) / (l.length * scale) * Math.PI * 2 + l.start - t * l.pace) * smooth(0, RAMP, x - x0);
        g.lineTo(x, own + (shared(x) - own) * k);
      }
      g.stroke();
    });
  };
  ambient(root, draw);
}
