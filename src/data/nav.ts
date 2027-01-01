// The main navigation, shared by the header and the mobile menu. An item with a page opens that page from everywhere,
// the homepage included; one without a page is a homepage section.
export const nav: { id: string; label: string; page?: string }[] = [
  { id: 'services', label: 'Services', page: 'services.html' },
  { id: 'pricing', label: 'Pricing', page: 'pricing.html' },
  { id: 'work', label: 'Our work', page: 'projects.html' },
  { id: 'about', label: 'Company', page: 'about.html' },
  { id: 'stories', label: 'Testimonials', page: 'reviews.html' },
  { id: 'faq', label: 'FAQs', page: 'faq.html' },
  { id: 'contact', label: 'Contact', page: 'contact.html' },
];
export const navHref = (item: { id: string; page?: string }, home: boolean) => item.page ?? (home ? `#${item.id}` : `index.html#${item.id}`);

// The services menu: the three practices with their services. A service with a page of its own opens it, the others open their row on the services page.
import data from './services.json';
const logos: Record<string, string> = { 'framer-development': 'framer', 'webflow-development': 'webflow', 'astro-development': 'astro', 'nextjs-development': 'nextjs' };   // these show the platform's own logo
export const serviceGroups = data.practices.map(p => ({ id: p.id, name: p.name, items: p.services.map(s => {
  const page = 'more' in s ? s.more?.href : undefined;
  return { id: s.id, name: 'menu' in s ? s.menu : s.name, badge: 'badge' in s ? s.badge : undefined, line: s.line, icon: logos[s.id] ? `platform/${logos[s.id]}` : `service/${s.icon}`, href: page && /^(services\/|migrations\.html)/.test(page) ? page : `services.html#${s.id}` };
}) }));

// The row of links under the services
export const serviceMore = [
  { label: 'All services', href: 'services.html', icon: 'service/layout-dashboard' },
  { label: 'Pricing', href: 'pricing.html', icon: 'service/tag' },
  { label: 'Our process', href: 'process.html', icon: 'service/path' },
  { label: 'Client reviews', href: 'reviews.html', icon: 'service/chat' },
] as const;

// The work menu: pages about our work, the case studies with their result, and one featured case (its picture and title). Coming-soon projects stay out.
import projects from './projects.json';
export const workPages = [
  { name: 'All projects', line: 'Brands, products and websites', icon: 'service/layout-dashboard', href: 'projects.html' },
  { name: 'Client reviews', line: 'In their own words', icon: 'service/chat', href: 'reviews.html' },
  { name: 'Our process', line: 'From first call to launch', icon: 'service/path', href: 'process.html' },
  { name: 'About Synq', line: 'The team behind the work', icon: 'service/users', href: 'about.html' },
] as const;
const cases = projects.flatMap(p => p.href && p.line ? [{ name: p.name, line: p.line, title: p.title, image: p.image, href: p.href }] : []);
const order = ['Workwize', 'AI Penguin', 'Aliando'];   // the homepage's order, then the others
cases.sort((a, b) => (order.indexOf(a.name) + 1 || 9) - (order.indexOf(b.name) + 1 || 9));
export const [workFeatured, ...workCases] = cases;
