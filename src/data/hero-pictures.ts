// The two pictures inside the homepage heading. Each one runs through a few cases; it links to the case it shows and its tag names that case.
// First picture: what we make. Second picture: people (Usman, 2026-12-31). The name and line are the ones of src/data/projects.json.
export interface HeadingPicture { case: string; name: string; line: string; image: string; position?: string }

export const headingPictures: Record<'build' | 'all', [HeadingPicture, ...HeadingPicture[]]> = {
  build: [
    { case: 'nexigence', name: 'Nexigence', line: '40% more website traffic', image: 'img/nexigence-laptop.webp' },
    { case: 'compound', name: 'Compound', line: '58% more investors', image: 'img/compound-app.webp' },
    { case: 'aliando', name: 'Aliando', line: 'Launch-ready brand in 90 days', image: 'img/aliando-billboard.webp' },
    { case: 'ai-penguin', name: 'AI Penguin', line: '50% more engagement', image: 'img/ai-penguin-mobile.webp' },
  ],
  all: [
    { case: 'workwize', name: 'Workwize', line: '$13M Series A raised', image: 'img/workwize-team-at-work.webp', position: '50% 20%' },
    { case: 'ai-penguin', name: 'AI Penguin', line: '50% more engagement', image: 'img/ai-penguin-photography.webp', position: '50% 28%' },
    { case: 'aliando', name: 'Aliando', line: 'Launch-ready brand in 90 days', image: 'img/aliando-team-photo.webp', position: '50% 34%' },
  ],
};
