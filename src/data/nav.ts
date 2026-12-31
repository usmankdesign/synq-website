// The main navigation, shared by the header and the mobile menu. An item with a page opens that page from everywhere,
// the homepage included; the others are homepage sections.
export const nav: { id: string; label: string; page?: string }[] = [
  { id: 'work', label: 'Work', page: 'projects.html' },
  { id: 'services', label: 'Services', page: 'services.html' },
  { id: 'stories', label: 'Testimonials' },
  { id: 'pricing', label: 'Pricing', page: 'pricing.html' },
  { id: 'how', label: 'Process', page: 'process.html' },
  { id: 'faq', label: 'FAQ', page: 'faq.html' },
  { id: 'contact', label: 'Contact', page: 'contact.html' },
];
export const navHref = (item: { id: string; page?: string }, home: boolean) => item.page ?? (home ? `#${item.id}` : `index.html#${item.id}`);

// The services menu: the three practices with their services. A service with a page of its own opens it, the others open their row on the services page.
import data from './services.json';
export const serviceGroups = data.practices.map(p => ({ id: p.id, name: p.name, items: p.services.map(s => {
  const page = 'more' in s ? s.more?.href : undefined;
  return { id: s.id, name: s.name, line: s.line, icon: `service/${s.icon}`, href: page?.startsWith('services/') ? page : `services.html#${s.id}` };
}) }));
