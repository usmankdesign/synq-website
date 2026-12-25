/* Case study page: "On this page" scroll spy and cover image drift. Shared behaviour lives in src/scripts/site.ts. */
import { $, $$, byId, reducedMotion } from '../lib/dom';

const links = $$<HTMLAnchorElement>('#toc a');
if (links.length) {
  const sections = links.map(a => $(a.getAttribute('href') ?? ''));
  const spy = () => {
    const y = innerHeight * .35;
    let k = 0;
    sections.forEach((s, i) => { if (s && s.getBoundingClientRect().top < y) k = i; });
    links.forEach((a, i) => {
      a.classList.toggle('is-active', i === k);
      if (i === k) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
  };
  addEventListener('scroll', spy, { passive: true });
  spy();

  const cover = byId('covimg');
  const frame = cover?.parentElement;
  if (cover && frame && !reducedMotion()) {
    addEventListener('scroll', () => {
      const r = frame.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      const p = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
      cover.style.transform = `translateY(${p * -4}%)`;
    }, { passive: true });
  }
}
