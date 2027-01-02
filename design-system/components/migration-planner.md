# Migration planner
A free tool: an address and a new platform go in, a plan for the move comes out. Used on `/tools/migration-planner`.

**Markup** `<MigrationPlanner part="form">eyebrow, title, lede</MigrationPlanner>` in `<PageHeader variant="inverse">`, and `<MigrationPlanner part="plan" />` in `<Section tone="muted" id="plan" hidden>`, once each on a page that loads `src/scripts/pages/migration-planner.ts`. The page sets `headerTone="inverse"` on `<Page>` and imports `css/components/header-inverse.css`, so the whole header is dark, scrolled and with a menu open too. Copy and example: `src/data/migration-planner.json`.

**Gauge and bar** The score is a gauge (`.planner-ring`, `--ring` 0 to 100): lit lines run from rose to mint, the rest stay dim. One bar (`.planner-bars`) shows what happens to the URLs: mint stays, sky needs a redirect, lavender needs a decision, with the numbers under it. Never draw single URLs as squares. Gauge and bar are decoration for screen readers: the number, the verdict and the list carry the same facts as text. Both sweep in once; reduced motion turns that off.

**Lists** `.planner-issues`, `.planner-keys` and `.planner-tools` are light gray cards (16px) in the white card of their tab (Usman, 2027-01-02). Small cards may carry the color of their meaning as an edge on the left; the white card never does.

**Order** the field with one example card. The plan below is closed until a website is scanned or "See an example plan" is pressed; then the page goes to it. Platform, old platform and a list of old URLs are under "Options".

**Card** a ring with the score, one sentence, the issues by weight, three numbers and what to fix first. While a website is read, it shows the steps and the ring fills.

**Plan** 1080px wide (`<Section width="tool">`). The dark summary stands in `<Straddle>`, half on the black header and half on the page. It has the website, what it runs on, copy, email and PDF; the gauge, one sentence and the issues by weight, with four numbers in tiles beside it (`.planner-facts`); "Fix these first" as three cards that lead to their issue and say what it gives back; and the brief to download. An example says that it is one, and "Scan my site" leads back to the field. Under it five tabs with a count. Each answers one question, and nothing is said twice.

**Tabs** "What to fix": the issues in three groups by when to fix them (before the move, during it, when there is time), each with its count and its points; every issue says what it means and what to do, readable without a click, with "Mark as done"; the URLs behind it open on request; below, what was checked. "Key pages": a number, the page, what it is for, a bar for the links that lead to it and if it keeps its URL; the title and description to keep open below. "Redirect plan": from which platform to which, one sentence, four numbers, the bar with the three decisions, the one warning that protects the traffic, and the platforms to switch between with how many URLs stay on each; then the URLs that need a decision, six at a time, each with a field for its new place (a suggestion stands in it only if more than half of the words in both URLs agree); the files and a list that can be searched, filtered and changed (100 rows are drawn, the file has all); what to set at the domain; URLs by type. "Tools": each with its logo on a tile, what it is for and a pill for what happens to it. "The move": four weeks with a bar for each phase and the old website online through all of them, then the three phases with steps to tick off and when each is done; what changes for the team; the launch check; the price. A large move has no weeks. Facts about a platform's security carry their source and the month they were read.

**Work** the plan is a place to work in (`src/scripts/lib/migration-work.ts`). A tick gives the points of that issue back, so the score rises, and "Fix these first" moves on to the next three. A decision goes into the plan, the files and the brief. Ticks and decisions stay in the visitor's browser, one entry for each website, and are there again after the next scan; the privacy page says so. The example can be tried out and keeps nothing. The tabs stay in view while the cards scroll, with the score and how much is fixed; a tick changes numbers only, never the place of a card.

**Launch check** the visitor enters the staging URL or the new domain. Up to 80 URLs of the plan are opened there (key pages, redirects, then pages from all over the list) and held against the plan: how many land where planned, and which don't. URLs that still need a decision are left out.

**On a phone** the row of tabs scrolls sideways, cards stand below each other and the tables stack. Opening a tab never moves the page.

**Behaviour** the same code draws the example while the page is built and a visitor's plan in the browser (`src/scripts/lib/migration-plan.ts`). The button reads the website in five steps (`src/scripts/lib/migration-scan.ts`, `/api/plan`); a list pasted on its own stays in the browser, beside a website the URLs no sitemap lists are tested. The address bar then holds a link that makes the plan again. A step without an answer leaves its facts out, and "How we checked" says what the plan is based on.

**Score** 100, less 8 for a high issue, 4 for a medium one, 1 for a low one, and up to 10 for URLs that change. From 80 "Ready to move", from 50 "Almost ready". The question "What does the score mean?" explains it. A pasted list has no score; its ring shows how many URLs can stay.

**Color** the accent marks the score and the open tab, nothing else. Soft colors have one meaning each: rose high, butter medium, gray low; mint stays, sky is a redirect, lavender is decided by hand. The word always stands in the pill. The page shows flame (`css/components/accent-flame.css`, a trial) in place of the yellow.

**Logos** only where a logo stands on its own tile: beside the platform in the redirect plan and on each tool (`logoIn()` in `src/scripts/lib/platform-names.ts`, `<PlatformSymbols>` once in the plan). Never in a sentence, a title or the hero (Usman, 2027-01-02).

**Words** say URL or page, never address: that reads as an email or a street.

**Accessibility** a labelled field, select and radio group; an error is linked to the field and the field takes the focus. Each step and "Copied" are announced. After a scan the plan takes the focus. Tabs work with the arrow keys. "How to fix it" is a native `details`, one open at a time; a failed check opens its issue and takes the focus there. Filters and platforms are buttons with `aria-pressed`. Ticks are native checkboxes named after their issue or step. After a decision the focus goes to the next open one, or back to the row that was changed. Text from a scanned website is escaped before it is shown.

---
Generated by `tools/ds_artifact/gen_components.py`, the same source as the Claude design system card. Edit the text there.
