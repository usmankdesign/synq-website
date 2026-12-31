/* Homepage behaviour. Shared behaviour lives in src/scripts/site.ts.
 *   reel     hero slideshow with progress bars, captions and play/pause (#reel)
 *   heading  pictures in the page heading, each a link to its case (.hp)
 *   cursor   custom cursor over case-study media (#cur)
 *   swap     image swaps inside cards (.swap)
 *   stories  testimonial accordion (#acc)
 *   counts   stat cards count up ([data-count-up])
 *   strip    80/20 strip fill and figures (.split)
 *   services expandable service rows, opened by #svc-* deep links (#sl)
 *   proof    hero proof cards (#hcs)
 */
import { $, $$, byId, countUp, reducedMotion, finePointer } from '../lib/dom';
import { headingPictures } from '../lib/heading-pictures';

const RM = reducedMotion();
const fine = finePointer();
const hoverable = matchMedia('(hover:hover)').matches;
/** Runs the last thing a pointer asked for, after a short wait, so that crossing a row of cards doesn't open each one. */
const soon = () => {
  let timer: ReturnType<typeof setTimeout> | undefined;
  return (el: HTMLElement, event: string, wait: number, run: () => void): void =>
    el.addEventListener(event, () => { clearTimeout(timer); timer = setTimeout(run, wait); });
};

// hero reel
{
  const reel = byId('reel'), bars = byId('rbars'), cap = byId('rcap'), pp = byId('rpp');
  if (reel && bars && cap && pp) {
    const figs = $$('figure', reel);
    const DUR = 5200;
    let cur = 0, t0 = performance.now(), elapsed = 0, paused = RM;
    figs.forEach((f, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.ariaLabel = 'Show ' + f.dataset.title;
      b.append(document.createElement('i'));
      b.addEventListener('click', () => go(i));
      bars.append(b);
    });
    const bs = [...bars.children] as HTMLElement[];
    const fill = (b: HTMLElement) => $('i', b);
    // a hidden slide's picture is not downloaded, so each slide is shown one step before its turn
    const load = (i: number) => { const f = figs[i]; if (f?.hidden) { f.hidden = false; void f.offsetWidth; } };
    function go(i: number): void {
      figs[cur]?.classList.remove('is-active');
      bs[cur]?.style.removeProperty('--p');
      fill(bs[cur]!)?.style.removeProperty('--p');
      cur = (i + figs.length) % figs.length;
      load(cur);
      figs[cur]?.classList.add('is-active');
      load((cur + 1) % figs.length);
      const { title = '', sub = '' } = figs[cur]?.dataset ?? {};
      const name = document.createElement('b');
      name.textContent = title;
      cap!.replaceChildren(name, sub);
      elapsed = 0;
      bs.forEach((b, k) => fill(b)?.style.setProperty('--p', k < cur ? '100%' : '0%'));
    }
    function tick(now: number): void {
      const dt = now - t0; t0 = now;
      if (!paused && !document.hidden) { elapsed += dt; if (elapsed >= DUR) go(cur + 1); }
      fill(bs[cur]!)?.style.setProperty('--p', Math.min(elapsed / DUR * 100, 100) + '%');
      requestAnimationFrame(tick);
    }
    const setPaused = (p: boolean) => {
      paused = p;
      pp.ariaLabel = (p ? 'Play' : 'Pause') + ' slideshow';
      $('path', pp)?.setAttribute('d', p ? 'M3 2l7 4-7 4z' : 'M3 2h2v8H3zM7 2h2v8H7z');
    };
    pp.addEventListener('click', () => setPaused(!paused));
    setPaused(paused); go(0); requestAnimationFrame(tick);
  }
}

// pictures in the heading
headingPictures();

