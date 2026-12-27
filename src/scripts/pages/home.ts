/* Homepage behaviour. Shared behaviour lives in src/scripts/site.ts.
 *   reel     hero slideshow with progress bars, captions and play/pause (#reel)
 *   cursor   custom cursor over case-study media (#cur)
 *   code     staggered line timing in the design-to-code panel (.code .ln)
 *   dots     dot field that starts once in view (#dots)
 *   swap     image swaps inside cards (.swap)
 *   stories  testimonial accordion (#acc)
 *   counts   count-up stats (#cst3)
 *   services expandable service rows, opened by #svc-* deep links (#sl)
 *   proof    hero proof cards (#hcs)
 */
import { $, $$, byId, reducedMotion, finePointer } from '../lib/dom';

const RM = reducedMotion();
const fine = finePointer();
const hoverable = matchMedia('(hover:hover)').matches;

// code panel
$$('.code .ln').forEach((l, i) => { l.style.transitionDelay = i * 70 + 'ms'; });

// hero reel
{
  const reel = byId('reel'), bars = byId('rbars'), cap = byId('rcap'), pp = byId('rpp');
  if (reel && bars && cap && pp) {
    const figs = $$('figure', reel);
    const DUR = 5200;
    let cur = 0, t0 = performance.now(), elapsed = 0, paused = RM;
    figs.forEach((_, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Show ' + (figs[i]?.dataset.title ?? 'slide ' + (i + 1)));
      b.innerHTML = '<i></i>';
      b.addEventListener('click', () => go(i));
      bars.appendChild(b);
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
      pp.setAttribute('aria-label', p ? 'Play slideshow' : 'Pause slideshow');
      pp.innerHTML = p ? '<svg viewBox="0 0 12 12"><path d="M3 2l7 4-7 4z" fill="currentColor"/></svg>'
                       : '<svg viewBox="0 0 12 12"><path d="M3 2h2v8H3zM7 2h2v8H7z" fill="currentColor"/></svg>';
    };
    pp.addEventListener('click', () => setPaused(!paused));
    setPaused(paused); go(0); requestAnimationFrame(tick);
  }
}

// custom cursor on case cards
{
  const cursor = byId('cur');
  const media = $$('.case .media');
  if (cursor && fine && !RM) {
    let x = 0, y = 0, cx = 0, cy = 0;
    addEventListener('pointermove', e => { x = e.clientX; y = e.clientY; }, { passive: true });
    const loop = () => {
      cx += (x - cx) * .18; cy += (y - cy) * .18;
      cursor.style.transform = `translate(${cx}px,${cy}px) scale(${cursor.classList.contains('is-active') ? 1 : 0})`;
      requestAnimationFrame(loop);
    };
    loop();
    media.forEach(c => {
      c.addEventListener('pointerenter', () => cursor.classList.add('is-active'));
      c.addEventListener('pointerleave', () => cursor.classList.remove('is-active'));
    });
  } else media.forEach(c => { c.style.cursor = 'pointer'; });
}

// dot field
{
  const d = byId('dots');
  if (d) {
    const io = new IntersectionObserver(e => { if (e[0]?.isIntersecting) { d.classList.add('go'); io.disconnect(); } }, { threshold: .6 });
    io.observe(d);
  }
}

// image swaps
if (!RM) {
  $$('.swap').forEach((w, k) => {
    const im = [...w.children];
    let i = 0;
    setTimeout(() => setInterval(() => {
      im[i]?.removeAttribute('data-on');
      i = (i + 1) % im.length;
      im[i]?.setAttribute('data-on', '');
    }, 2000), k * 1000);
  });
}

// testimonial accordion
{
  const a = byId('acc');
  if (a) {
    const items = $$('.sty', a);
    let timer: ReturnType<typeof setTimeout> | undefined;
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
      if (hoverable) x.addEventListener('mouseenter', () => { clearTimeout(timer); timer = setTimeout(() => set(x), 140); });
    });
  }
}

// count-up stats
{
  const w = byId('cst3');
  if (w && !RM) {
    const nums = $$('.n3', w);
    const io = new IntersectionObserver(e => {
      if (!e[0]?.isIntersecting) return;
      io.disconnect();
      nums.forEach(n => {
        const to = Number(n.dataset.to), pre = n.dataset.pre || '', suf = n.dataset.suf || '', t0 = performance.now(), d = 1600;
        const f = (t: number) => {
          const k = Math.min(1, (t - t0) / d), v = Math.round(to * (1 - Math.pow(1 - k, 4)));
          n.textContent = pre + v + suf;
          if (k < 1) requestAnimationFrame(f);
        };
        requestAnimationFrame(f);
      });
    }, { threshold: .5 });
    io.observe(w);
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
      i.addEventListener('click', e => {
        if (e.target instanceof Element && e.target.closest('a')) return;
        set(i.classList.contains('is-open') ? null : i);
      });
      i.addEventListener('keydown', e => {
        if (e.target !== i) return;
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); set(i.classList.contains('is-open') ? null : i); }
      });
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
    let timer: ReturnType<typeof setTimeout> | undefined;
    const fit = () => { const W = w.clientWidth, g = parseFloat(getComputedStyle(w).columnGap) || 0; w.style.setProperty('--pw', Math.max(300, (W - 2 * g) * 2.3 / 4.3) + 'px'); };
    fit(); addEventListener('resize', fit);
    const set = (x: HTMLElement | null) => cards.forEach(c => c.classList.toggle('is-active', c === x));
    cards.forEach(c => {
      if (fine) c.addEventListener('mouseenter', () => { clearTimeout(timer); timer = setTimeout(() => set(c), 90); });
      c.addEventListener('click', () => set(c));
      c.addEventListener('focus', () => set(c));
    });
    if (fine) w.addEventListener('mouseleave', () => { clearTimeout(timer); timer = setTimeout(() => set(null), 160); });
  }
}
