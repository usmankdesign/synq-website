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
