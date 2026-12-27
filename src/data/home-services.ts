// The homepage's six services: a selection from src/data/services.json, so the homepage and the Services page say the
// same thing. Ids keep the homepage's own #svc-* links (top bar, older links) working; `page` is the row on /services.
import data from './services.json';

const PICKS = [
  { id: 'svc-engineering', page: 'custom-development', link: 'Explore custom development', image: 'img/workwize-laptop.webp' },
  { id: 'svc-brand', page: 'brand-identity', link: 'Explore brand identity', image: 'img/aliando-business-cards.webp' },
  { id: 'svc-websites', page: 'website-design', name: 'Websites', link: 'Explore website design', image: 'img/ai-penguin-homepage.webp' },
  { id: 'svc-product', page: 'product-design', link: 'Explore product design', image: 'img/compound-app.webp' },
  { id: 'svc-motion', page: 'motion-design', name: 'Motion and video', link: 'Explore motion design', image: 'img/workwize-ui-scenes.webp' },
  { id: 'svc-migrations', page: 'website-migrations', link: 'Explore website migrations', image: 'img/workwize-pages.webp' },
];

export function homeServices() {
  const all = data.practices.flatMap(p => p.services);
  return PICKS.map(({ id, page, name, link, image }) => {
    const s = all.find(x => x.id === page);
    if (!s) throw new Error(`Unknown service: ${page}`);
    return { id, name: name ?? s.name, summary: s.summary, deliverables: s.deliverables, images: [image], cta: link, href: `services.html#${page}` };
  });
}
