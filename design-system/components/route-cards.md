# Route cards
Moves from other platforms to the one of the page: both marks, a dashed line on which small squares travel, a name, a sentence and a button. Used for "Coming from another platform?" on the Astro and Next.js pages.

**Markup** `<RouteCards to="astro" items={[{ from, name, text, href, label }]} other={{ text, links }} />`. A route without a page of its own opens its platform in the planner: `migrations.html#from-framer`.

**Layout** four in a row, two up to 1200px, one up to 620px. The line below names what is not on a card.

**Accessibility** the line of marks is hidden from screen readers; the button's name holds the route. With reduced motion the squares stand still.
