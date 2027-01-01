# Platform cards
Three website platforms side by side, one card each. Used for "Framer, Webflow or code?" on the Framer, Webflow, Astro and Next.js pages.

**Markup** `<PlatformCards items={[{ id, name, when, points, not, link }]} own="astro" />`. `id` is a mark of `src/icons/platform`. A page with the Astro mark holds `<AstroFlame />` once (ServicePage does it).

**Order of reading** the name, one large sentence that says when to choose it, three facts, when not to, and a link to that platform's page. The same five parts stand in line across the cards, so they can be compared without a table.

**Look** Mist cards on white; the platform of the page comes first and is black.

**Layout** three in a row, one column up to 1000px.

**Accessibility** a list; the logos are hidden from screen readers, the names stand beside them.
