import { $, $$, byId, reducedMotion } from './lib/dom';
import { start as analytics } from './lib/analytics';
/* Synq site runtime — shared behaviour for every page.
 * Modules run only when their markup is present, so every page can load this file.
 *   header      sticky header: .sc after 8px, hides on scroll down past 400px
 *   mobileNav   .mb toggles #mnav, closes on link click and Escape
 *   reveal      .rv, .cv and .code elements get .in once 15% is in view (8% above the fold edge)
 *   nav         #nav hover indicator; scroll spy when #nav has data-spy
 *   menus       .has-menu (Services, Work) opens its panel on hover or with .nav-menu-button
 *   ctaParallax #ctaimg drifts with scroll inside the CTA section
 *   accordion   .accordion items open and close from their .accordion-trigger
 *   services    .service-showcase: one open row (first by default), the stage follows it; #id links open their row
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
    const ind = $('.site-nav-indicator', n), as = $$(':scope>li>a', n);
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
      // only links to sections of this page follow the scroll; the others open their own page
      const secs = as.filter(a => a.getAttribute('href')?.startsWith('#')).map(a => byId(a.dataset.s ?? '')).filter((x): x is HTMLElement => x !== null);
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

  // work and services menus: a panel opens under the pointer or with its button; Escape, a click outside and leaving with Tab close it
  $$('.has-menu').forEach(item => {
    const toggle = $('.nav-menu-button', item)!;
    let wait = 0;
    const set = (open: boolean, delay = 0) => {
      clearTimeout(wait);
      wait = window.setTimeout(() => toggle.setAttribute('aria-expanded', String(item.classList.toggle('is-open', open))), delay);
    };
    (['pointerenter', 'pointerleave'] as const).forEach((type, i) => item.addEventListener(type, e => { if (e.pointerType === 'mouse') set(!i, 120); }));
    toggle.addEventListener('click', () => set(!item.classList.contains('is-open')));
    // a click or the focus somewhere else, or Escape
    ['pointerdown', 'focusin', 'keydown'].forEach(type => document.addEventListener(type, e => {
      const key = (e as KeyboardEvent).key;
      if (key === 'Escape' && $('.nav-menu :focus', item)) toggle.focus();
      if (key ? key === 'Escape' : !item.contains(e.target as Node)) set(false);
    }));
  });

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
  // closed panels are inert (skipped by keyboard and screen readers, still in the page for search); #id links open their item
  const accordions = $$('.accordion');
  const setAccordion = (item: HTMLElement, open: boolean) => {
    item.classList.toggle('is-open', open);
    $('.accordion-trigger', item)?.setAttribute('aria-expanded', String(open));
    const panel = $('.accordion-panel', item);
    if (panel) panel.inert = !open;
  };
  accordions.forEach(item => {
    const b = $('.accordion-trigger', item);
    if (!b) return;
    setAccordion(item, item.classList.contains('is-open'));
    b.addEventListener('click', () => setAccordion(item, !item.classList.contains('is-open')));
  });
  const openAccordionFromHash = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    const item = id ? document.getElementById(id) : null;
    if (!item || !item.classList.contains('accordion')) return;
    setAccordion(item, true);
    setTimeout(() => item.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' }), 50);
  };
  if (accordions.length) {
    addEventListener('hashchange', openAccordionFromHash);
    if (location.hash) openAccordionFromHash();
  }

  // service showcases: collapse once ready (without scripts every row stays open), one open row per showcase,
  // the first open by default; the stage shows the open row's image; #id links open their row
  const showcases = $$('.service-showcase');
  if (showcases.length) {
    const setRow = (row: HTMLElement, open: boolean) => {
      row.classList.toggle('is-open', open);
      $('.service-trigger', row)?.setAttribute('aria-expanded', String(open));
      const panel = $('.service-panel', row);
      if (panel) panel.inert = !open;
    };
    const show = (showcase: HTMLElement, row: HTMLElement) => {
      $$('.service', showcase).forEach(other => setRow(other, other === row));
      $$('.service-stage-item', showcase).forEach(f => f.classList.toggle('is-active', f.dataset.index === row.dataset.index));
    };
    const instantly = (showcase: HTMLElement, change: () => void) => {
      const els = $$('.service-panel, .service-body', showcase);
      els.forEach(el => { el.style.transition = 'none'; });
      change();
      void showcase.offsetHeight;
      requestAnimationFrame(() => els.forEach(el => { el.style.transition = ''; }));
    };
    const target = () => { const id = decodeURIComponent(location.hash.slice(1)); const el = id ? document.getElementById(id) : null; return el?.classList.contains('service') ? el : null; };
    showcases.forEach(showcase => {
      const rows = $$('.service', showcase);
      const hashed = target();
      const first = hashed && showcase.contains(hashed) ? hashed : rows[0];
      rows.forEach(row => {
        setRow(row, row === first);
        $('.service-trigger', row)?.addEventListener('click', () => {
          if (row.classList.contains('is-open')) setRow(row, false); else show(showcase, row);
        });
      });
      if (first) show(showcase, first);
      // collapse instantly on load; only opening and closing by click animates
      instantly(showcase, () => showcase.classList.add('is-ready'));
    });
    const openFromHash = (smooth = true) => {
      const row = target();
      const showcase = row?.closest<HTMLElement>('.service-showcase');
      if (!row || !showcase) return;
      // a link opens its row instantly, so the page does not move under the scroll
      instantly(showcase, () => show(showcase, row));
      row.scrollIntoView({ behavior: smooth && !reducedMotion() ? 'smooth' : 'auto', block: 'start' });
    };
    addEventListener('hashchange', () => openFromHash());
    // a link to the row already in the address bar does not fire hashchange
    document.addEventListener('click', e => {
      const a = (e.target as Element | null)?.closest<HTMLAnchorElement>('a[href^="#"]');
      if (a && a.getAttribute('href') === location.hash) openFromHash();
    });
    if (target()) openFromHash(false);
  }

  // location clocks
  const L = $$('.location-card');
  if (L.length) {
    const up = () => L.forEach(l => {
      const at = (parts: Intl.DateTimeFormatOptions) => new Date().toLocaleTimeString('en-US', { timeZone: l.dataset.tz, hour: 'numeric', ...parts });
      const h = parseInt(at({ hour12: false })) % 24, [clock, half] = at({ minute: '2-digit' }).split(/\s/);
      const time = $('.location-card-time', l), status = $('.location-card-status em', l);
      if (time) time.innerHTML = `${clock}<small>${half}</small>`;
      const on = h >= Number(l.dataset.from) && h < Number(l.dataset.to);
      l.classList.toggle('is-active', on);
      if (status) status.textContent = on ? 'Online' : 'Offline';
    });
    up(); setInterval(up, 20000);
  }
})();

// Google Analytics (lib/analytics.ts), after the page has loaded; only on the live site, so previews and tests are never counted
if (location.hostname === 'synq.design') addEventListener('load', () => void analytics());
