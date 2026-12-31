/* Articles: marks the section being read in the contents list, and copies the link, a prompt or a file. */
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

// The copy buttons are hidden in the HTML and appear when copying works.
const copied = byId('copied');
if (copied && navigator.clipboard) {
  const onCopy = (button: HTMLButtonElement, text: string, done: (on: boolean) => void) => {
    button.hidden = false;
    let timer = 0;
    button.addEventListener('click', async () => {
      await navigator.clipboard.writeText(text);
      copied.textContent = 'Copied';
      done(true);
      clearTimeout(timer);
      timer = window.setTimeout(() => { done(false); copied.textContent = ''; }, 2000);
    });
  };
  const link = byId<HTMLButtonElement>('copy-link');
  if (link) onCopy(link, link.dataset.url ?? location.href, on => link.classList.toggle('is-copied', on));
  $$<HTMLButtonElement>('.figure-copy').forEach(b =>
    onCopy(b, b.parentElement?.querySelector('pre')?.textContent ?? '', on => { b.textContent = on ? 'Copied' : 'Copy'; }));
}
