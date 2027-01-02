# Migration planner
A free tool: an address and a new platform go in, a plan for the move comes out. Used on `/tools/migration-planner`.

**Markup** `<MigrationPlanner part="form">eyebrow, title, lede</MigrationPlanner>` in `<PageHeader variant="inverse">`, and `<MigrationPlanner part="plan" />` in `<Section tone="muted" id="plan" hidden>`, once each on a page that loads `src/scripts/pages/migration-planner.ts`. The page sets `headerTone="inverse"` on `<Page>` and imports `css/components/header-inverse.css`, so the whole header is dark, scrolled and with a menu open too. Copy and example: `src/data/migration-planner.json`.

**Gauge and bar** The score is a gauge (`.planner-ring`, `--ring` 0 to 100): lit lines run from rose to mint, the rest stay dim. One bar (`.planner-bars`) shows what happens to the URLs: mint stays, sky needs a redirect, lavender needs a decision, with the numbers under it. Never draw single URLs as squares. Gauge and bar are decoration for screen readers: the number, the verdict and the list carry the same facts as text. Both sweep in once; reduced motion turns that off.

**Lists** `.planner-issues`, `.planner-keys` and `.planner-tools` are light gray cards in the white card of their tab, two in a row (tools three), one on a phone; a last card without a neighbour takes the row. What is more than a line opens with a text link at the end of the card ("How to fix it", "What to carry over"), never with a chevron (Usman, 2027-01-02).

**Order** the field with one example card. The plan below is closed until a website is scanned or "See an example plan" is pressed; then the page goes to it. Platform, old platform and a list of old URLs are under "Options".

**Card** a ring with the score, one sentence, the issues by weight, three numbers and what to fix first. While a website is read, it shows the steps and the ring fills.

**Plan** as wide as a whole article, its text and the column beside it (`<Section width="tool">`; Usman, 2027-01-02). The dark summary stands in `<Straddle>`: the website, what it runs on, copy, email and PDF; the gauge, one sentence and the issues by weight, with four numbers in tiles; "Fix these first" as three cards that lead to their issue; and one row with "Book a call" and the brief to download. An example says that it is one, and "Scan my site" leads back to the field. Under it five tabs, each for one question. Each tab is one big white card (`.planner-panel`; Usman, 2027-01-02); its blocks follow each other under a line.

**Tabs** "What to fix": a card for each issue, the most urgent first, with its weight, how many pages it touches and what it can cost; then what was checked. "Key pages": a number, the page, what it is for, a bar in the main color for the links that lead to it, and the title, description and structured data to carry over. "Redirect plan": from which platform to which, one sentence, four numbers, the bar, one warning and the platforms to switch between; then the URLs that need a decision with our suggestion, the redirects that exist today, and every URL with a search and filters. "Tools": each form and tool with what happens to it. "The move": a bar and a row for each of five stages with their time, the size, what to save and build, and the checks after launch.

**Leads to a call** the plan shows what there is to do and has nothing to tick off, fill in or keep: Synq does the work (Usman, 2027-01-02). Under every tab stands "We can do all of this for you" (`.planner-us`, deep ember) with "Book a call".

**On a phone** the row of tabs scrolls sideways, cards stand below each other and the tables stack. Opening a tab never moves the page.

**Behaviour** the same code draws the example while the page is built and a visitor's plan in the browser (`src/scripts/lib/migration-plan.ts`). The button reads the website in five steps (`src/scripts/lib/migration-scan.ts`, `/api/plan`); a CSV from Search Console or a sitemap can be chosen instead of typing (`src/scripts/lib/migration-work.ts`); a list pasted on its own stays in the browser, beside a website the URLs no sitemap lists are tested. The address bar then holds a link that makes the plan again. Pages the Internet Archive remembers are tested too. "Get this plan by email" (`/api/report`) shows beside a visitor's own plan when the site can send email. A step without an answer leaves its facts out, and "How we checked" says what the plan is based on.

**Score** 100, less 8 for a high issue, 4 for a medium one, 1 for a low one, and up to 10 for URLs that change. From 80 "Ready to move", from 50 "Almost ready". The question "What does the score mean?" explains it. A pasted list has no score; its ring shows how many URLs can stay.

**Color** the accent marks the score and the open tab, nothing else. Soft colors have one meaning each: rose high, butter medium, gray low; mint stays, sky is a redirect, lavender is decided by hand. The word always stands in the pill.

**Logos** only where a logo stands on its own tile: beside the platform in the redirect plan and on each tool (`logoIn()` in `src/scripts/lib/platform-names.ts`, `<PlatformSymbols>` once in the plan). Never in a sentence, a title or the hero (Usman, 2027-01-02).

**The checklist** (`.planner-list`) in "The move": three light gray cards, out of the old platform, into the new one and after launch. Each has the logo on a white tile, the number of its steps, and a check mark (`.planner-ticks`) beside a name and one sentence. One under the other up to 760px. Nothing can be ticked off.

**Words** say URL or page, never address: that reads as an email or a street.

**Accessibility** a labelled field, select and radio group; an error is linked to the field and the field takes the focus. Each step and "Copied" are announced. After a scan the plan takes the focus. Tabs work with the arrow keys. "How to fix it" and "What to carry over" are native `details`; a failed check opens its issue and takes the focus there. Filters and platforms are buttons with `aria-pressed`. Text from a scanned website is escaped before it is shown.

---
Generated by `tools/ds_artifact/gen_components.py`, the same source as the Claude design system card. Edit the text there.
