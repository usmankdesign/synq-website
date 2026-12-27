// The homepage's six services: a selection from src/data/services.json, so the homepage and the Services page say the
// same thing. Ids keep the homepage's own #svc-* links (top bar, older links) working. Images: three from our case
// studies per service, the first one large.
import data from './services.json';

const PICKS = [
  { id: 'svc-engineering', service: 'custom-development', images: ['img/workwize-laptop.webp', 'img/workwize-web-guidelines.webp', 'img/ai-penguin-spec.webp'] },
  { id: 'svc-brand', service: 'brand-identity', images: ['img/aliando-business-cards.webp', 'img/ai-penguin-bus-stop.webp', 'img/workwize-t-shirt.webp'] },
  { id: 'svc-websites', service: 'website-design', name: 'Websites', images: ['img/ai-penguin-mobile.webp', 'img/workwize-tablet.webp', 'img/aliando-cover.webp'] },
  { id: 'svc-product', service: 'product-design', images: ['img/compound-app.webp', 'img/workwize-ui.webp', 'img/workwize-app-listing.webp'] },
  { id: 'svc-motion', service: 'motion-design', name: 'Motion and video', images: ['img/aliando-story.webp', 'img/workwize-ui-scenes.webp', 'img/ai-penguin-stories.webp'] },
  { id: 'svc-migrations', service: 'website-migrations', images: ['img/workwize-pages.webp', 'img/workwize-blog.webp', 'img/workwize-pricing.webp'] },
];

export function homeServices() {
  const all = data.practices.flatMap(p => p.services);
  return PICKS.map(({ id, service, name, images }) => {
    const s = all.find(x => x.id === service);
    if (!s) throw new Error(`Unknown service: ${service}`);
    return { id, name: name ?? s.name, summary: s.summary, tags: s.tags, deliverables: s.deliverables, images, cta: s.cta };
  });
}
