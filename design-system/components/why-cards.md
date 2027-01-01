# Why cards
Three reasons for a platform, each with a small picture of a tool. Used for "Why Astro" and "Why Next.js".

**Markup** `<WhyCards items={[{ name, text, picture: { kind, title, tag, alt, rows, foot } }]} />`. `kind`: `bars`, `rows`, `fields`, `terminal` or `shared`. Stage, pills and buttons come from the result visuals, with the extended palette only on pills and bars.

**Motion** the parts arrive in turn while the card scrolls in, in browsers with scroll-driven animations; elsewhere, and with reduced motion, the finished picture stands still.

**Layout** three in a row, two up to 1080px, one up to 760px. On a Mist section.

**Accessibility** each picture is one image with a text alternative that starts with "Example".
