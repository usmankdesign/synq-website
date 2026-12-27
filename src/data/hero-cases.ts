// The homepage hero slideshow: one slide per published case study.
// The caption sits on the picture's lower left, so choose pictures that are dark there. The first slide is the page's largest
// picture on load, so keep it light (Page.astro preloads it on desktop).
export interface HeroCase {
  title: string;
  sub: string;
  image: string;
  alt: string;
  width: number;
  height: number;
}

export const heroCases: [HeroCase, ...HeroCase[]] = [
  { title: 'Compound', sub: 'Brand and website', image: 'img/compound-billboard.webp', alt: 'Compound billboard on a city building', width: 1356, height: 900 },
  { title: 'AI Penguin', sub: 'Positioning and website', image: 'img/ai-penguin-homepage.webp', alt: 'The AI Penguin homepage on a laptop, with a robotic hand reaching out', width: 2000, height: 1180 },
  { title: 'Workwize', sub: 'Identity and website', image: 'img/workwize-team-mark.webp', alt: 'The Workwize team in branded sweatshirts, with the new Workwize symbol over the photo', width: 1824, height: 1030 },
  { title: 'Aliando', sub: 'Brand identity', image: 'img/aliando-cover.webp', alt: 'The Aliando website on a laptop: Your partner in innovation', width: 2000, height: 1180 },
];
