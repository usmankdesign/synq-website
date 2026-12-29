import { $, $$, reducedMotion } from './dom';
import { ambient, canvas2d } from './ambient';

/** Location maps: rings run out from the marked city, one after the other, and one from the pointer when it moves over a map. */
interface Ring { x: number; y: number; born: number }
const EVERY = 3.4;         // seconds between two rings of a city
const PACE = 13;           // dots a ring travels in a second
const LIFE = 4.2;          // seconds until a ring has faded
const noise = (x: number, y: number): number => { const n = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return n - Math.floor(n); };

export function locationMap(root: HTMLElement): void {
  let now = 0;
  const maps = $$('.location-map', root).map((el, i) => {
    const rows = (el.dataset.rows ?? '').split('/'), [cx = 0, cy = 0] = (el.dataset.city ?? '').split(',').map(Number);
    const dots = rows.flatMap((r, y) => [...r].flatMap((c, x) => (c === 'o' ? [{ x, y, n: noise(x, y) }] : [])));
    const map = { el, canvas: $<HTMLCanvasElement>('canvas', el), cols: rows[0]?.length ?? 1, city: { x: cx, y: cy }, dots, rings: [] as Ring[], next: i * EVERY / 2, touched: -1 };
    el.addEventListener('pointermove', e => {
      if (now - map.touched < .5) return;
      const b = el.getBoundingClientRect(), u = b.width / map.cols;
      map.touched = now;
      map.rings.push({ x: (e.clientX - b.left) / u - .5, y: (e.clientY - b.top) / u - .5, born: now });
    });
    return map;
  });
  ambient(root, t => {
    now = t;
    maps.forEach(m => {
      if (t >= m.next) { m.rings.push({ ...m.city, born: t }); m.next = t + EVERY; }
      m.rings = m.rings.filter(r => t - r.born < LIFE);
      const g = m.canvas && canvas2d(m.canvas);
      if (!g || !m.canvas) return;
      const u = m.canvas.clientWidth / m.cols;
      g.fillStyle = getComputedStyle(m.canvas).color;
      m.dots.forEach(d => {
        let s = 0;
        m.rings.forEach(r => {
          const age = t - r.born, off = (Math.hypot(d.x - r.x, d.y - r.y) + (d.n - .5) * 3 - age * PACE) / 1.9;
          s = Math.max(s, Math.exp(-off * off) * (1 - age / LIFE));
        });
        if (s < .08) return;
        g.globalAlpha = .7 * s;
        g.beginPath(); g.arc((d.x + .5) * u, (d.y + .5) * u, u * (.23 + .1 * s), 0, 7); g.fill();
      });
    });
  });
}

/** The picture in the title: it changes every beat while the title is on screen, and opens the row of all pictures. */
export function locationTitle(root: HTMLElement): void {
  const button = $<HTMLButtonElement>('.location-photo', root), row = $('.location-shots', root), faces = $$('.location-face img', root);
  if (!button || !row) return;
  button.addEventListener('click', () => {
    row.hidden = false;        // the large pictures load on the first press
    void row.offsetHeight;     // so the row still slides open that first time
    const open = root.classList.toggle('is-open');
    button.setAttribute('aria-expanded', String(open));
    row.inert = !open;
  });
  if (reducedMotion() || faces.length < 2) return;
  let at = 0, timer = 0;
  new IntersectionObserver(([e]) => {
    clearInterval(timer);
    if (e?.isIntersecting) timer = window.setInterval(() => { at = (at + 1) % faces.length; faces.forEach((f, i) => f.classList.toggle('is-on', i === at)); }, 2400);
  }).observe(button);
}
