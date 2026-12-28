/** Count the figures in `root` ([data-to], with data-pre and data-suf) up from zero, once, when `root` comes into view. */
export function countUp(root: HTMLElement, onStart?: () => void): void {
  if (matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  const nums = [...root.querySelectorAll<HTMLElement>('[data-to]')];
  const io = new IntersectionObserver(entries => {
    if (!entries[0]?.isIntersecting) return;
    io.disconnect();
    onStart?.();
    const start = performance.now(), duration = 1600;
    const frame = (now: number) => {
      const k = Math.min(1, Math.max(0, (now - start) / duration)), eased = 1 - Math.pow(1 - k, 4);
      nums.forEach(n => { n.textContent = (n.dataset.pre ?? '') + Math.round(Number(n.dataset.to) * eased) + (n.dataset.suf ?? ''); });
      if (k < 1) requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }, { threshold: .5 });
  io.observe(root);
}
