# Changelog

All notable changes to the Synq website and design system. Versions follow `design-system/governance/contributing.md`.

## 11.1.0 · 2027-01-02
- Four growth pages (Usman): `/services/conversion-optimization`, `/services/seo-aeo`, `/services/ux-audit` and `/services/ai-workflows`, each with its plan, prices, comparison, questions and six pictures. The services menu, the footer, the services page and the related services open them.
- `<TestCalculator>`: three sliders say if a page has enough visitors for a fair A/B test, how long it takes, and what to do if not.
- `<WorkflowPicker>`: six jobs for an agent, with the step where a person decides.
- `<AuditReport>` shows any board of findings (a UX audit, a first search report), with its own words and the soft color of each column. `<FactTable text>` compares plain things without platforms and may hold links.
- A schedule lane can be mint, the color of growth.

## 11.0.0 · 2027-01-02
- Signal Orange `#F55C35` takes the place of the yellow on the whole site, and Dark Ember `#4A1B0E` the place of the dark gold (Usman: "replace our yellow color with this orange"). The orange marks small things: dots, bars, checks, the chosen part of a picture. Labels use its light tint. Text on it is near-black. The favicon, the app icons and the share pictures of the articles follow. Butter stays a soft color for "medium" and AI.
- Migration planner (Usman): WordPress and Sanity are no longer platforms to move to. A site that runs on them can still be planned.
- The checklist in "The move" is three light gray cards, one for each part of the move, with the platform's logo on a tile and a check mark on every step.
- "Get this plan by email" works without a key: the request reaches the studio, which sends the plan itself. With `RESEND_API_KEY` the visitor gets it at once.
- Headings in two lines have a space between the lines, so search engines and screen readers no longer read two words as one.

## 10.3.0 · 2027-01-02
- Four route pages under `/migrations`: WordPress to Webflow, WordPress to Framer, WordPress to Astro and Wix to Framer (Usman: everything both other agencies have). One layout (`src/pages/migrations/[route].astro`), one data file each in `src/data/routes/`: why teams move, the two platforms compared, what comes along, results, steps, when to stay, prices, sources and questions. The route planner on `/migrations` opens them.
- `<MethodCards>`: a bold first word in a note stands out, for the state of each part.
- Webflow to Astro: the time is three to four weeks everywhere, and the script limit is 10 KB, as the checks measure it.

## 10.2.0 · 2027-01-02
- Migration planner (Usman: "include all what they both have"): WordPress and Sanity as new platforms, with their URL rules, redirect files and checklists; the "Moving to" row has six platforms and says below where the plan comes from.
- The move shows a realistic timeline: one bar with a part for each of five stages, then the stages with their time. It replaces the four weeks and the three cards.
- The scan asks the Internet Archive for pages the site once had and tests up to 60 of them, together with pasted ones. The scan waits two seconds for it at most, then the plan goes on without it.
- "Get this plan by email" with `/api/report`: sends the main numbers and a link to the plan. The form shows only when `RESEND_API_KEY` is set. The privacy page says what happens with the address.
- Bars of the key pages have the main color of the page (Usman). Each step of the checklist names its source.

## 10.1.2 · 2027-01-02
- Migration planner (Usman): "What the website migration planner checks" stands without a card behind it, and this section and all below it have the normal page width, with the text at the right of the heading. Only the opened plan keeps the width of an article.
- A platform's logo on a method card keeps its colors under the pointer; the Astro logo disappeared on black. `icon-tile--logo`.
- Three more questions: 301 or 302, images and PDFs, and if this is a full SEO audit.

## 10.1.1 · 2027-01-02
- Migration planner (Usman): the plan and the sections below it are as wide as a whole article, its text and the column beside it (1226px, was 810px). `--container-tool` is made of the article's own widths, so both stay the same. Tools stand three in a row, the checks and the platform rules four, the checklist three.
- Each tab of the plan is one big white card (Usman), with light gray cards inside and a line between its blocks. Long page names wrap instead of being cut off.
- The test of the file upload no longer waits with code that the security policy blocks.

