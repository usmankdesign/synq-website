/* The logo of a platform or tool, for the tile on its card in the migration planner. Text names platforms without a logo (Usman, 2027-01-02).
 * The logos are in the page once, as symbols in <PlatformSymbols>; here they are only referred to, so the script stays small. */
const IDS: Record<string, string> = { 'Next.js': 'nextjs', 'Google Tag Manager': 'tag-manager', 'Tag Manager': 'tag-manager', 'Google Analytics': 'analytics', 'Google Ads': 'google-ads', 'LinkedIn Insight': 'linkedin', 'Meta Pixel': 'meta', 'TikTok Pixel': 'tiktok', 'Contact Form 7': 'wordpress' };
const NAMED = /\b(?:WordPress|Webflow|Framer|Wix|Squarespace|Shopify|HubSpot|Ghost|Drupal|Astro|Sanity|Hotjar|Intercom|Calendly|Typeform|PostHog|Next\.js|(?:Google )?Tag Manager|Google A(?:nalytics|ds)|LinkedIn Insight|Meta Pixel|TikTok Pixel|Contact Form 7)\b/;
const logoOf = (name: string): string => `<svg aria-hidden="true"><use href="#logo-${IDS[name] ?? name.toLowerCase()}"/></svg>`;
/** The first platform or tool in a name, for a row that shows one logo. */
export const logoIn = (name: string): string => { const found = name.match(NAMED)?.[0]; return found ? logoOf(found) : ''; };
