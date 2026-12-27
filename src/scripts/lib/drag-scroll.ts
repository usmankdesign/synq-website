/** Drag a sideways scroller with the mouse, with a short glide on release. Touch, trackpads and arrow keys already
 *  scroll it natively, so only mouse pointers are handled. Nothing moves until someone moves it. */
import { reducedMotion } from './dom';

const THRESHOLD = 4;      // px before a press counts as a drag, so clicks still work
const MAX_SPEED = 2.5;    // px per ms, so a hard flick doesn't cross the whole row
const FRICTION = .94;     // speed kept per 60Hz frame while gliding

export function dragScroll(el: HTMLElement): void {
  let pressed = false, dragging = false, startX = 0, startLeft = 0, lastX = 0, lastT = 0, speed = 0, frame = 0;
  const sync = (): void => { el.classList.toggle('is-draggable', el.scrollWidth > el.clientWidth + 1); };
  new ResizeObserver(sync).observe(el);
  sync();

  el.addEventListener('pointerdown', e => {
    cancelAnimationFrame(frame);
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    pressed = true; dragging = false; startX = lastX = e.clientX; startLeft = el.scrollLeft; lastT = e.timeStamp; speed = 0;
  });
  el.addEventListener('pointermove', e => {
    if (!pressed) return;
    if (!dragging) {
      if (Math.abs(e.clientX - startX) < THRESHOLD) return;
      dragging = true; el.setPointerCapture(e.pointerId); el.classList.add('is-dragging');
    }
    el.scrollLeft = startLeft - (e.clientX - startX);
    const dt = e.timeStamp - lastT;
    if (dt > 0) { speed = .7 * (lastX - e.clientX) / dt + .3 * speed; lastX = e.clientX; lastT = e.timeStamp; }
  });
  const release = (e: PointerEvent): void => {
    if (!pressed) return;
    pressed = false;
    if (!dragging) return;
    dragging = false; el.classList.remove('is-dragging');
    if (reducedMotion() || e.timeStamp - lastT > 80) return;      // held still before letting go: no glide
    let v = Math.max(-MAX_SPEED, Math.min(MAX_SPEED, speed)), t = performance.now(), left = el.scrollLeft;
    const glide = (now: number): void => {
      const dt = Math.min(now - t, 40); t = now;
      left += v * dt; el.scrollLeft = left; v *= FRICTION ** (dt / 16.7);
      if (Math.abs(v) > .02) frame = requestAnimationFrame(glide);
    };
    frame = requestAnimationFrame(glide);
  };
  el.addEventListener('pointerup', release);
  el.addEventListener('pointercancel', release);
  el.addEventListener('wheel', () => cancelAnimationFrame(frame), { passive: true });
}
