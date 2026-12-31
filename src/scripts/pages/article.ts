/* Articles: marks the section being read in the contents list. */
import { $$, byId } from '../lib/dom';

const links = $$<HTMLAnchorElement>('#contents a');
const heads = links.map(a => byId(a.hash.slice(1)));
let queued = false;
const mark = () => {
  queued = false;
  const line = innerHeight * .3;
  const atEnd = innerHeight + scrollY >= document.documentElement.scrollHeight - 2;
  let now = -1;
  heads.forEach((h, i) => { if (h && h.getBoundingClientRect().top < line) now = i; });
  if (atEnd) now = links.length - 1;
  links.forEach((a, i) => i === now ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
};
addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(mark); } }, { passive: true });
mark();
