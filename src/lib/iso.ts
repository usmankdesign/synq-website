/** Orthographic drawing for the illustrations: 3D points in, SVG paths out, at build time. No perspective, so parallel
    edges stay parallel and every drawing on the site shares one viewpoint.
    x runs right and towards the viewer, y runs left and towards the viewer, z runs up. */
export type P3 = [number, number, number];
type P2 = [number, number];
const RAD = Math.PI / 180;
const f = (n: number): string => String(Math.round(n * 100) / 100);

export interface View { turn?: number; tilt?: number; scale: number; x: number; y: number }
export interface Shape { side: string; face: string }

/** Convex hull (monotone chain): the outline of a flat shape swept along a line. */
const hull = (pts: P2[]): P2[] => {
  const s = [...pts].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const half = (list: P2[]): P2[] => {
    const out: P2[] = [];
    for (const p of list) {
      while (out.length > 1) {
        const a = out[out.length - 2]!, b = out[out.length - 1]!;
        if ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) > 0) break;
        out.pop();
      }
      out.push(p);
    }
    return out.slice(0, -1);
  };
  return [...half(s), ...half(s.reverse())];
};
const path = (pts: P2[], close = true): string => `M${pts.map(p => `${f(p[0])} ${f(p[1])}`).join('L')}${close ? 'Z' : ''}`;

/** A rounded rectangle as points in its own plane. */
const rounded = (w: number, h: number, r: number): P2[] => {
  const k = Math.min(r, w / 2, h / 2), out: P2[] = [];
  const corner = (cx: number, cy: number, from: number): void => {
    for (let i = 0; i <= 6; i++) { const a = (from + i * 15) * RAD; out.push([cx + k * Math.cos(a), cy + k * Math.sin(a)]); }
  };
  corner(w - k, h - k, 0); corner(k, h - k, 90); corner(k, k, 180); corner(w - k, k, 270);
  return out;
};

export const iso = ({ turn = 30, tilt = 35, scale, x: ox, y: oy }: View) => {
  const ca = Math.cos(turn * RAD), sa = Math.sin(turn * RAD), st = Math.sin(tilt * RAD), ct = Math.cos(tilt * RAD);
  const at = ([x, y, z]: P3): P2 => [ox + scale * (x * ca - y * sa), oy + scale * ((x * sa + y * ca) * st - z * ct)];
  const delta = (d: P3): P2 => { const a = at([0, 0, 0]), b = at(d); return [b[0] - a[0], b[1] - a[1]]; };
  const matrix = (o: P3, u: P3, v: P3): string => {
    const p = at(o), a = delta(u), b = delta(v);
    return `matrix(${[a[0], a[1], b[0], b[1]].map(n => String(Math.round(n / scale * 1e4) / 1e4)).join(' ')} ${f(p[0])} ${f(p[1])})`;
  };
  return {
    at,
    /** A flat plate on the ground plane: top face and the wall under it. (x, y) is its back corner, z its underside. */
    plate: (x: number, y: number, z: number, w: number, d: number, h: number, r = 0): Shape => {
      const top = rounded(w, d, r).map(([a, b]) => at([x + a, y + b, z + h]));
      const foot = rounded(w, d, r).map(([a, b]) => at([x + a, y + b, z]));
      return { side: path(hull([...top, ...foot])), face: path(top) };
    },
    /** A panel standing on its long edge, facing the viewer's left; t is its thickness. */
    panel: (x: number, y: number, z: number, w: number, h: number, t: number, r = 0): Shape => {
      const front = rounded(w, h, r).map(([a, b]) => at([x + a, y + t, z + b]));
      const back = rounded(w, h, r).map(([a, b]) => at([x + a, y, z + b]));
      return { side: path(hull([...front, ...back])), face: path(front) };
    },
    /** A panel standing across the x axis, facing the viewer's right. */
    gate: (x: number, y: number, z: number, d: number, h: number, t: number, r = 0): Shape => {
      const front = rounded(d, h, r).map(([a, b]) => at([x + t, y + a, z + b]));
      const back = rounded(d, h, r).map(([a, b]) => at([x, y + a, z + b]));
      return { side: path(hull([...front, ...back])), face: path(front) };
    },
    line: (...pts: P3[]): string => path(pts.map(at), false),
    /** A curve through sampled points of a function of 0..1. */
    curve: (fn: (t: number) => P3, n = 48, close = false): string => path(Array.from({ length: n + (close ? 0 : 1) }, (_, i) => at(fn(i / n))), close),
    /** Transforms that lay flat artwork (text, screens) on the ground or on a panel's face. */
    onGround: (x: number, y: number, z: number): string => matrix([x, y, z], [1, 0, 0], [0, 1, 0]),
    onPanel: (x: number, y: number, z: number): string => matrix([x, y, z], [1, 0, 0], [0, 0, -1]),
    onGate: (x: number, y: number, z: number): string => matrix([x, y, z], [0, -1, 0], [0, 0, -1]),
    /** How far a 3D move travels on screen, as CSS custom properties for the motion keyframes. */
    move: (d: P3): string => { const [a, b] = delta(d); return `--dx:${f(a)}px;--dy:${f(b)}px`; },
    scale,
  };
};
