// The homepage hero slideshow: one slide per published case study.
// Don't repeat a picture used further down the homepage. The numbers card covers the slide's lower quarter on desktop:
// `focus` moves the crop up for a picture whose subject starts near its top edge. The first slide is the page's largest
// picture on load, so keep it light (Page.astro preloads it on desktop).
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
  { title: 'Compound', sub: 'Brand and website', image: 'img/compound-cover.webp', alt: 'The Compound investor app on a phone, held in a bright office', width: 1824, height: 1030, focus: 'top' },
  { title: 'AI Penguin', sub: 'Positioning and website', image: 'img/ai-penguin-poster.webp', alt: 'A black AI Penguin street poster: Custom AI Solutions for Businesses', width: 1200, height: 1462 },
  { title: 'Workwize', sub: 'Identity and website', image: 'img/workwize-posters.webp', alt: 'Three Workwize posters in blue, green and white on a concrete wall', width: 2000, height: 1180, focus: 'upper' },
  { title: 'Aliando', sub: 'Brand identity', image: 'img/aliando-building.webp', alt: 'A large Aliando billboard wrapped around a city building', width: 1725, height: 1018, focus: 'top' },
];