// custom cursor on case cards
{
  const cursor = byId('cur');
  if (cursor && fine && !RM) {
    let x = 0, y = 0, cx = 0, cy = 0;
    addEventListener('pointermove', e => { x = e.clientX; y = e.clientY; }, { passive: true });
    const loop = () => {
      cx += (x - cx) * .18; cy += (y - cy) * .18;
      cursor.style.transform = `translate(${cx}px,${cy}px) scale(${cursor.classList.contains('is-active') ? 1 : 0})`;
      requestAnimationFrame(loop);
    };
    loop();
    $$('.case .media').forEach(c => ['enter', 'leave'].forEach((when, i) => c.addEventListener('pointer' + when, () => cursor.classList.toggle('is-active', !i))));
  }
}

// image swaps
if (!RM) {
  $$('.swap').forEach((w, k) => {
    let i = 0;
    setTimeout(() => setInterval(() => {
      i++;
      [...w.children].forEach((c, n, all) => c.toggleAttribute('data-on', n === i % all.length));
    }, 2000), k * 1000);
  });
}

// testimonial accordion
{
  const a = byId('acc');
  if (a) {
    const items = $$('.sty', a);
    const after = soon();
    const fit = () => {
      const open = $('.sty.is-active', a);
      if (!open) return;
      const n = items.length, gap = parseFloat(getComputedStyle(a).columnGap) || 12;
      const closed = items.find(x => x !== open);
      const cw = closed ? closed.getBoundingClientRect().width : 0;
      const W = a.clientWidth - (n - 1) * (cw + gap);
      a.style.setProperty('--pw', Math.max(320, W - (W * .40 + 10)) + 'px');
    };
    addEventListener('resize', fit);
    requestAnimationFrame(fit);
    const set = (t: HTMLElement) => items.forEach(x => {
      const o = x === t;
      x.classList.toggle('is-active', o);
      $('.tap', x)?.setAttribute('aria-expanded', String(o));
    });
    items.forEach(x => {
      $('.tap', x)?.addEventListener('click', () => set(x));
      if (hoverable) after(x, 'mouseenter', 140, () => set(x));
    });
  }
}

// stat cards
$$('[data-count-up]').forEach(e => countUp(e));

// AI and team strip: fills from the left while the figures count up, once it is on screen
{
  const w = $('.split');
  const bar = w && $('.bar', w);
  if (w && bar && !RM) {
    w.classList.add('is-waiting');
    countUp(w, () => w.classList.remove('is-waiting'));
  }
}

// service rows
{
  const list = byId('sl');
  if (list) {
    const rows = $$('.si', list);
    const set = (x: HTMLElement | null) => rows.forEach(i => {
      const o = i === x;
      i.classList.toggle('is-open', o);
      i.setAttribute('aria-expanded', String(o));
    });
    rows.forEach(i => {
      const toggle = () => set(i.classList.contains('is-open') ? null : i);
      i.addEventListener('click', e => { if (!(e.target as Element).closest('a')) toggle(); });
      i.addEventListener('keydown', e => { if (e.target === i && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); toggle(); } });
    });
    const go = (id: string) => {
      const r = byId(id);
      if (!r) return;
      set(r);
      requestAnimationFrame(() => {
        const y = r.getBoundingClientRect().top + scrollY - 90;
        scrollTo({ top: y, behavior: reducedMotion() ? 'auto' : 'smooth' });
      });
      history.replaceState(null, '', '#' + id);
    };
    if (/^#svc-/.test(location.hash)) setTimeout(() => go(location.hash.slice(1)), 300);
  }
}

// hero proof cards
{
  const w = byId('hcs');
  if (w) {
    const cards = $$('.hc', w);
    const after = soon();
    const fit = () => { const W = w.clientWidth, g = parseFloat(getComputedStyle(w).columnGap) || 0; w.style.setProperty('--pw', Math.max(300, (W - 2 * g) * 2.3 / 4.3) + 'px'); };
    fit(); addEventListener('resize', fit);
    const set = (x: HTMLElement | null) => cards.forEach(c => c.classList.toggle('is-active', c === x));
    cards.forEach(c => {
      if (fine) after(c, 'mouseenter', 90, () => set(c));
      ['click', 'focus'].forEach(e => c.addEventListener(e, () => set(c)));
    });
    if (fine) after(w, 'mouseleave', 160, () => set(null));
  }
}
