/* Synq site runtime — shared behaviour for every page.
 * Modules run only when their markup is present, so every page can load this file.
 *   header      sticky header: .sc after 8px, hides on scroll down past 400px
 *   mobileNav   .mb toggles #mnav, closes on link click and Escape
 *   reveal      .rv, .cv and .code elements get .in once 15% is in view (8% above the fold edge)
 *   nav         #nav hover indicator; scroll spy when #nav has data-spy
 *   ctaParallax #ctaimg drifts with scroll inside the CTA section
 *   accordion   .accordion items open and close from their .accordion-trigger
 *   clocks      .loc cards show local time and Online/Offline from data-tz/from/to
 */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hdr = document.getElementById('hdr');
  const mn = document.getElementById('mnav');

  // header
  if (hdr) {
    let ly = 0;
    addEventListener('scroll', () => {
      const y = scrollY;
      hdr.classList.toggle('is-scrolled', y > 8);
      hdr.classList.toggle('is-hidden', y > ly && y > 400 && (!mn || mn.hidden));
      ly = y;
    }, { passive: true });
  }

  // mobile nav
  const mb = document.querySelector('.menu-button');
  if (mb && mn) {
    const close = () => { mn.hidden = true; mb.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; };
    mb.addEventListener('click', () => {
      mn.style.top = Math.max(0, hdr ? hdr.getBoundingClientRect().bottom : 0) + 'px';
      const open = mn.hidden;
      mn.hidden = !open;
      mb.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    });
    mn.querySelectorAll('a').forEach(a => a.addEventListener('click', close));
    addEventListener('keydown', e => { if (e.key === 'Escape' && !mn.hidden) close(); });
  }

  // reveal
  const els = document.querySelectorAll('.reveal,.reveal-clip,.code');
  if ('IntersectionObserver' in window && !RM) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); } }), { threshold: .15, rootMargin: '0px 0px -8% 0px' });
    els.forEach(el => io.observe(el));
  } else els.forEach(e => e.classList.add('is-visible'));

  // nav indicator + optional scroll spy
  const n = document.getElementById('nav');
  if (n) {
    const ind = n.querySelector('.site-nav-indicator'), as = [...n.querySelectorAll('a')];
    let cur = null;
    const mv = a => {
      if (!a) { n.classList.remove('is-hovered'); return; }
      const r = a.getBoundingClientRect(), nr = n.getBoundingClientRect();
      ind.style.width = r.width + 'px';
      ind.style.transform = `translateX(${r.left - nr.left}px)`;
      n.classList.add('is-hovered');
    };
    as.forEach(a => a.addEventListener('mouseenter', () => mv(a)));
    n.addEventListener('mouseleave', () => mv(cur));
    if (n.hasAttribute('data-spy')) {
      const secs = as.map(a => document.getElementById(a.dataset.s)).filter(Boolean);
      const spy = () => {
        const y = innerHeight * .35; let act = null;
        secs.forEach(sec => { const r = sec.getBoundingClientRect(); if (r.top <= y && r.bottom > y) act = sec.id; });
        const a = act ? n.querySelector(`a[data-s="${act}"]`) : null;
        if (a !== cur) { as.forEach(x => x.classList.toggle('is-active', x === a)); cur = a; if (!n.matches(':hover')) mv(cur); }
      };
      addEventListener('scroll', spy, { passive: true });
      addEventListener('resize', () => mv(cur));
      spy();
    }
  }

  // CTA parallax
  const ci = document.getElementById('ctaimg');
  if (ci && !RM) {
    addEventListener('scroll', () => {
      const r = ci.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      const p = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
      ci.style.transform = `translateY(${p * -6}%)`;
    }, { passive: true });
  }

  // accordion
  document.querySelectorAll('.accordion').forEach(item => {
    const b = item.querySelector('.accordion-trigger');
    if (!b) return;
    b.addEventListener('click', () => { const o = item.classList.toggle('is-open'); b.setAttribute('aria-expanded', String(o)); });
  });

  // location clocks
  const L = [...document.querySelectorAll('.location-card')];
  if (L.length) {
    const up = () => L.forEach(l => {
      const tz = l.dataset.tz, d = new Date();
      const t = new Intl.DateTimeFormat('en-US', { timeZone: tz, hour: 'numeric', minute: '2-digit', hour12: true }).formatToParts(d);
      const h = +new Intl.DateTimeFormat('en-US', { timeZone: tz, hour: 'numeric', hour12: false }).format(d) % 24;
      const hh = t.find(x => x.type === 'hour').value, mm = t.find(x => x.type === 'minute').value, ap = t.find(x => x.type === 'dayPeriod').value;
      l.querySelector('.location-card-time').innerHTML = hh + ':' + mm + '<small>' + ap + '</small>';
      const on = h >= +l.dataset.from && h < +l.dataset.to;
      l.classList.toggle('is-active', on);
      l.querySelector('.location-card-status em').textContent = on ? 'Online' : 'Offline';
    });
    up(); setInterval(up, 20000);
  }
})();
