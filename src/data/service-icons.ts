// The solid icon that stands for each service, wherever a service pill appears.
// One service, one icon: add a new service here before using it in <ServiceTags>.
const ICONS: Record<string, string> = {
  Research: 'search',
  Strategy: 'target', Positioning: 'target',
  Brand: 'pen-nib', Branding: 'pen-nib', Identity: 'pen-nib', 'Brand system': 'pen-nib',
  Guidelines: 'book',
  Website: 'browser', 'Web design': 'browser',
  Webflow: 'layout',
  'Landing pages': 'rocket',
  'Design system': 'components',
  'Product design': 'device',
  'Pitch deck': 'presentation',
  'Investor assets': 'document',
  SEO: 'search',
};
export const serviceIcon = (service: string): string => {
  const icon = ICONS[service];
  if (!icon) throw new Error(`No icon for service: ${service}`);
  return icon;
};
