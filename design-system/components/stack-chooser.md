# Stack chooser
Three questions with two answers each and, beside them, the tool we would take. Used for "How we choose" on the Astro and Next.js pages.

**Markup** `<StackChooser questions label picks cta />`. The values are fixed: people `public` or `login`, layouts `code` or `canvas`, pages `calm` or `live`. The picks: `app` (login, code), `both` (login, canvas), `builder` (public, canvas), `live` (public, code, live) and `pages` (public, code, calm). `on` marks the answers a page starts with.

**Behaviour** radio buttons and CSS `:has()`, no script. All picks are in the page for readers, search and AI, and lie on one another, so the card keeps its height.

**Look** the questions on Mist, the answer on Dark Gold.

**Layout** two columns, one up to 1000px; the two answers stand below one another up to 480px.

**Accessibility** three named groups of radio buttons, arrow keys change the answer; the pick is a polite live region.
