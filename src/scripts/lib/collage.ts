import { $$ } from './dom';
import { ambient } from './ambient';

const BEAT = 2.4;          // seconds a picture shows, as --collage-beat
const AHEAD = 1.4;         // seconds to load a picture before its turn

/** Collage: the later pictures of a tile stay hidden, so they load only while the collage plays, each just before its turn. */
export function collage(root: HTMLElement): void {
  const tiles = $$('[data-count]', root).map(t => $$<HTMLImageElement>('img', t));
  let turn = 1;
  ambient(root, seconds => {
    if (seconds < turn * BEAT - AHEAD || !tiles.some(t => t[turn])) return;
    tiles.forEach(([first, ...rest]) => {
      const img = rest[turn - 1];
      if (!img || !first) return;
      img.hidden = false;
      // a picture that appears starts its animation now: put it on the clock of the first one
      const clock = first.getAnimations()[0]?.currentTime;
      img.getAnimations().forEach(a => { if (clock != null) a.currentTime = clock; });
    });
    turn++;
  });
}
