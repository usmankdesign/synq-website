import { $, $$, byId, reducedMotion } from './lib/dom';
/* Synq site runtime — shared behaviour for every page.
 * Modules run only when their markup is present, so every page can load this file.
 *   header      sticky header: .sc after 8px, hides on scroll down past 400px
 *   mobileNav   .mb toggles #mnav, closes on link click and Escape
 *   reveal      .rv, .cv and .code elements get .in once 15% is in view (8% above the fold edge)
 *   nav         #nav hover indicator; scroll spy when #nav has data-spy
 *   ctaParallax #ctaimg drifts with scroll inside the CTA section
 *   accordion   .accordion items open and close from their .accordion-trigger
 *   services    .service rows in a .service-list: one open at a time; #id links and deep links open their row
 *   clocks      .loc cards show local time and Online/Offline from data-tz/from/to
 */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hdr = byId('hdr');
  const mn = byId('mnav');

  // header
  if (hdr) {
    let ly = 0;
    addEventListener('scroll', () => {
      const y = scrollY;
      hdr.classList.toggle('is-scrolled', y > 8);
      hdr.classList.toggle('is-hidden', y > ly && y > 400 && (!mn || mn.hidden === true));
      ly = y;
    }, { passive: true });
  }

  // mobile nav
  const mb = $('.menu-button');
  if (mb && mn) {
    const close = () => { mn.hidden = true; mb.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; };
    mb.addEventListener('click', () => {
      mn.style.top = Math.max(0, hdr ? hdr.getBoundingClientRect().bottom : 0) + 'px';
      const open = mn.hidden;
      mn.hidden = !open;
      mb.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    });
    $$('a', mn).forEach(a => a.addEventListener('click', close));
    addEventListener('keydown', e => { if (e.key === 'Escape' && !mn.hidden) close(); });
  }

  // reveal
  const els = $$('.reveal,.reveal-clip,.code');
  if ('IntersectionObserver' in window && !RM) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); } }), { threshold: .15, rootMargin: '0px 0px -8% 0px' });
    els.forEach(el => io.observe(el));
  } else els.forEach(e => e.classList.add('is-visible'));

  // nav indicator + optional scroll spy
  const n = byId('nav');
  if (n) {
    const ind = $('.site-nav-indicator', n), as = $$('a', n);
    let cur: HTMLElement | null = null;
    const mv = (a: HTMLElement | null) => {
      if (!ind) return;
      if (!a) { n.classList.remove('is-hovered'); return; }
      const r = a.getBoundingClientRect(), nr = n.getBoundingClientRect();
      ind.style.width = r.width + 'px';
      ind.style.transform = `translateX(${r.left - nr.left}px)`;
      n.classList.add('is-hovered');
    };
    as.forEach(a => a.addEventListener('mouseenter', () => mv(a)));
    n.addEventListener('mouseleave', () => mv(cur));
    if (n.hasAttribute('data-spy')) {
      const secs = as.map(a => byId(a.dataset.s ?? '')).filter((x): x is HTMLElement => x !== null);
      const spy = () => {
        const y = innerHeight * .35; let act: string | null = null;
        secs.forEach(sec => { const r = sec.getBoundingClientRect(); if (r.top <= y && r.bottom > y) act = sec.id; });
        const a: HTMLElement | null = act ? $(`a[data-s="${act}"]`, n) : null;
        if (a !== cur) { as.forEach(x => x.classList.toggle('is-active', x === a)); cur = a; if (!n.matches(':hover')) mv(cur); }
      };
      addEventListener('scroll', spy, { passive: true });
      addEventListener('resize', () => mv(cur));
      spy();
    }
  }

  // CTA parallax
  const ci = byId('ctaimg');
  if (ci && !RM) {
    addEventListener('scroll', () => {
      const box = ci.parentElement;
      if (!box) return;
      const r = box.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      const p = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
      ci.style.transform = `translateY(${p * -6}%)`;
    }, { passive: true });
  }

  // accordion
  $$('.accordion').forEach(item => {
    const b = $('.accordion-trigger', item);
    if (!b) return;
    b.addEventListener('click', () => { const o = item.classList.toggle('is-open'); b.setAttribute('aria-expanded', String(o)); });
  });

  // service rows: collapse once ready (without scripts all rows stay open), one open per list, closed panels inert
  const serviceLists = $$('.service-list');
  if (serviceLists.length) {
    const setRow = (row: HTMLElement, open: boolean) => {
      row.classList.toggle('is-open', open);
      $('.service-trigger', row)?.setAttribute('aria-expanded', String(open));
      const panel = $('.service-panel', row);
      if (panel) panel.inert = !open;
    };
    serviceLists.forEach(list => {
      const rows = $$('.service', list);
      rows.forEach(row => {
        setRow(row, false);
        $('.service-trigger', row)?.addEventListener('click', () => {
          const open = !row.classList.contains('is-open');
          rows.forEach(other => { if (other !== row) setRow(other, false); });
          setRow(row, open);
        });
      });
      list.classList.add('is-ready');
    });
    const openFromHash = (scroll: boolean) => {
      const id = decodeURIComponent(location.hash.slice(1));
      const row = id ? document.getElementById(id) : null;
      const list = row?.closest<HTMLElement>('.service-list');
      if (!row || !list || !row.classList.contains('service')) return;
      $$('.service', list).forEach(other => setRow(other, other === row));
      if (scroll) setTimeout(() => row.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' }), 50);
    };
    addEventListener('hashchange', () => openFromHash(true));
    // a link to the row already in the address bar does not fire hashchange
    document.addEventListener('click', e => {
      const a = (e.target as Element | null)?.closest<HTMLAnchorElement>('a[href^="#"]');
      if (a && a.getAttribute('href') === location.hash) openFromHash(true);
    });
    if (location.hash) openFromHash(true);
  }

  // location clocks
  const L = $$('.location-card');
  if (L.length) {
    const up = () => L.forEach(l => {
      const tz = l.dataset.tz, d = new Date();
      const t = new Intl.DateTimeFormat('en-US', { timeZone: tz, hour: 'numeric', minute: '2-digit', hour12: true }).formatToParts(d);
      const h = +new Intl.DateTimeFormat('en-US', { timeZone: tz, hour: 'numeric', hour12: false }).format(d) % 24;
      const part = (k: Intl.DateTimeFormatPartTypes) => t.find(x => x.type === k)?.value ?? '';
      const time = $('.location-card-time', l), status = $('.location-card-status em', l);
      if (time) time.innerHTML = part('hour') + ':' + part('minute') + '<small>' + part('dayPeriod') + '</small>';
      const on = h >= Number(l.dataset.from) && h < Number(l.dataset.to);
      l.classList.toggle('is-active', on);
      if (status) status.textContent = on ? 'Online' : 'Offline';
    });
    up(); setInterval(up, 20000);
  }
})();
