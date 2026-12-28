// The homepage hero slideshow: one slide per case in "Selected work", in the same order.
// Don't repeat a picture used further down the homepage. The numbers card covers the slide's lower quarter on desktop:
// `focus` moves the crop up for a picture whose subject starts near its top edge. The first slide is the page's largest
// picture on load (Page.astro preloads it on desktop). Use landscape pictures at least 2000px wide: the slide is up to
// 1424px wide, so a portrait or small one looks soft on Retina screens.
export interface HeroCase {
  title: string;
  sub: string;
  image: string;
  alt: string;
  width: number;
  height: number;
  focus?: 'top' | 'upper';
}

export const heroCases: [HeroCase, ...HeroCase[]] = [
  { title: 'Workwize', sub: 'Identity and website', image: 'img/workwize-posters.webp', alt: 'Three Workwize posters in blue, green and white on a concrete wall', width: 2070, height: 1221, focus: 'upper' },
  { title: 'AI Penguin', sub: 'Positioning and website', image: 'img/ai-penguin-homepage.webp', alt: 'The AI Penguin homepage on a laptop: Harness AI to Optimize Decision-Making', width: 2760, height: 1628, focus: 'top' },
  { title: 'Aliando', sub: 'Brand identity', image: 'img/aliando-cover.webp', alt: 'The Aliando website on a laptop: Your Partner in Innovation', width: 2760, height: 1628, focus: 'upper' },
];
