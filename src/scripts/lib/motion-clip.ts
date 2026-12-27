import { $, reducedMotion } from './dom';
/** Plays a MotionClip while it is on screen and pauses it elsewhere. The button's choice wins over both. */
export const motionClip = (root: HTMLElement): void => {
  const video = $<HTMLVideoElement>('video', root), button = $<HTMLButtonElement>('button', root);
  if (!video || !button) return;
  let wanted = !reducedMotion(), onScreen = false;
  const visible = () => onScreen && getComputedStyle(root).visibility !== 'hidden';
  const sync = () => {
    if (wanted && visible()) video.play().catch(() => { wanted = false; });   // autoplay refused: the still and the play button stay
    else video.pause();
  };
  const show = () => {
    root.classList.toggle('is-playing', !video.paused);
    button.setAttribute('aria-label', `${video.paused ? 'Play' : 'Pause'} ${button.dataset.label ?? ''}`);
  };
  video.addEventListener('playing', () => { root.classList.add('has-started'); show(); });
  video.addEventListener('pause', show);
  button.addEventListener('click', () => { wanted = video.paused; sync(); });
  new IntersectionObserver(es => { onScreen = es[es.length - 1]?.isIntersecting ?? false; sync(); }, { threshold: .25 }).observe(root);
  const item = root.closest('.service-stage-item');
  item?.addEventListener('transitionend', sync);   // the stage hides the clip when another service opens
  show();
  button.hidden = false;
};