## 10.1.0 · 2027-01-01
- New page `/tools/migration-planner` (Usman): a free website migration planner. A visitor enters an address and picks Webflow, Framer, Astro or Next.js, and gets every public address with its decision, the redirect file for that platform, findings (AI crawlers, missing pages, forms, tools, titles), a to-do list, the size, the price and the time. No sign-up, and an address list can be pasted instead. `<MigrationPlanner>`.
- The scan runs in a new function, `/api/plan`: public web addresses only, checked at every redirect, with limits on size, time and requests. Nothing is stored.
- The example plan is part of the page and is made by the same code as a real one (`src/scripts/lib/migration-plan.ts`), which the browser loads only when the form is used.
- Second round (Usman: tested with a live website against the two planners it learns from). The hero is black with the form on the left and the result on the right, and the site header is black with it until the page is scrolled (`<Page headerTone="inverse">`, `<PageHeader variant="inverse">`, `css/components/header-inverse.css`).
- The scan reads up to 36 sitemaps and 10,000 addresses, 32 key pages in full, tests links and redirects, tests old addresses a visitor pastes (such as an export from Search Console) and looks into the Google Tag Manager container. The result has a score, findings by weight with what to do and where, and the pages to protect. New files to take along: a brief for an AI assistant and a PDF.
- Third round (Usman): a straight result card that reads like a report, a globe in the website field (new icon `globe`), and "Fix first" as a list with the chosen finding beside it.
- Fourth round (Usman: "looking like an editorial page, not like a tool"): the field is as wide as the first column; the plan is a workspace with a side list, a platform switch, a searchable address list and a to-do list to tick off; "Check one address" takes the place of the rules; the sections with checks, limits and prices are gone, and what they said is in the questions. `tab-switch` takes the up and down keys in a vertical list.
- Fifth round (Usman: "work on UI and UX like a pro"): the workspace stands half on the black header and opens with an overview (score by finding, URLs by decision, the site by section), its parts have icons, every number and finding leads to its place, the to-do list counts along, and the page says URL instead of address.
- Sixth round (Usman: narrower card, and build on top of Goodspeed's result): the result card is 560px wide; the plan opens with two sentences and has three new parts: every tool and form with what happens to it, a timeline with the to-do list and what changes for the team, and the checks with their result. Key pages show the title, description and structured data to keep. The scan also tests the www and http versions of the domain and looks for a cookie banner and trackers that start before it. New: email the plan, redirects for Cloudflare. Titles with &amp;amp; and descriptions with an apostrophe are read in full.
- Eighteenth round (Usman: "only top part" in the hero, as wide as the articles, a text link instead of a dropdown, nothing to mark as done "as we want them to contact us"): only the top edge of the first section stands on the black. The whole tool is 810px wide. What to fix, key pages and tools are white cards, two in a row, that open with a text link. Ticks, points, decisions and the launch check are gone; every tab ends with "We can do all of this for you" and "Book a call". New, after both planners: a CSV from Search Console can be chosen, the size of the move, the redirects a site has today, what to save from the old platform and build on the new one, structured data to carry over, checks after 30, 60 and 90 days, and a section with the rules each platform has for URLs, with sources.
- Seventeenth round (Usman, six screenshots, "do all like a real pro"): the first section under the hero stands half on the black and half on the page (new `<Straddle>`). Summary: four numbers in tiles beside the score, "Fix these first" as three cards below. What to fix: three groups by when to fix it. Key pages: numbered cards with a bar, title and description in a dropdown. Redirect plan: from and to with logos, one sentence, four numbers, a warning, the platforms as pills. Tools as cards. The move as a schedule of four weeks with three phases. The second email form is gone ("Email it" is in the summary).
- Services menu, on every page: the "Not sure where to start?" card has a photo, one line and a "Book a call" button on gray, instead of a block in the accent color.
- Sixteenth round (Usman: "now do the ui like a pro", "dont have squares in it as pages"): the squares are gone; one bar shows what happens to the URLs. The dark summary is half as tall: score, the three first fixes as a list with their points, the bar, the brief. Fixes, key pages and tools are clean lists with the same columns instead of grids of cards. URLs by type have a bar in each row. What we checked is a list with clear marks. The result tag is quiet.
- Fifteenth round (Usman: "ui too boooooring"): the same tool with far more to look at. The score is a gauge of small lines that runs from rose to mint. The website is drawn as a map with one square for each URL, colored by what happens to it, in the hero and in the plan; the squares also fill in while a website is read. The first fixes and "Mark as done" show the points they win. Each platform to compare has a bar. The move is a four-week timeline in color. "Want us to do it?" stands on the deep ember gradient, the first use of a deep gradient on a page. The checks and the checklist show their icons.
- Fourteenth round (Usman: "make ui/ux even better and take over the planner to a next level"): the plan is a place to work in. Issues and steps can be ticked off and the score rises with them; open and failing URLs get their new place in the plan and land in the redirect file; any row of the list can be changed; the four platforms show how many URLs stay on each; the tabs stay in view with the score. The launch check opens the URLs of the plan on the new website and shows which ones don't land where planned. While a website is read, each step says what it found. Ticks and decisions stay in the visitor's browser (`src/scripts/lib/migration-work.ts`); `/privacy` says so, and the promise "Nothing stored" is now "We store nothing". Fixed: a suggested redirect could lead to a URL that moves itself.
- Usman: the light behind the black hero no longer overpowers it. The header is black, and one quiet light stands behind the result card. Platform logos are gone from sentences, titles and the hero; they stay on the platforms to compare and on the tool cards.
- Thirteenth round (Usman: audit both planners, build on top of them "with the best use of our design language"): five tabs with a count, each for one question: what to fix, redirects, key pages, tools, the move. Every fix can be read without a click. Cards stand on the ground, no card inside a card. What happens to the URLs is one bar with three numbers. Key pages show the title and description to keep. "The move" says what to save before the old platform goes off, what to build and what to check, for the platforms of that website. An old URL gets a suggestion only if more than half of the words agree.
- Twelfth round (Usman: content, style, design and UI "same as Goodspeed", with our own words): the dark summary has "Fix these first" with three cards and the brief; four tabs instead of seven. "Redirect plan" is a row of cards: the plan in one sentence, redirects that exist today, where old URLs could lead, key pages, titles to take along, tools with a logo and what happens to them, what changes for the team, a timeline, the plan by email and everything for the developer. The checks, the checklist and the guides are short white cards on Mist, 1080px wide. New: `<Section width="tool">`, `<MethodCards plain>`, `<LinkCards columns={4}>` with a tag; a tag that is a link has no underline anywhere.
- Eleventh round (Usman: "go back to two versions before this. check designme and goodspeed and build on top of them"): the plan of the eighth round is back, a dark summary over one white card with tabs, closed until a scan or "See an example plan". New in the summary: what happens to every URL as one bar and three numbers that open the matching rows, and what to fix first in one sentence. New tab "URL inventory" by type and pattern; tools, checklist and checks each have their own tab; failed checks lead to their fix. An example says that it is one and how to scan your own site. The plan has the full width again, the sections after it keep the width of an article.
- Tenth round (Usman: "its not looking good and dont making any sense"): the plan has a heading that says it is an example and how to get your own. Five tabs instead of seven: Summary, Issues, Redirect map, Tools, Steps. The summary is one sentence, what happens to the URLs in three numbers that add up, and what to fix first with the reason; it no longer repeats the score and numbers of the card above. Key pages are a filter of the redirect map, the checks stand under the issues, the titles to keep are in the brief.
- Ninth round (Usman: everything after the hero as wide as the articles, "a dashboard style but put all tabs on top", extended colors where they fit, platform logos wherever a platform is named): the plan is one window with seven tabs in a row and shows the example from the start; the dark summary is gone. Rose, butter and gray mark the weight of an issue, mint, sky and lavender what happens to a URL; flame stays on the score and the open tab. New: `<Section width="text">` with `--container-text`, `<MethodCards columns={2}>`, `<PlatformSymbols>` and `src/scripts/lib/platform-names.ts`, 14 more marks in `src/icons/platform`.
- Eighth round (Usman: "still confusing, make it clean, do like Goodspeed"): the page shows the field and one example card; the plan opens after a scan or with "See an example plan". It is one dark summary (score ring, numbers, what to fix first, price) and one white card with five tabs. The platform choice moved into Options, "Check one URL" and the overview part are gone. `#F55C35` ("flame") stands in place of the yellow on this page only: `css/components/accent-flame.css`, tokens `--color-flame`, `--color-flame-light`.
- Seventh round (Usman): a soft light in deep gold drifts behind the black hero (`<HeroGlow>`, with a pause button, still with reduced motion); both columns of the hero are wider. The overview is new: four number cards with icons, what to fix first, and every URL by type. Issues are cards with a pill for high, medium and low risk. The parts use the words of the field: issues found, redirect map, pages to protect. New sections "What the website migration planner checks" and "Website migration checklist".
- Pages with a black hero (Usman): the whole header is dark, scrolled and with its menus open too, and the announcement bar above it is a lighter black. New role `--color-surface-inverse-panel`.
- "Learn more" shows its links as small pills on all pages that have it (Usman).
- `<MethodCards>` can stand four in a row, without numbers or notes, and white on Mist. Fixed: on touch screens the cards of `/migrations` stayed three in a row, because of a missing bracket in `method-cards.css`.
- Fixed: near the top of any page the site header could switch between its two heights without end.
- `/migrations` and the glossary terms website migration and 301 redirect link to the planner. `/tools` leads there.
- Scripts that load late no longer bring a 1 KB loading helper (`astro.config.mjs`), which makes the About page and the planner lighter.

## 10.0.1 · 2027-01-01
- Services menu (Usman): Framer, Webflow, Astro and Next.js development carry the logo of their platform in black instead of a general icon.
- "Sound familiar?" (Usman): the large cards have no colored edge; the rows of the result keep theirs.

## 10.0.0 · 2027-01-01
- New extended palette (Usman), in place of the orange, blue and pink pairs: soft colors butter, peach, rose, lavender, sky and mint with one light tint each, and six deep gradients gold, violet, cobalt, ember, forest and midnight.
- One color, one meaning: strategy lavender, design peach, build sky, growth mint, AI butter; in the pictures added, passed and live are mint, removed and wrong are rose. Changed in the schedules, the service pills on pricing and the pictures of "What you get" on all 11 service pages.
- Text and icons on a soft color are near-black instead of a dark partner color.
- The neutrals follow the palette: main text `#141414`, secondary `#3F3F3F`, tertiary `#717171`, lines and hovers `#E6E6E6`. Mist stays `#F4F4F4`, black surfaces and buttons stay black. The yellow hover is `#F5DA3D`, the light yellows `#FFF7C7` and `#FFF1A3`.
- One visual system for every picture (Usman; `design-system/foundations/pictures.md`): one frame (`<Picture>`, also inside `<ResultVisual>`), plain black or white ground in turn, the same space on all sides, one idea in plain words and one note with the result. Redrawn in it: the pictures of the five development pages, which now read without technical knowledge, the 36 pictures of the six design pages, `/migrations` and the covers of the articles.
- "Sound familiar?" and "What the audit hands you" (Usman): white cards on light gray, with the extended colors only as an edge on the left. New on the board: a bar that shows where the days go.
- The deep gradients are in the system and on no page yet.

## 9.58.0 · 2027-01-01
- Five new service pages (Usman): `/services/framer-development`, `/services/webflow-development`, `/services/astro-development`, `/services/nextjs-development` and `/services/ai-mvp-cleanup`, on `<ServicePage>`, each with its own plan, steps, six results, comparison, prices and questions. The menu, footer, services page, glossary and related services link to them; the announcement bar opens the cleanup page.
- On Framer, Webflow, Astro and Next.js: "Framer, Webflow or code?" as one compact table with two short lines in every cell, a switch on phones (`<FactTable>`). On Astro and Next.js: why this platform (`<SceneCards>`), "How we choose" as a table of projects, our pick, the reason and the time (`<StackChooser>`) and coming from another platform (`<RouteCards>`). On Framer and Webflow: what a site costs every month. On Framer: proof. On AI MVP cleanup: "Sound familiar?" as a stack of cards to answer (`<SelfCheck>`) and the audit as a board that fits on one screen (`<AuditReport>`), both without a script and without recent work.
- "Learn more" (`<LearnMore>`) with one row of links, right before the questions on all 11 service pages.
- Times (Usman): a landing page takes five to seven days, a website three to four weeks, on every page that names them: homepage, services, pricing, process, FAQ, contact, migrations, the insights article, website design and the four platform pages with their schedules and steps.
- The headings of "Our process" and "How it works" stand in one line (Usman): `<SectionHead line>`.
- "New" in the services menu moves from Website migrations to AI MVP cleanup; "Custom development" is called "Next.js development".
- A link such as `/migrations#from-framer` opens that platform in the route planner. `<AstroFlame>` holds the gradient of the Astro logo. New Lovable mark.
- The pictures of these pages show each platform in the look of its own tools (Usman): `<FramerVisual>`, `<WebflowVisual>`, `<AstroVisual>`, `<NextPageVisual>` and `<RescueVisual>`, on `tool.css` with one sheet each, `<Code>` for lines of code, on plain black and white in turn. The site in them is synq.design. New primitives `--color-platform-astro`, `-framer`, `-supabase` and `-webflow` (the color of each logo, only inside these pictures); the inner values of a picture are now tokens (`--scene-*`, `--tool-color`, `--tool-ink`). `<Scene>` stays for the small pictures of the self check. Portraits of our team (`img/face-*.webp`), shots of our own pages (`img/tool-*.webp`) and 22 new Phosphor icons in `src/icons/ui/`.
- The layers of the audit board filter the cards (Usman): only the parts of the chosen layer stay, and the picked card always belongs to it.
- The comparison table and the "How we choose" table have 20px above and below the text of every cell (Usman: more air).
- The eyebrow above the title of a platform page carries the platform's logo in its own colors (Usman).
- The cards section of a service page can carry a text link (`cards.link`).
- Whole site: a click on a tab or an option close to the header no longer moves the page (`label>.sr-only` in `utilities.css`).

## 9.57.4 · 2027-01-01
- The 89transfers logo is gone from the logo strip on every page (Usman).

## 9.57.3 · 2027-01-01
- Client logos show their own colors on hover (Usman): in the logo strip, on the result cards and on the review wall, where the hovered card is black and the letters turn white (`img/logos/<client>-color-on-dark.svg`). The Workwize icon is in its brand blue.
- Process is gone from the main menu (Usman); it stays in the Our work menu, the services menu and the footer. On `/process`, Our work is marked as the open item.

## 9.57.2 · 2027-01-01
- `/team/usman-qureshi` (Usman): "3x design award winner" in the hero in place of the LogoLounge name, 20K+ followers across platforms, 3 design awards in the numbers, and "Articles by Usman." in one line. X joins the profile icons.

## 9.57.1 · 2027-01-01
- `/team/usman-qureshi` (Usman): the hero has the name in one line, two short lines, the profiles as icon tiles and one button on the left, and the portrait on the right. The story heading is "From first sketch to live code." in two lines. The numbers stand on light gray, the projects section is gone.
- `<StatCards tone="light">`: white cards on a Mist section. New Dribbble icon.

## 9.57.0 · 2027-01-01
- New page `/team/usman-qureshi` (Usman): portrait and name, client logos, story, numbers, selected work, awards and features, what to ask about, articles, related pages. Content in `src/data/usman-qureshi.json`, `ProfilePage` structured data. `/team` opens the team section of About.
- Every glossary term and insight article links to it from the byline and from "About the author"; on `/about` Usman's row in the team list opens it. The founder's address in the structured data is this page.
- `<LinkCards columns={3}>`, `<TrustStrip label>`, `<InsightCard level>`, and `href` for a person in `team.json`.

## 9.56.6 · 2027-01-01
- Services menu (Usman): "Conversion optimization" is "Conversion optimization (CRO)". A service in `services.json` can carry a `menu` name; the services page and the footer keep `name`.

## 9.56.5 · 2027-01-01
- `/migrations` (Usman): in "Your route" the help card on the right is narrower (3 of 11 parts instead of 1 of 3) and the platforms and routes are wider; new `--grid-split-8-3`. Up to 1360px the row keeps its old split, so the example plan still fits.
- Whole site (Usman): every outline a bit lighter. Cards have one solid gray line (`--color-border-card` gray-4, was 10% black, which was darker on gray cards than on white ones); pills, tiles and controls go from 10% to 8.6% black (`--color-border-control`).
- `/migrations` (Usman): the "Which stack" cards are light gray with white logo tiles.

## 9.56.4 · 2027-01-01
- `/migrations` (Usman): "Platforms we migrate between" is a strip with the light card outline: the label in its own cell, the seven logos on one line; up to 1200px the label stands on top.

## 9.56.3 · 2027-01-01
- `/insights/best-web-design-agencies-for-startups-usa` (Usman): a box under "Summarize with AI" with the date, "How we picked" and a changelog, in place of the section "How did we choose them?"; the table has "Best for" in place of "Reviews on Clutch". `<Article picked changes>`, `<AccordionList>` items can start `open`.
- `/migrations` (Usman): in the platform list only the chosen platform shows its logo in color.
- Every card, small or large, has the same light outline, white on Mist and Mist on white (Usman): one rule in `css/components/card.css` with the new tokens `--color-border-card`, `--card-outline` and `--card-outline-offset`. Pictures have none.

## 9.56.2 · 2027-01-01
- `/migrations` (Usman): "What moves with you" is gone from "Your route", with its price line; "Not sure where to switch?" stands to the right of the routes, so the section is one row. The text beside the heading no longer mentions what moves along.
- `/migrations` prices (Usman): the first card is a free migration plan, in place of the UX audit; the third is named "Ongoing partnership".

## 9.56.1 · 2027-01-01
- `/migrations` (Usman): every platform logo has its own colors, in the hero, "Your route", the stack cards and the choice table; the marks stand on light gray tiles with a light border. A route lifts under a pointer: white, a light border and a soft shadow. `<PlatformLogo>` has only `size` and `wordmark` left; `<IconTile inverse>` removed.

## 9.56.0 · 2026-12-31
- Homepage heading (Usman, after Awesomic): the two pictures link to the case they show, run through the cases every few seconds and name the case in a black tag on hover and focus. New `<HeadingPicture>`, `src/data/hero-pictures.ts`, `src/scripts/lib/heading-pictures.ts`. The heading's own words are unchanged.
- `<RowScripts>`: the scripts of the team row and the review strip in one file, one request less on the homepage; its own script is shorter.
- `/migrations` (Usman): "Your route" is a list of platforms with every route from the chosen one beside it; "Not sure where to switch?" is a card with an example plan that fades out; no logos in the hero pill; "Platforms we migrate between" above the logos. `<Eyebrow marks>` removed. New token `--effect-mask-edge-fade-bottom`. (9.55.0 is kept for analytics.)

## 9.54.0 · 2026-12-31
- `/migrations` (Usman): platform logos in the hero pill and white on black tiles on the stack cards; icons on the six method cards; "Why teams move" and "Why now" right after the hero; new section "How we choose"; "Before you leave" removed.
- New component `<ChoiceTable>` with the token `--choice-table-question-width`, in place of `<DataTable>`, which no page used anymore. `<IconTile inverse>`, `<PlatformLogo inverse>`, `<Eyebrow marks>`. (9.53.0 is kept for analytics.)

## 9.52.0 · 2026-12-31
- New page `/migrations`, in the order Usman asked for: hero with the platforms' own logos, the route planner with "Not sure where to switch?", why teams move, why now, which stack, what you get (six pictures), how it works, how we migrate websites in six steps, what each platform exports with its sources, prices and ten questions. (9.51.0 is kept for analytics.)
- The Webflow to Astro page moved to `/migrations/webflow-to-astro`; the old address redirects with a 301. "Website migrations" in the menu and the footer opens the new page.
- New components `<RoutePlanner>`, `<ShiftCards>`, `<StackCards>`, `<MethodCards>`, `<DataTable>`, `<PlatformLogo>` (mark or full logo) and the pictures `MigrationVisual` and `RedirectVisual`; `<RowList stacked>` for a narrow column. New token `--shift-dot`.
- Insights: the covers and share pictures are black; on hover the arrow tile of a card turns black and the cover comes a little closer.

## 9.50.3 · 2026-12-31
- `/insights`: the newest article stays wide on top; under it a row of filters (topic with counts, year, newest or oldest) and every article as a white card, three in a row (Usman, from two screenshots).
- `<InsightCard>` has a list form with topic and date in one row, an arrow tile beside the title (asked for by Usman) and two lines of summary. New token `--insight-card-lines`.
- `<Filter joined>`: the choices of one setting in one box, and `.filter-bar` for a row of filters.

## 9.50.2 · 2026-12-31
- Second article, `/insights/best-web-design-agencies-for-startups-usa`: ten agencies in order of their published starting price, Synq included and disclosed, each number linked to its source, with a score sheet and a brief to copy.
- `/insights`: with two articles both cards are wide, with an even gap; from three on, the older ones stand in a grid.
- New cover `agencies`: the United States in dots, with a pin in each city of the article.

## 9.50.1 · 2026-12-31
- "Testimonials" in the menu opens the reviews page (`/reviews`) instead of the homepage section.

## 9.50.0 · 2026-12-31
Insights, with a first article.
- New page `/insights`: the newest article as a wide card with its text centered on the picture and a button, and the others in a grid. Its title and lede are left aligned and take one line each (`page-header--wide`, one entry in `<PageTitle lines>`). It is in the footer and `llms.txt`; the menu is unchanged.
- First article, `/insights/migrate-website-with-claude-code`: eight steps with prompts, a CLAUDE.md file and a tested script that compares old and new pages, plus the reported time and cost of six published migrations. Articles are Markdown files in `src/data/insights/`.
- `<Article>` takes `share`: "Summarize with AI" and "Share this article" above the contents. Glossary articles are unchanged.
- Call to action boxes inside the article (`cta` and `offer` in `figures.ts`): a gray one with the author's photo in the button and a link, and a light yellow one with the author, a button and the Clutch rating. Both buttons end in an arrow tile, as Usman asked.
- Tables in articles and glossary terms are white with a gray outline and gray lines between the rows (they were gray with a darker header).
- "Summarize with AI" stands 48px under the author (was 32px).
- The icons beside "Summarize with AI" take the companies' own colors on hover.
- "Common questions" in articles and glossary terms open and close like the questions on the homepage.
- More air in the text of articles and glossary terms: 24px between paragraphs (was 16), 32px around figures (was 24), 64px between sections (was 48), at desktop.
- The cover's white window is a migration report (pages that match, one tick for five pages, a row for each kind), with the black window in front.
- News & Insights card: the picture is narrower and the title larger.
- Beside an insight article: the author, the Clutch rating and two buttons in a light yellow box under the share links. The contents list follows and stays in view.
- Code in articles is black with a code font (Geist Mono, open source, 8 KB, loaded only by articles), and strings stand in yellow; the glossary's code blocks change with it. New token `--font-family-mono`. `shiki` colors the code while the site is built, so no script reaches the page.
- New component `<InsightCard>`, cover `InsightVisual`, figure kinds `prompt` and `script` with a Copy button, and `tools/share_picture.cjs` for share pictures.
- "Summarize with AI" stands above the first paragraph.
- Top bar: its content is centered on phones too.
- Reading time with a clock (`reading-time.css`) after the date, under the summary on the card and in the article; the Clutch logo stands beside the rating.
- The glossary term on website migrations links to the article.

## 9.49.6 · 2026-12-31
- Glossary articles: the text column is 810px wide, about 80 characters (6% over `--measure-xl`, chosen by Usman by eye).

## 9.49.5 · 2026-12-31
- Glossary articles: the text column is 787px wide, about 77 characters (3% over `--measure-xl`, a width Usman chose by eye).

## 9.49.4 · 2026-12-31
- Glossary articles: the text column is a little wider again, about 73 characters (741px).
- GitHub checks: the test browser installs without the slow system package step.

## 9.49.3 · 2026-12-31
- Glossary articles: the text column is a bit wider, halfway between `--measure-lg` and `--measure-xl` (about 70 characters instead of 66).
- `tools/format_tokens.py` knows the article and price tokens again (it stopped on them), so `tokens/tokens.json` is current.

## 9.49.2 · 2026-12-31
- Glossary articles: the contents column is narrower (320px, was a third of the page), the gap between the columns is one step of the scale (64 to 96px), and both columns stand together in the center. New token `--article-aside-width`.
- Twice the space between the header and the article (48 to 80px). The space above "About the author" is back to 64 to 96px and `--article-about-gap` is gone: the request was for the top of the page.

## 9.49.1 · 2026-12-31
- Glossary articles: a longer "About the author" with the Iconic Branding feature, and twice the space above it (token `--article-about-gap`). The author's awards are in the structured data.

## 9.49.0 · 2026-12-31
A glossary of 32 terms.
- New page `/glossary`: every term by letter with its definition and topic, a search field, five topics and a row of letters. Search and topic are kept in the address (`?q=`, `?f=`).
- 32 new pages at `/glossary/<term>`, each with the direct answer first, question headings, tables, common questions, sources, the author and the date. The text of a term is one Markdown file in `src/data/glossary/`. Structured data: `Article`, `DefinedTerm`, `DefinedTermSet` and breadcrumbs.
- New components `<Article>` and `<TermList>`; tokens `--article-*` and `--z-sticky`.
- Every article opens with "In short" and explains with figures: charts, steps, comparisons, numbers, scales and files, written as fenced blocks in the Markdown (`src/data/figures.ts`, new component Figure). Tables, lists and common questions get the same style; on phones the rows of a table stack.
- Menus: the page you are on has a light gray background, the links at the bottom of the services menu have plain icons, and the "New" tag moved from Astro development to Website migrations.
- Links to the glossary: the footer under Resources, and words in the answers on the FAQ, website design and brand identity pages. `llms.txt` lists every term.

## 9.48.1 · 2026-12-31
- Services menu: a yellow "New" tag beside Astro development, on phones too (`badge` of a service in `src/data/services.json`).
- Both menus: the link to the process page is called "Our process" instead of "How we work".

## 9.48.0 · 2026-12-31
A work menu and a services menu in the header, and new pictures on the mobile app design page.
- Header: the navigation is now Services, Pricing, Our work, Company, Process, Testimonials, FAQs, Contact. Company is new and opens About us. The gray pill behind the links and the yellow dot under the open page are gone; the hover mark is light gray instead of white.
- The eyebrow above every page title is a light gray pill with a light border.
- Prices: beside the amount stand two small lines, "per project" over "four to six weeks", on every card of the pricing page and the service pages (`<Price>`).
- Pricing switch: 48px tall instead of 40, with less space at the sides.
- Header: "Services" opens a panel with the sixteen services in three groups (Design, Development, Growth), each with its icon and one short line, a yellow card for people who don't know where to start, and links to all services, pricing, process and reviews (`<ServicesMenu>`). It opens on hover, or with the small button beside the word; Escape closes it. While it is open the page behind the header dims softly (`--nav-menu-veil`). On phones "Services" opens the same list inside the menu.
- Header: "Work" opens a panel of the same kind (`<WorkMenu>`): pages about our work, the case studies with a small picture and their result, and one featured case with its picture. The photos load only when the panel opens. On phones "Work" opens the same list. The result line of a case is `line` in `src/data/projects.json`.
- Mobile app design: the six pictures of "What you get" are drawn again as finished interface cards, after references from Usman: a flow with colored heads, a settings window, a gauge with two cards, a list of soft rows, two message cards, a small dashboard. No phones, no tables. They show what every app has, never one product or one trade, with about 10% extended color beside 90% black, white, gray and yellow.
- "What you get" on every service page: no gaps between the numbered results, and the ones that are not open are a lighter gray.
- Lighter pages: the styles of a page's own parts are joined into one file at build time, 1 to 2 KB less per page and fewer requests. The parts of a product window moved from `visual.css` to `visual-window.css`, which only pages with such pictures load; `prose.css` and `motion-clip.css` load only where they are used; scripts for two homepage parts that no longer exist are gone.

## 9.47.0 · 2026-12-30
The four remaining design services get their own pages.
- New pages: `/services/product-design`, `/services/mobile-app-design`, `/services/motion-design` and `/services/pitch-deck-design`, on the same pattern as brand identity and website design, each with its own plan, steps, comparison, prices, questions and six pictures of its own.
- `<ServicePage>` holds the sections of a service page and their order; a page is now a data file and its pictures (`src/components/visuals/`). `<ResultVisual>` is the frame of a picture, and a page loads only its own six.
- The service rows, the footer and the related services link to the new pages.
- A text link that belongs to a section stands under the text at the top right, no longer at the end of the section (`<SectionHead link>`).
- Product and mobile app design: "What we fix first", and a plan that ends with "Handoff and build", where the build is marked optional (`optional` on a step of `<Schedule>`). The monthly cards are called "Ongoing product design" and "Ongoing app design".
- Motion design: "How we ship motion" takes the place of "What we make".
- Pitch deck design: "How it works" in five steps and a new section "Deck anatomy" with three example slides (`<DeckSlides>`).
- The 24 pictures of "What you get" on the four new pages are product screens. They are drawn like a dashboard from one kit (header, side menu, table, chart, canvas) with outline icons (`src/icons/ui/`), about 70% in black, white, gray and yellow and 30% in the extended colors. The mobile page shows them on phones (`Phone.astro`), and each page still loads only its own styles.
- Brand identity and website design: the same product header, outline icons and colors in their twelve pictures.
- Contact form: the two steps have an icon in place of their number.
- Logo strip: DBtune and Artisting are gone.
- Lighter pages: the styles of the service rows, the team reel and the number lists load only where they are used, about 2 KB less on every page.

## 9.46.0 · 2026-12-30
The brand identity and website design pages, rebuilt on one pattern for every service page.
- Both pages: "How it works" (`<StepTabs>`, picture on the right, four things you keep), "What you get" (`<ValueTabs>` with twelve pictures, `<ResultVisual>`) and "Four ways to get it" beside hiring, an agency and a freelancer (`<CompareTable>`).
- Order: work, how it works, what you get, compare, proof or checks, testimonials, prices, related services, questions. On the website page "Our process" follows the work, on the gray background.
- The introduction of both pages names the time and the price.
- Brand identity: "Inside a brand", the weeks row and the "What you keep" chips are gone, and with them `<DecisionTable>` and `<KeepList>`.
- Homepage: a new picture after "all" in the heading.
- Logo strip: with reduced motion the logos stand in rows under their label on small screens, instead of being cut at the edge.
- Lighter pages: a token that only one component reads travels with that component's styles, not with every page.
- 9.45.0 is recorded as an approved baseline.

## 9.45.0 · 2026-12-30
Prices in short on the pricing page, and new pictures at the top of the homepage.
- Pricing: four facts in one thin frame under the introduction (`<StatList strip>`), and the switch between one-time projects and subscriptions now stands on top of the price cards.
- Homepage heading: the Nexigence laptop after "build" and a person from the Workwize case after "all". "About Synq" shows the Aliando posters and the AI Penguin photo.
- Check marks on a gray background are a black check in a white mark (`<CheckMark tone="raised">`): the open service rows and the comparison table on the homepage. On white and black they stay light yellow.
- 9.44.0 is recorded as an approved baseline.

## 9.44.0 · 2026-12-30
A pricing page, and our own case pictures at the top of the homepage.
- New page `/pricing`: one-time projects and subscriptions behind a switch (`<TabSwitch>`), every offer with its price, time and contents and a dialog with how it works, what you get and the specialists on it (`<OfferCard>`), how a monthly plan works (`<TeamPlan>`), three working product windows for AI-native teams (`<AgentDemos>`), client reviews, the terms that every price includes, and nine pricing questions. Linked from the footer, the FAQ and the process page.
- Navigation: Pricing takes the place of Why Synq, whose section stays on the homepage.
- A UX audit costs $1,500.
- A landing page, designed and built, starts at $1,500 (was $2,500) on the pricing, website design and FAQ pages. On the website design page its card is now called Landing page.
- Check marks on every page: a dark gold check in a round light yellow mark, instead of yellow on dark gold. The check is larger (a 12px icon instead of 8px); the mark stays 16px.
- Homepage: the two pictures in the heading and the two in "About Synq" show client work (AI Penguin, Aliando, Nexigence) instead of stock photos.
- Faster builds: resized photos are kept between builds, on our machine and in the GitHub checks, which now run on eleven machines at once instead of five. A repeat build takes about 3 seconds instead of 77 and gives the same files.
- 9.42.0 is recorded as an approved baseline.

## 9.42.0 · 2026-12-30
One check mark everywhere, and week pills.
- A yellow check in a dark round mark (`<CheckMark>`) starts every item in an open service row on the homepage and every item in the pricing cards, and marks each "Yes" in the comparison table, whose other marks are round now too.
- The homepage services list is a new shared part, `<CheckList>`; its styles moved out of the page.
- Brand identity: the week above each step's name is a light gray pill.
- Brand identity: 32px above the week icons, instead of 16px.
- Brand identity: the decisions table has a gray header bar over light gray rows with white icon tiles, in a thin frame.
- Pricing cards: the line under the price takes two lines in every card of a row, and `tools/consistency.py` checks it.
- 9.41.0 is recorded as an approved baseline.
- **Lighter pages:** the form styles load only on the contact page, not on every page (about 1 KB less styles everywhere else). The form itself is unchanged.

## 9.41.0 · 2026-12-29
A new About page and a new home heading.
- Homepage: the heading is "Design, build and growth, all in sync." The share picture says the same. Between 1001 and 1200px it is heading-1 size, so it stays on two lines.
- About, redone: a collage of the team and client work (`<Collage>`), the name as a moving picture (`<SyncWave>`), where we work (`<LocationMap>`, `<LocationTitle>`), four principles (`<PointList>`), working with AI (`<FaceWall>`), working together, the team as a list (`<TeamList>`), reviews and related pages. The founder section and `<SyncTrack>` are gone.
- Three new client reviews on every page that shows reviews: WOD, KLUW and heyMia. Aliando joins the logo strip.
- Team portraits stand on light gray, also on the homepage.
- Process: the scroll fill of "What we believe" works in the built site again; the build had folded its timeline away.
- The review wall never drops the end of a review that closes with "!" or "?"; the build fails if a word is missing.
- Lighter loading: later collage pictures load just before their turn, the row of city pictures on the first press, and the drawings' scripts when they come close to the screen. Module preloading is off, so no page carries its helper.
- 9.40.0 and 9.40.1 are recorded as approved baselines.

## 9.40.1 · 2026-12-29
- Contact form emails read well to the client too, who sees them on a reply: the subject is "Your project inquiry to Synq: name" for a finished form and "Getting started with Synq: name" for one stopped after step 1. Row labels and the note are worded for both readers.

## 9.40.0 · 2026-12-29
The reviews page, and service pages under `/services`.
- New page `/reviews`: every client review in full on a wall with filters (`<QuoteCards>`, `<Filter>`), our review cards in three moving columns with Clutch stars (`<ReviewColumns>`), the case studies behind them and questions. The footer's Clutch rating opens it.
- Service pages open at `/services/website-design` and `/services/brand-identity`; the old addresses redirect. Every new service page goes there too.
- Wording on every page: the reviews are client reviews, and clients are B2B, SaaS, tech and AI companies. Workwize is a logistics SaaS company.
- `<ReviewCard>` can show stars in place of tags, `<Section>` can have rounded top corners, and the Work page's filter is a shared component.
- 9.39.0 is recorded as the approved baseline.

## 9.39.0 · 2026-12-29
Two service pages: `/website-design` and `/brand-identity`.
- Website design: the timeline of a build or a sprint on a grid of weeks or days (`<Schedule>`), recent sites, prices, client reviews, related services and questions.
- Brand identity: five steps with real client work and what the client keeps from each (`<StepTabs>`, `<KeepList>`), the decisions behind the Aliando brand (`<DecisionTable>`), recent brands, two brand sprints (`<PlanCards>`), results with client logos (`<ResultCards>`), reviews, related services (`<LinkCards>`) and questions.
- Both are linked from the footer, their rows on the Services page, each other and llms.txt; Website design also from the Process page.
- Prices on every page: Launch Sprint from $2,500, Website Build from $4,500, Ongoing partnership $5,500 per month (it was called Partner).
- Homepage, FAQ and Process describe client projects on any platform (Webflow, Framer or code), not only sites in Astro.
- Reviews: Wemade's full review with the client's photo and logo. ASCA and Spintr are removed from the logo strip.
- Full yellow pills are a lighter yellow. The logo strip loops without a gap.
- The extended palette (orange, blue and pink, 12 steps each) for the timeline and the "What you keep" chips.
- The AI Penguin pages picture no longer shows an agency credit in its footer.
- Lighter pages: the build leaves out the design tokens no page uses (the scales stay complete in the source), and the count-up script is part of the shared helpers.
- 9.38.2 and 9.38.3 are recorded as approved baselines.

## 9.38.3 · 2026-12-29
- Contact form: a finished form sends one email with every answer. Before, step 1 sent its own email first, which looked like an inquiry with details missing. A visitor who completes step 1 and then stops still reaches the inbox, once, as "Inquiry started". The page looks the same.
- Inquiry emails have readable labels in reading order, and the subject is "New inquiry".

## 9.38.2 · 2026-12-29
- Homepage numbers card on phones: the "+" circle beside the client photos stays round. The five circles are 32px there instead of 40px, so they fit.
- 9.38.1 is recorded as the approved baseline.

## 9.38.1 · 2026-12-29
- Comparison table on phones and tablets: the black Synq panel is placed on its grid column, so its content sits inside it at every width. Before, its position was worked out from the desktop columns and was off by up to 20px on phones.
- On phones each icon sits above its text, the row labels stay in place while swiping, and a swipe lands on a whole column.
- 9.38.0 is recorded as the approved baseline.

## 9.38.0 · 2026-12-28
Launch check of the whole site.
- Closing call to action: "Thirty minutes" instead of "Twenty minutes", as the booking page and Cal.com say.
- US spelling everywhere (optimization, inquiry, colors, center).
- Sharing: every case study has its own picture (1200 x 630, cut from its cover at build time) and is an `article`; every page names the picture's size and alt text.
- Structured data: every page carries the Synq organization record, so a search engine or AI assistant that reads one page knows who publishes it. The homepage has a `WebPage` with a date. Synq is an `Organization`; `ProfessionalService` is for a local business with a street address.
- Work page description names the clients.
- The 404 page finds its logos and drawings at any address depth.
- The contact endpoint answers 403 instead of an error when a sender hides its origin.
- The Claude-only page summary stays out of the live pages.
- `tools/seo_audit.py` checks that share pictures exist and that the 404 page has no relative paths.
- 9.37.2 is recorded as the approved baseline.

## 9.37.2 · 2026-12-28
- The Workwize logo icon in reviews is Workwize Blue (#217AF7), as in the client's own brand guide (`img/workwize-logo.webp`), instead of their dark blue.
- 9.37.1 is recorded as the approved baseline.

## 9.37.1 · 2026-12-28
- Client logos in reviews stand in a rounded tile (24px, 8px corners) instead of a circle. The logo icon sits in the middle with the same margin for every client.
- Logo files and drawings carry their content's hash in the address. Cloudflare lets browsers keep them for four hours, so after 9.36.0 a returning visitor saw the old, uncentered icons run over the edge of the circle.
- 9.37.0 is recorded as the approved baseline.

## 9.37.0 · 2026-12-28
- Positioning: Synq says what it is, a design, engineering and growth partner for AI and tech startups, instead of listing what it designs. Homepage hero, statement and questions, About, Work, Services, FAQ, page titles and descriptions, structured data, llms.txt and the share picture.
- Homepage hero pill: no dot. "Q1 2027" stands in a yellow chip.
- Clutch stars are red, the red of Clutch's own logo: new component `<ClutchStars>` on the homepage, the contact page and in the footer.
- "What it leads to" on the Process page: icons on white tiles (`<IconTile raised>`).
- Favicon and home screen icon have their content's hash in the address, so browsers fetch a new one at once.
- 9.36.0 is recorded as the approved baseline.

## 9.36.0 · 2026-12-28
- Process page: eight questions instead of twelve.
- Homepage case cards: the client's photo is 48px instead of 56 and the name 18px instead of 20. The review strip keeps its sizes.
- Client logo circles: every icon is centered on its center of mass and keeps the same margin to the circle. Icon and circle are one box, so they cannot drift apart. The company name stands 4px from the circle instead of 8.
- 9.35.0 is recorded as the approved baseline.

## 9.35.0 · 2026-12-28
- "Trusted by teams at": all logos are the same quiet grey again and turn black on hover. Original colors are for reviews.
- Reviews: `<ClientLogo>` is the icon of the client's logo in a circle of one size, then the company name in our own type. The same in the review strip, the testimonials and the homepage case cards.
- Logo files are revalidated on every visit. A visitor's browser could keep last week's white Compound and AI Penguin logos for days after they changed.
- Team figures on the homepage are cards with an icon pill: new component `<StatCards>`.
- The 80/20 strip fills from the left when it comes into view while its figures count up, then its stripes keep moving.
- Process page: six more questions, twelve in all.
- Process page: the five layers are flatter, so the drawing is about a third less tall. "Step by step" starts 192px under the beliefs again, as a new chapter.
- `tools/check.py --part=NAME`: GitHub runs the five parts of the suite side by side instead of one after another.
- 9.34.0 is recorded as the approved baseline.

## 9.34.0 · 2026-12-28
- Process page: more space under the "Step by step" header and less under "How we work inside"; both now use the new `--space-content-gap-lg`. The list of five layers is centred on the drawing beside it.
- Step panels are back to six columns, with the drawings at 87.5% inside them. On phones the drawings fill the panel.
- Sections on the same white background are 128px apart on the Process page, instead of 192: `<Section space="continue">`.
- "What we believe" stands in two lines: `<AsideSplit columns="wide-aside">` gives the title and the list six columns each.
- Favicon, home screen icon and web app icons: the dark gold "S" on yellow.
- "Keep exploring" has its own id: it shared `explore` with the second step, so links to it could land in the wrong place. The search audit now fails on duplicate ids.
- 9.33.0 is recorded as the approved baseline.

## 9.33.0 · 2026-12-28
- Process page hero: the six platforms stand in two staggered rows and the drawing goes through the steps by itself. The current platform rises and shows its name and dates; the others are quiet. The drawing sits on its own grey panel under the text and the buttons.
- Step drawings on the Process page are a column smaller, and the scroll draws them: each one follows how far its step has been read, forwards and back, and is complete before the next step starts. New `loop="scroll"` on `<Art>`.
- The Claude design system carries the styles of every component; `gen_tokens.py` stops when one is missing.
- 9.32.0 is recorded as the approved baseline.

## 9.32.0 · 2026-12-28
- Process page, second version: a centered hero with the six steps drawn on top, six beliefs with their reasons, five layers, results with icons, a "Keep exploring" section and questions about AI. More space between the sections; smaller step names and result numbers.
- Illustrations redrawn in outlines, with more detail, on one clock per drawing. While the six steps scroll, the picture stands still and changes with the step.
- New component `<LinkRows>`: pages to read next, each with an icon.
- New component `<PageTitle>`: the title of every page except the homepage stands in two lines of nearly the same length. Work, Services, Contact and the case study pages have slightly shorter titles for it; cards and search titles keep theirs.
- Pills on a white background are light grey everywhere.
- New favicon, home screen icon and web app icons from the Synq "S".
- 9.31.0 is recorded as the approved baseline.

## 9.31.0 · 2026-12-28
- New case study `/projects/nexigence`: research, identity, guidelines and Webflow website for Nexigence AI, on the case study template. Its Work card opens it and is no longer "Coming soon".
- New testimonial from Ash Philips, Managing Director of Cloudwiise, with photo and logo.
- Client logos show their original colors everywhere. On black panels, Compound, Workwize, AI Penguin and Nexigence use a version with light lettering (`img/logos/*-on-dark.svg`) instead of a white filter.
- Sid D.'s title is "Co-Founder and COO".
- 9.30.0 is recorded as the approved baseline.

## 9.30.0 · 2026-12-28
- New page `/process`: six steps from the first call to a site the client's team can run, each with what AI does, what people do and what the client gets; six working rules, the four layers behind the work, results and questions. The Process menu item opens it from every page; the FAQ and the footer link to it.
- New components: `<Art>` with eight animated illustrations drawn in code (`src/lib/iso.ts`), `<ProcessStep>`, `<StatementList>`, `<LayerList>`. The drawings move only on screen, one button pauses them all, and with reduced motion they show the finished picture.

- 9.29.0 is recorded as the approved baseline.

## 9.29.0 · 2026-12-28
- Work page: seven projects. Compound, Workwize, AI Penguin and Aliando open their case studies; Les Ramettes, Capmad and Nexigence AI are marked "Coming soon" and have no link (`<ProjectCard>` without an `href`). Spintr, ASCA Technologies, DBtune, 89transfers and Artisting, which had stock pictures, are gone. Filters and their counts come from the data.
- Nexigence AI: the full review from Sid D., word for word, and the company's logo.
- The SafeWorks review is removed: the company is not a client.
- Salman Saleem is no longer in the team row, which now has five people; the homepage figure says 5 senior team members.
- The footer and search data link to Synq's own LinkedIn, X and Instagram accounts.
- AI Penguin is no longer called Series A. Usman's title is "Founder and design engineer".
- 9.28.0 is recorded as the approved baseline.

## 9.28.0 · 2026-12-28
- Menu: Work, Services, FAQ and Contact open their own pages from everywhere, the homepage included. Testimonials, Why Synq and Process stay homepage sections. The items live once in `src/data/nav.ts`; FAQ and Contact mark their menu item as current.
- Services sections: headings take exactly two lines on desktop. The split section head gives its title 8 of 12 columns (was 7) and stacks from 1200px (was 900). "A brand your market remembers." became "A brand people remember.", the one line that could not fit.
- Homepage case card pills say who the client is (stage, business model, market), as on DesignMe, instead of what we did (`<CaseTags>`).
- Homepage numbers show our own projects and real clients instead of stock pictures.
- Nexigence AI's reviewer has their photo wherever the review appears.
- Booking calendar: the same 40px above it as at its sides. The testimonials label "Stage" reads "Industry" where it shows an industry.
- Case study quotes: the client's photo fills its frame (it had been 20px in a 56px frame since photos were added); `tools/consistency.py` checks it.
- 9.27.0 is recorded as the approved baseline.

## 9.27.0 · 2026-12-28
- One text link everywhere: a 1px underline that retracts on hover, in black, turning Dark Gold. The site had several versions: `.link`, `.link-inline`, separate rules for policies, FAQ answers and accordions, and grey "Syncs with" links on the services page. `.link-inline` is gone; `.link` works inside sentences and across lines.
- "See work" beside the hero numbers and the "Work" breadcrumb on the case studies use it too; "See work" loses its arrow, as the brand rules ask.
- `tools/consistency.py` checks every text link on every page, so a second style fails the build checks.
- 9.26.0 is recorded as the approved baseline.

## 9.26.0 · 2026-12-28
- Photos are sharp again. The project pictures had been scaled down and compressed twice; they are now the full-size originals (up to 2760px wide), resized at quality 88 with full colour detail (was 78).
- Resized photos carry a content hash in their name. `img/w` is cached for a year, so a changed photo used to keep showing its old copy to returning visitors.
- Hero slides use landscape pictures at least 2000px wide: the AI Penguin and Aliando websites on a laptop replace two pictures that were too small for the slide.
- Services page: every service and deliverable has a solid icon in a small tile (`<IconTile>`, Phosphor Icons, MIT), the pictures are our own project work instead of stock, and Brand identity comes first, with an animated case thumbnail (`<MotionClip>`).
- The homepage service lists have no dots.
- The site no longer names the founder's other studio: in reviews its name is replaced by "they" or "them", and ratings say "for our founder's projects". The footer's "See all reviews" opens our own reviews.
- The page weight limit is 560 KB on phones and 620 KB on desktop (was 520 and 540), to make room for the sharper photos; load times stay within their limits.
- 9.25.0 is recorded as the approved baseline.

## 9.25.0 · 2026-12-28
- Homepage case cards are Workwize, AI Penguin and Aliando, in that order; Compound keeps its case study, its place on the Work page and its review. The hero slides follow the same list and order.
- The Aliando card shows two results from its case study, because there is no published review from Aliando (`<StatList panel>`).
- "How startups work with us" shows people from our projects: Workwize at work, Aliando's team and the Workwize team.
- 9.24.0 is recorded as the approved baseline.

## 9.24.0 · 2026-12-28
- Pictures inside cards have 16px of space on every side (was 8px): the homepage case cards, the open "How startups work with us" and testimonial cards, and the Work page cards. Text beside or under them keeps its place.
- Pictures in cards have no border; 9.23.0 had added a hairline.
- New hero slides: the Compound app, the AI Penguin street poster, the Workwize posters and the Aliando billboard. No homepage section repeats a hero picture, so the Compound testimonial now shows the billboard. The hero scrim ends at the numbers card, which keeps captions readable, and a slide can move its crop up (`focus` in `src/data/hero-cases.ts`).
- "From teams we've worked with": each card holds the full review, cut at four lines with a "Read more" button (`src/scripts/lib/review-strip.ts`). The strip pauses while a review is open.
- Client logos beside the reviewers in that section (`<ClientLogo>`): Compound, Workwize and AI Penguin. The others show the company name until we have their logos.
- Service pills in the testimonials and on the case studies share one set of solid icons (`<ServiceTags>`, `src/data/service-icons.ts`).
- The first words in the awards row are semibold.
- The preloaded hero picture names the same sizes as its `<img>`, so it is downloaded once. The script budget is 10 KB (was 8): "Read more" adds 1.5 KB.
- 9.23.0 is recorded as the approved baseline.

## 9.23.0 · 2026-12-27
- The homepage hero slideshow shows our real case studies: Compound, AI Penguin, Workwize and Aliando, one slide each, in place of five sample pictures. Design and behaviour are unchanged. Slides live in `src/data/hero-cases.ts`, which the captions, the slide buttons' labels and the desktop preload all read.
- Homepage case cards: the picture has 8px of space on every side, as on the Work page, and the title and paragraph share one text width in all three cards. Titles in cards fill the text column instead of being balanced, which gave each card its own width.
- One system for repeated things. Section text under a title is 16px everywhere (three were 18px). The team section uses the standard section head and its 48px gap (was 96px). Cards sit 16px apart everywhere (some were 12px). The picture in the open "How startups work with us" card is inset like every other card picture. Every numbered row list starts with the same line. Webflow to Astro no longer doubles the space under two section heads and card titles: a nested `.stack` or `.cluster` inherited its parent's gap, fixed in `composition.css`.
- New check `tools/consistency.py`: compares every repeated block with its siblings, as rendered, on every page at five widths. It runs in `tools/check.py`, so in CI too.
- Only the first hero slide and the next one are downloaded; the homepage is about a fifth lighter.
- 9.22.0 is recorded as the approved baseline.

## 9.22.0 · 2026-12-27
- One gap between every eyebrow and its heading (16px), and one eyebrow size (14px), on every page. Page rules for paragraphs were overriding both on the case studies and the homepage FAQ, and split headings were pushed down at tablet widths. New check: `tools/rhythm.py` measures them in the browser on every page and fails on any other value.
- Every pill has a light border: tags, badges, filters, form choices and the labels on black.
- Case studies: the title is the size of a section heading, the service pills are smaller with a line icon each, and Workwize shows its own color image in place of the five swatches.
- Homepage cases: no logos on the images, client reviews at 16px, more space between the rows.
- "From teams we've worked with": 16px quotes, four lines at most, always a word-for-word part of the review.
- Homepage services have their own copy (`src/data/home-services.ts`).
- The Work page's address is `/projects`; `/work` redirects. Its cards have no logos on the images.
- The team is the real team from Outcraft, with portraits, titles and labels. The row stands still, starts on the heading's left edge and moves only by drag, swipe, scroll or arrow keys (`src/scripts/lib/drag-scroll.ts`).
- New pictures in "How startups work with us".

## 9.21.0 · 2026-12-27
- Homepage services are back in their approved layout (name, summary and tags, opening to three pictures and a list), now with the six services and pictures from our case studies. `layout="wide"` and the `--service-wide-*` tokens are gone.
- Reviews are word for word and in full, as published by Outcraft, with the reviewer's own portrait where there is one (`photo` on `<Avatar>`). The review in a homepage case card is semibold.
- Homepage case cards, testimonials and "How startups work with us" show real project pictures and facts. The Spintr testimonial, which had no review, is replaced by Nexigence AI.
- Project dates agree everywhere: Compound 2022 to 2026, Workwize 2024, AI Penguin 2025.
- 9.18.0 and 9.20.0 are recorded as approved baselines.

## 9.20.0 · 2026-12-27
- Homepage case cards show the project's dates at the top right (from the case study data) and the client's own review in place of the number strip.
- Homepage services are six numbered rows (custom development, brand identity, websites, product design, motion and video, website migrations), the first open. An open row pairs a real project image with a summary, a bulleted list and a link to that service. The names, summaries and lists come from the Services page data.
- New: `<ReviewCard>` (shared by the review strip and the case cards, `panel` variant) and `layout="wide"` for `<ServiceShowcase>`. The homepage's own services list, its styles and its script are gone.

## 9.19.0 · 2026-12-27
- Every button has a raised surface: a thin border darker than its fill, a soft fill from light to dark, and a light line inside the top edge. It covers black, white and outline buttons, the ones on black sections, the menu button and the review arrows. New tokens: `--effect-raised-dark`, `--effect-raised-light`, `--ring-bevel-dark`, `--ring-bevel-light`.
- The yellow dot is gone from every button; `<Button>` no longer takes `dot`.

## 9.18.0 · 2026-12-27
- The website's font is Messina Sans (was Geist), self-hosted, in light, regular and semibold. The family has no medium, so names and other emphasis are semibold: `--font-weight-medium` is now `--font-weight-semibold` (600).
- Text widths (`--measure-*`) are restated for the new font, whose zero is narrower, so columns and line breaks stay where they were approved.
- The font is licensed and this repository is public, so its files stay in a private repository and `tools/fonts.mjs` loads them at build. Without access, a build other than production uses Geist.
- Font budget is 60KB (was 32KB): three separate weights replace one variable file.

## 9.16.1 · 2026-12-27
- Homepage work section: picture and text are now equal halves on every case card (the text was the wider side), and case titles set in two lines on desktop.
- Homepage testimonials: the review strip is back under the stories, in its approved design, with real reviews only. Three more real reviews from Outcraft's Clutch profile (Nexigence AI, SafeWorks, Wemade) join the three already used, on the homepage and Services.

## 9.16.0 · 2026-12-27
- The design system's scales are designed, not collected from the pages. Spacing: 14 steps and 10 fluid pairs on a 4px grid (was 70 values). Sizes: 25 steps and 11 fluid sizes (was 57). Corners: 4, 8, 12, 16, 24 (was 9). Line heights: 5 (was 8). Shadows: 3 levels and named rings (was 22). Motion: every page uses a named role. Text widths in steps of 8 characters.
- New rhythm roles: `--space-heading-gap`, `--space-title-gap`, `--space-content-gap`, `--space-card-gap`. The same gap follows the same kind of heading on every page.
- Every text style carries its size, line height and tracking together.
- Buttons come in two sizes (48 and 40px), tags in three (24, 32, 40px), and all card corners are 24px outside and 16px inside.
- Headings balance their lines, so no single word is left alone on the last line.
- The lint fails on any step outside these scales.

## 9.15.0 · 2026-12-27
- One type scale for the whole site: 10 sizes instead of 36. Text moves in 2px steps (14, 16, 18). Headings sit on a 4px grid (20, 24, 32, 48, 60, 72, 88 on desktop) and snap to a multiple of 4 at every screen width.
- Every section heading is the same size, on white and on black. Headings inside a section are one step smaller.
- Roles are `display`, `heading-1` to `heading-6`, `lead`, `body`, `caption`. Removed: `display-xl`, `display-sm`, `heading-1-compact`, `heading-1-wide`, `body-lg`, `body-sm`, `label`, `micro`, `button`.
- The lint fails on any size outside the scale.

## 9.14.0 · 2026-12-27
- New case study: Aliando (`/projects/aliando`), with a card on Work (9 projects).
- Case studies show every image of the project inside the existing case study layout: Workwize 35, AI Penguin 27, Aliando 26, Compound 3. Workwize and AI Penguin gain an Applications section.
- `<CaseStudy>` takes `images` (rows of one or two) for each section. Compound moved onto it, copy and layout unchanged. Its stock pictures are replaced by the real project images, also on its Work card.
- Fixed: the initials in the Workwize and AI Penguin quote cards had lost their tile; the Work page's structured data listed no case studies.

## 9.13.1 · 2026-12-27
- The contact form delivers enquiries by email through Cloudflare, with no key to store: the endpoint hands each one to the `contact-mail` Worker (`workers/contact-mail/`) through a service binding. Mail is sent from `enquiries@forms.synq.design`, and replies go to the person who wrote. Setup is in `docs/deployment.md`.

## 9.13.0 · 2026-12-27
- Homepage work section: three cases (Compound, Workwize, AI Penguin), each opening its case study. The text panel is the wider column on every card; before, only cards with the picture on the right had it. Headings wrap at the same width, so the cards are the same height. Spintr moved to the "Also" line.
- The Compound picture opens its case study instead of the contact form.

## 9.12.0 · 2026-12-27
- Positioning: Synq is the design, engineering and growth partner for startups, with design, engineering, growth and AI in sync. Updated in the homepage intro, statement, team eyebrow and FAQ, the footer line, the FAQ page, page titles and descriptions, structured data, the share image and `llms.txt`. The headline and the About page are unchanged.

## 9.11.0 · 2026-12-27
- New page `/webflow-to-astro`: when to move and when to stay, what is rebuilt, process, price, questions and sources. Linked from the migrations service and the FAQ; the navigation is unchanged.
- Placeholder reviews ("Doe" names, "Series X", "00 to 00 employees"), stock portraits beside review names and placeholder addresses removed. Reviews are now three real ones, quoted word for word and credited to Outcraft.
- Components: `<Avatar>` (initials) and `<LineList>` added; `<ReviewStrip>` moved off the homepage; `<TeamReel>` shows the role for members without a confirmed name.
- Fixed: with reduced motion on, the homepage intro text, its buttons and the slideshow stayed invisible.
- Contact endpoint: can deliver through Cloudflare Email Service (`CF_EMAIL_TOKEN`, `CF_ACCOUNT_ID`, `CONTACT_TO`).

## 9.10.0 · 2026-12-27

- **Two full case studies:** Workwize (`/projects/workwize`) and AI Penguin (`/projects/ai-penguin`), with real project images, facts and verbatim client quotes from Usman's Outcraft case studies. The copy is new. Article and BreadcrumbList JSON-LD come from the same data.
- **Addresses:** case studies live at `/projects/<company>`. Compound moved from `/case-compound` to `/projects/compound`; the old address redirects (301), and `/projects` leads to `/work`.
- **Component:** `<CaseStudy>` renders a case study from `src/data/case-studies.json` with the existing case study styles. Client logos in its quote card are shown in white.
- **Links:** the Workwize and AI Penguin cards on Work, "More work" and the homepage open the case studies. The Work cards show real project images.

## 9.9.1 · 2026-12-26

No visual change.

- **Search:**
  - The organization logo in the structured data now exists (`/logo.png`); it returned 404.
  - The founder is one linked entity across the site.
  - Work, Contact and Intro have structured data, and the social descriptions of Work, Contact and Intro are their own.
  - Meta descriptions over 160 characters are shorter (home, about, services, FAQ).
  - The sitemap's `lastmod` is each page's own content date instead of the build date.
  - `llms.txt` links to pricing that exists, lists the Compound case study and says which Synq this is.
- **Tools:** `tools/seo_audit.py`, part of `tools/check.py`, checks metadata, canonicals, structured data, links, sitemap, topics and visible placeholders.
- **Docs:** `docs/search-and-content.md` and `src/data/search-map.json`.

## 9.9.0 · 2026-12-27

- **About page redesigned** around one idea: Synq means one team in sync. The page:
  - opens with "Synq, as in sync.";
  - draws the usual four-vendor, three-handoff path above Synq's one continuous track;
  - shows the homepage figures on Mist;
  - introduces the founder with his real portrait, story and credentials (2× LogoLounge, Gardner Design Iconic Branding, Behance curated galleries, 100 Tech Heroes of Pakistan 2026);
  - covers how we work, the first two weeks as a numbered sequence, where AI helps and where a person decides, and the two time zones;
  - closes with the call to action.
- Stock portraits used as team photos, the placeholder roster and the placeholder reviews are gone from the page.
- **System:**
  - Sync track (`<SyncTrack>`) and Stat list (`<StatList>`) added, with component tokens, specs and Claude design system cards.
  - `--grid-cols-1` added.
  - Photo scatter and Team list removed with their tokens (no page used them any more).

## 9.8.0 · 2026-12-27

- **About page rebuilt** on the designme.agency/about-us structure, in Synq's language:
  - the hero with tilted team photos around a centred headline;
  - the stats band and a large statement;
  - "Based in Islamabad, working with startups worldwide.";
  - How we work and Team culture as hairline rows;
  - "A team that builds with AI", with photos, "What stays human" tags and four cards (tools, agents for your team, our own site, people sign off);
  - the people behind Synq as a roster;
  - Work in motion as numbered rows on Mist;
  - a statement on black;
  - the closing call to action.
  Office photos from the reference are left out: Synq has no real studio photos yet.
- **System:** Photo scatter (`<PhotoScatter>`), Row list (`<RowList>`) and Team list (`<TeamList>`), with component tokens, specs and Claude design system cards. Team data gains `href` for profile links.

## 9.7.0 · 2026-12-26

- **About page** (`/about`), modelled on designme.agency's About page in Synq's language:
  - the hero ("One senior team." with "Design, engineering, growth and AI in sync.");
  - the homepage stats;
  - who we are;
  - the founder, with his photo, story, awards, LinkedIn and Behance;
  - four working principles;
  - AI at Synq (what AI does, what stays human, what you keep);
  - the team reel on black;
  - working with Synq;
  - testimonials;
  - the closing CTA.
  Content is in `src/data/about.json`, using facts from the approved site, the FAQ and Usman. AboutPage, BreadcrumbList and Person JSON-LD are generated from that data.
- **Footer:** Studio now lists About after Services. Visible on every page; see exceptions.
- **Services:** the reviews section has a proper section header (Testimonials, "What founders say. About working with Synq."). Service row names are one step smaller: `--service-name-*` now follows `text-heading-5` (36px to 26px at desktop).
- **System:** Team reel (`<TeamReel>`, `css/components/team-reel.css`, `--team-reel-*` and `--team-card-*`), extracted from the homepage with data in `src/data/team.json`; the homepage uses it, pixel-identical. `<SectionHead inverse>` / `.section-head--inverse` for black sections.

## 9.6.0 · 2026-12-26

- **Services:** the proof strips are removed from all three practices. The homepage testimonial cards ("More from the teams we work with", with the Clutch link) now follow the service sections.
- **Component:** the Review strip (`<ReviewStrip>`, `css/components/review-strip.css`, `--review-strip-*` and `--review-card-*` tokens) is extracted from the homepage, with data in `src/data/reviews.json`. The homepage now uses it too, and its old `.rvw`, `.rq` and `.rc` page rules are gone. The homepage is pixel-identical at five widths.

## 9.5.0 · 2026-12-26

- **Services showcase:** each practice is now an accordion list beside a sticky image stage. The list is a white card of numbered rows (number, name, plus toggle). An open row shows the summary, tags, "What we deliver", the price or timing, a "Plan your…" button and "Syncs with" links, and the stage shows that service's image and name. One row is open per practice (the first by default). Deep links and in-page links open their row instantly and scroll to it. On phones the stage hides and each open row shows its own image.
- **FAQs use the homepage layout and accordion** on the FAQ page and the services page. The aside (topics or heading, then the contact card) takes columns 1 to 4 and sticks; the questions take columns 6 to 12. Measured: the columns match the homepage exactly on both pages. Answers stay in the page for search; FAQPage JSON-LD is unchanged.
- **Hero heading:** "and AI. All in sync." sits on the second line (text-style variant `.headline-inline`).
- **System:** `<AccordionList>` (the accordion from data, with ids, `aria-controls`, labelled regions and list and link styles in answers). The `.aside-split` / `<AsideSplit>` composition primitive. `<ServiceShowcase>` with `<Service>` rows. `.headline-inline`. Closed accordion panels are now `inert`, and `#id` links open their accordion item on every page.
- Approved pages: pixel-identical to 9.1.0 at five widths.

## 9.4.0 · 2026-12-26

- **Services index:** back to three cards (Design, Development, Growth); the AI card is removed.
- **Practice sections rebuilt** on the homepage services language. Each practice is a Mist band: the headline, then expandable rows. Collapsed, a row shows the name, summary and tags. Open, it shows a three-image mosaic beside the deliverables, a real price or timeline, "Syncs with" links and a "Plan your…" button. A raised proof strip closes each practice with a real result.
- **Hero:** the heading breaks after "growth"; the sub text breaks before "so every launch". The sub text breaks before "so every launch" (two lines from 620px up).
- **Component:** Service is now an expandable row: a heading button with `aria-expanded`, an inert closed panel, one open row per list, `#id` deep links, and every row open without scripts. Its previous split and stacked layouts are replaced. Section gains `tone="muted"` (Mist).
- Approved pages unchanged.

## 9.3.0 · 2026-12-26

The services page carries the Synq positioning: design, engineering, growth and AI kept in sync by one senior team.

- **Hero:** "Design, engineering, growth and AI." with "All in sync." in grey, the site's headline device. The sub text is two lines from 768px up (the page widens the page header's lede measure to `--measure-2xl`).
- **Index:** four parts. The three practices, plus AI, which runs through them (AI and agent interfaces, AI MVP cleanup, SEO and AEO, AI workflows).
- **Practice sections rebuilt:** the full-width headline, then a sticky column beside the rows with the practice's services and one real result: Workwize $13M Series A for Design, Compound Real Estate Bonds +58% investors for Development, AI Penguin +50% engagement for Growth. Rows use the new stacked Service layout, and each row links the two services it syncs with.
- **Removed:** the Ways to work, Process and Work sections. Pricing stays in the FAQ answers and on the website rows.
- **Component:** Service gains `layout="stacked"` and `syncs` ("Syncs with" links), with a `--service-syncs-link-color` token.
- Meta, Open Graph, JSON-LD and `llms.txt` carry the positioning. Approved pages are unchanged.

## 9.2.0 · 2026-12-26

Synq now offers design, build and growth services. A services page, built from the design system.

- **Services** (`/services`): 16 services in three practices, Design, Development and Growth. The names and order are the ones in the approved footer. Each row has a summary, tags, deliverables, a real price or timeline where one exists, and a call to action. The page also has the three engagements (Launch Sprint, Website Build, Partner), the four-step process, three case studies, six FAQ answers and the contact card. Content comes from `src/data/services.json`, and the FAQ answers come from `src/data/faq.json`. WebPage, BreadcrumbList and OfferCatalog (Service) JSON-LD are generated from the same data.
- **Footer:** each service link goes to its row on the services page (`/services#webflow-development`), and Studio > Services goes to `/services`. Before, they opened the nearest homepage service row. `#svc-*` deep links on the homepage still open a row.
- **Components:** Contact card (`<ContactCard>`, `css/components/contact-card.css`) is extracted from the homepage FAQ. It is now on the homepage, the FAQ page (under Topics) and the services page. Service (`<Service>`, `css/components/service.css`) is the row language of the homepage services list, made static. There is also a `linkedin` icon. Specs and Claude design system cards for each.
- **Fix:** `<SectionHead>` now renders the structure its CSS expects: the eyebrow above `.section-head`, with the title and lede as direct children. Before, its split layout could not place the title. It was unused until now.
- **Fix:** on the homepage FAQ, the email link turns Dark Gold on hover, like every other text link. A page rule had kept it black.
- Approved pages: no pixel differences from 9.1.0 at five widths.

## 9.1.0 · 2026-12-26

New pages, built entirely from the design system.

- **FAQ** (`/faq`): 24 answer-first questions in six topics (about, pricing, timelines, websites and AI search, ownership, AI MVP cleanup), from `src/data/faq.json`, with WebPage, BreadcrumbList and FAQPage JSON-LD generated from the same data and a visible "updated" date. Facts come from the approved site; outside figures link their sources.
- **Privacy policy** (`/privacy`) and **Terms of use** (`/terms`), written from how the site actually works (no cookies or trackers of our own, the two-step form, Cal.com booking, Cloudflare hosting).
- **Components:** Q&A list (`<QaList>`, `css/components/qa.css`), Prose (`<Prose>`, `css/components/prose.css`), the `<LegalPage>` shell, and the `.center` composition primitive. Specs and Claude design system cards for each.
- Footer links to `/faq`, `/privacy` and `/terms` now resolve; `/guides/startup-website-cost` redirects to the FAQ answer on startup website cost. `llms.txt` lists the new pages.
- Existing pages unchanged.

## 9.0.0 · 2026-12-26

Production engineering. The approved design is unchanged: zero layout difference at five widths; photos differ only in resampling.

- **TypeScript.** All behaviour moved from `js/*.js` to strict TypeScript in `src/scripts/`, bundled by Astro as deferred modules, with typed DOM helpers (`src/scripts/lib/dom.ts`) and the cal.com loader isolated in `src/scripts/vendor/`.
- **CSS delivery.** Stylesheets are imported instead of linked: one shared hashed stylesheet for every page (22 KB gzipped, cached site-wide) plus one page stylesheet, instead of 24 requests. The cascade-layer order is declared inline first in the head. Components import their own CSS.
- **Fonts.** Geist self-hosted (two variable woff2 subsets, preloaded, `font-display: swap`); no Google Fonts request.
- **Images.** Resized WebP variants with `srcset`, measured `sizes`, intrinsic dimensions, lazy loading below the first screen and `fetchpriority="high"` on the likely LCP image (`tools/image_plan.py`).
- **Contact form works.** `functions/api/contact.ts` validates, filters bots, and delivers each lead by email (Resend) and/or HubSpot; the page posts to it.
- **Production build.** Clean URLs (`/work`), generated `sitemap.xml`, Content Security Policy and security headers, long-lived caching for hashed assets. `SITE_TARGET=artifact` builds the Claude artifact copy.
- **Quality gates.** Strict type check, responsive sweep (every page at every width from 280 to 1920px), performance budget (`tools/budget.json`), all in `tools/check.py` and CI. Test tools now serve the site over HTTP with the production headers.
- **Tokens** exported in the W3C Design Tokens format (`tokens/synq.tokens.json`, `tools/dtcg.py`).
- **Docs.** `docs/architecture.md`, `docs/deployment.md`, `design-system/content.md` (voice, labels, errors, do and don't), deprecation policy.
- **Naming.** Intro booking states renamed to `is-ready` and `is-failed`.
- Measured (lab, gzip): mobile contact 274 KB to 99 KB, work 472 KB to 428 KB; mobile LCP better on every page (home 640 ms to 364 ms).

## 8.0.0 · 2026-12-26

Colour rebuilt the way leading systems structure it (Radix Colors, Vercel's Geist): complete 12-step scales where the step number is the job.

- **Scales.** `gray`, `yellow` and `red`, each 12 steps with an alpha twin (`gray-a1`...`gray-a12`), plus `black-a` and `white-a` overlays at fixed opacities (5 to 95%). Steps 1-2 backgrounds, 3-5 component backgrounds, 6-8 borders, 9-10 solid colour, 11-12 text, in every scale.
- **Brand anchors** stay exact: gray-1 white, gray-2 Mist, gray-12 black, yellow-9 Bright Yellow, yellow-12 Dark Gold, red-11 error red.
- **Replaces** the 7.0 tone grid (`ink-`, `chalk-`, `glass-`, `mist`, `gray-925`, `gray-050`, `yellow-300`, `gold-900`, `red-600`). Roles are unchanged; CSS still uses roles only.
- **Lint** checks every scale is complete (12 steps), each step is a clear step from the last (dE of 1.0 or more, the closest pair in Radix gray), alpha twins render their solid step on white, overlays keep the standard opacities, brand anchors are exact, and steps 11-12 pass 4.5:1 on steps 1 and 3.
- Visual change: at most 8/255 on any pixel; DOM and layout unchanged.

## 7.0.0 · 2026-12-26

Colour on a scale, a CSS architecture for every future page, and a site ready for production.

- **Tone grid for colour.** Neutrals now sit on a grid like 4px spacing: each step is named by the tone it renders (CIE L*, 0 black to 100 white) in steps of 5. `ink-NNN` is black alpha on white, `chalk-NNN` white alpha on black, `gray-NNN` opaque grey; glass and yellow tints use opacity in tens. Contrast is readable from the names: a tone distance of 55 passes AA text, 40 passes large text and UI. `--color-gray-50` is now `--color-mist`. The lint fails on any step off the grid.
- **Cascade layers.** Every stylesheet sits in `@layer tokens, base, composition, components, pages, utilities` (CUBE CSS). Later layers win whatever the specificity.
- **Composition primitives.** `.section`, `.stack`, `.cluster`, `.row`, `.grid-auto`, `.switcher`, `.flow` with tokens, and Astro components `<Section>`, `<Stack>`, `<Cluster>`, `<AutoGrid>`, `<Switcher>`. New pages are composed from these and need no page CSS; the template and 404 page are built that way.
- **Utilities layer** for `.sr-only` and text colour helpers.
- **Production.** 404 page, favicon, touch icon, Open Graph image, `robots.txt`, `sitemap.xml`, security and cache headers (`_headers`), redirects. The case-study canonical URL now matches the served file (`/case-compound`).
- Visual change on existing pages: at most 4% on any pixel (10/255); no layout change.

## 6.0.0 · 2026-12-25

Colour, curated the way mature systems do it: every step has a job.

- **Tints:** black 15 steps to 8, white 10 to 7, yellow 5 to 3. Neighbouring steps are clearly different: about double at the light end (3, 6, 12, 20, 30%), 15 points or more above (55, 70, 90%).
- **Greys:** 5 to 3 (Mist, one step darker, near-black).
- **Roles:** 49 to 44; duplicates merged, the unused one removed.
- **Guard:** `tools/lint_tokens.py` now fails on near-duplicate colours.
- **Docs:** `foundations/color.md` explains each step's job; the Claude design system lists brand colours, then roles, then the tint scales.
- Visual change: at most 5% on any pixel; no layout change.

## 5.0.0 · 2026-12-25

The design system now ships as code components, is checked for accessibility, and enforces itself on every push.

- **Astro components.** The site is built with Astro from `src/`: a page layout, 15 components (TopBar, SiteHeader, MobileNav, SiteFooter, PageHeader, Cta, TrustStrip, ProjectCard, Button, TextLink, Eyebrow, SectionHead, Card, Tag, Icon), an icon set of 14 SVGs and project data. The header, footer, top bar, CTA, trust strip and project cards exist once. The build is identical to the hand-written pages in DOM and pixels; those pages are removed.
- **One naming convention.** Legacy shorthand classes (`.tb`, `.hdr`, `.wc`, `.eb`, `.btn.ink`, `.on`...) renamed to `block`, `block-element`, `block--modifier` and `is-state` names. No visual change.
- **Accessibility.** WCAG 2.2 AA: tertiary text 55% black (4.7:1) and 50% white on black; table, icon and region roles; the Clutch link's name; 24px quote-dot targets; `.sr-only`. `tools/a11y.py` (axe plus keyboard focus checks) reports 0 problems; every component spec has an accessibility section.
- **States.** Button disabled and loading, field hint, valid and disabled, choice and link disabled.
- **Spacing.** 54 fluid pairs to 42.
- **CI.** A GitHub Action runs the lint, build, accessibility scan and the baseline comparison on every push and pull request.
- **Template.** `templates/page.astro` builds a page from the layout and components.

## 4.0.0 · 2026-12-25

The design system now governs every value on every page, and its docs cover every foundation.

- **Colour:** no page or component uses a raw palette colour any more; 16 new roles (placeholder, media, glass, ornament, mask and others). Transparency curated onto one scale.
- **Layout:** text measures, containers and 12-column grid templates are tokens; a new **page header** component replaces four page-specific headers (Work, Intro, Contact, case study).
- **Effects and motion:** masks, scrims, hatching and glass blur are effect tokens; motion distances are a scale.
- **Zero literals:** every value in `css/` is a token except icon rotation angles. New `tools/lint_tokens.py` enforces this, along with roles over palette, breakpoint tiers and token layers.
- **Docs:** new foundation docs (colour, typography, spacing and sizing, layout, responsive, shape and elevation, motion) generated from the tokens; a spec for each of the 19 components, generated from the same source as the Claude design system.
- **Tools:** `tools/check.py` runs the whole check suite in one command; `tools/layout_diff.py` names the elements that moved between two builds.
- **Template:** `templates/page.html` opens with the page header.
- Visual change: within 0.16% page height of 3.0.0; every standardisation is listed in `design-system/governance/exceptions.md`.

## 3.0.0 · 2026-12-25

The whole site rebuilt on one unified design system, within a few pixels of the approved design.

- Curated foundations: a 35-step fluid type ramp, a 4px space grid with fluid pairs, size, radius, line-height, tracking and duration scales, 9 breakpoint tiers.
- 129 semantic tokens, including 15 typography roles with `.text-<role>` classes.
- New shared components: tag, badge, toggle, accordion, link, section head, card, field and choice group; every page moved onto them.
- Page template (`templates/`) for new pages.
- The Claude design system "Synq": tokens, 18 components with live previews and guidelines, assets and a brand book (https://claude.ai/artifact/GvrDqFQabNbh7RGTuriXTm), generated by `tools/ds_artifact/`.
- Fixed: contact field error messages.

## 2.0.0 · 2026-12-25

Restores the approved website and rebuilds the design system on it.

- **Restored** the approved homepage ("Design that turns attention into revenue.") and the original nav order (Work, Services, Testimonials, Why Synq, Process, FAQ, Contact) on all pages. The 24 December redesign is superseded (tag `superseded-dec24-homepage`).
- Rebuilt the system on the restored site: 557 tokens (502 primitive, 31 semantic, 24 component), nine shared components, homepage sections documented, shared JS runtime.
- 186 unused CSS rules removed; CSS down from 177.5 KB inline to 129.1 KB in cacheable files.
- Standardised seven near-duplicate font sizes, a duplicate pill radius and a 359/360px breakpoint (changes of 0.2–8px, listed in the QA report).
- Fixed: the hero headline was invisible with reduced motion on.
- Reveal-on-scroll timing is now the same on every page.
- QA captures now show entrance animations at their end state and freeze the slideshow and timers.

## 1.0.0 · 2026-12-25 (superseded)

Built on the 24 December homepage redesign by mistake. Kept for reference under the tag `superseded-dec24-homepage`; do not use as a baseline.
