// The homepage's six services, in their own words: what each one is for, what it covers and what you get.
// The Services page has the full list with more detail (src/data/services.json); keep the two in agreement.
// Ids keep the homepage's own #svc-* links (top bar, older links) working. Images: three from our case studies per
// service, the first one large.
interface HomeService { id: string; name: string; summary: string; tags: string[]; deliverables: string[]; images: string[]; cta: string }

export const homeServices: HomeService[] = [
  {
    id: 'svc-engineering', name: 'Custom development', cta: 'Plan your build',
    summary: 'Websites and web apps in Astro and Next.js, built in a repository you own. Your team can keep working on the code with Claude or any other AI tool.',
    tags: ['Astro', 'Next.js', 'Headless CMS', 'AI workflows'],
    deliverables: ['Websites and web apps', 'Code in your own repository', 'A headless CMS your editors can use', 'AI workflows and integrations', 'Speed, SEO and accessibility', 'Testing before every release'],
    images: ['img/workwize-laptop.webp', 'img/workwize-web-guidelines.webp', 'img/ai-penguin-spec.webp'],
  },
  {
    id: 'svc-brand', name: 'Brand identity', cta: 'Plan your brand project',
    summary: 'The positioning, logo and guidelines to settle before a website or product gets designed, so everything after it looks and sounds like one company.',
    tags: ['Positioning', 'Naming', 'Identity', 'Guidelines'],
    deliverables: ['Positioning and naming', 'Logo and visual identity', 'Brand guidelines', 'Pitch decks', 'Templates your team can edit', 'Social and launch assets'],
    images: ['img/aliando-business-cards.webp', 'img/ai-penguin-bus-stop.webp', 'img/workwize-t-shirt.webp'],
  },
  {
    id: 'svc-websites', name: 'Websites', cta: 'Plan your website',
    summary: 'Marketing sites, landing pages and campaign pages, designed and built by the same people. What goes live is what you approved.',
    tags: ['Framer', 'Webflow', 'Astro', 'Next.js'],
    deliverables: ['Marketing sites', 'Landing and campaign pages', 'Page structure built for search', 'A CMS your team can update', 'Layouts for every screen size', 'Design and build in one team'],
    images: ['img/ai-penguin-mobile.webp', 'img/workwize-tablet.webp', 'img/aliando-cover.webp'],
  },
  {
    id: 'svc-product', name: 'Product design', cta: 'Plan your product work',
    summary: 'UI and UX for first versions and growing products, from user flows to final screens, specified so developers can build them without guessing.',
    tags: ['UI and UX', 'MVPs', 'Design systems'],
    deliverables: ['User flows and wireframes', 'MVP and clickable prototypes', 'Responsive product UI', 'Design systems in Figma and code', 'Usability testing', 'Specs ready for development'],
    images: ['img/compound-app.webp', 'img/workwize-ui.webp', 'img/workwize-app-listing.webp'],
  },
  {
    id: 'svc-motion', name: 'Motion and video', cta: 'Plan your motion work',
    summary: 'Launch films, product demos and interface motion that show what your product does in seconds, on your site, in ads and on social.',
    tags: ['Launch videos', 'Product demos', '3D'],
    deliverables: ['Launch and explainer videos', 'Product demos', '3D renders', 'Interface animation', 'Social and ad creative', 'Reduced-motion versions'],
    images: ['img/aliando-story.webp', 'img/workwize-ui-scenes.webp', 'img/ai-penguin-stories.webp'],
  },
  {
    id: 'svc-migrations', name: 'Website migrations', cta: 'Plan your migration',
    summary: 'Move from WordPress or another platform to Framer, Webflow, Astro or Next.js and protect the search traffic you have earned.',
    tags: ['WordPress', 'Redirects', 'SEO'],
    deliverables: ['Inventory of every URL', 'Every URL kept or redirected', 'Content, images and CMS moved', 'Metadata and structured data kept', 'SEO check on every page', 'Monitoring after launch'],
    images: ['img/workwize-pages.webp', 'img/workwize-blog.webp', 'img/workwize-pricing.webp'],
  },
];
