/* Platform names with their logo in front, for text on /tools/migration-planner (Usman, 2027-01-02: the logo stands wherever a platform is named).
 * The logos are in the page once, as symbols in <PlatformSymbols>; here they are only referred to, so the script stays small. */
const IDS: Record<string, string> = { 'Next.js': 'nextjs', 'Google Tag Manager': 'tag-manager', 'Tag Manager': 'tag-manager', 'Google Analytics': 'analytics', 'Google Ads': 'google-ads', 'LinkedIn Insight': 'linkedin', 'Meta Pixel': 'meta', 'TikTok Pixel': 'tiktok', 'Contact Form 7': 'wordpress' };
const NAMED = /\b(?:WordPress|Webflow|Framer|Wix|Squarespace|Shopify|HubSpot|Ghost|Drupal|Astro|Hotjar|Intercom|Calendly|Typeform|PostHog|Next\.js|(?:Google )?Tag Manager|Google A(?:nalytics|ds)|LinkedIn Insight|Meta Pixel|TikTok Pixel|Contact Form 7)\b/g;
export const logoOf = (name: string): string => `<svg aria-hidden="true"><use href="#logo-${IDS[name] ?? name.toLowerCase()}"/></svg>`;
/** Trusted markup or escaped text in, the same with logos out. Tags and their attributes stay as they are. */
export const withLogos = (html: string): string => html.replace(/(^|>)([^<]+)/g, (_, tag: string, text: string) => tag + text.replace(NAMED, name => `<span class="planner-brand">${logoOf(name)}${name}</span>`));
/** The first platform or tool in a name, for a row that shows one logo. */
export const logoIn = (name: string): string => { const found = name.match(NAMED)?.[0]; return found ? logoOf(found) : ''; };
