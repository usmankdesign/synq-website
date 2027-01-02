# Known exceptions and consolidation candidates

Places where the approved design does not follow the system's own rules perfectly. Changes that were small enough were standardised in 2.0.0 (see the QA report). The rest are **kept on purpose**, because changing them would visibly change the approved design. Each needs Usman's approval before it is changed.

## 10.1.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| On `/tools/migration-planner` the opened plan is 1226px wide like a whole article, its text and the column beside it, so its left edge differs from the header's; the sections below have the normal page width | Usman, 2027-01-02. `<Section width="tool">`; listed in `tools/consistency.py` |

## 9.58.0 changes

| Change | Reason | Where |
|---|---|---|
| "New" tag on AI MVP cleanup instead of Website migrations; Custom development is Next.js development | Usman, 2027-01-01 | Services menu, footer, services page |
| A soft color as the left edge of a card | Usman, 2027-01-01 | "Sound familiar?" and "What the audit hands you" on AI MVP cleanup |
| "Learn more" links before the questions | Usman, 2027-01-01 | All service pages |
| A light outline around a white scene, although pictures have none | The picture is a white area in a white panel; the outline is its edge. Soft colors mark states inside the scenes | Development pages |
| Platform logos in their own colors in the comparison table, the chooser, the scenes and the route cards | Same rule as `/migrations` | Development pages |
| The colors of Framer, Webflow, Astro and Supabase (`--color-platform-*`) inside the pictures | Usman, 2027-01-01: each platform in its own visual style. Only what is selected, in that platform's picture, never outside | Development pages |
| Pictures that show synq.design | Usman, 2027-01-01: example addresses are ours | Development pages |
| Title to text in the cards behind the first one of the self check is a pixel under 24 | They are drawn a little smaller, as the edges of a stack; the same card in front measures 24 | AI MVP cleanup |
| The parts inside two scenes are not compared with each other | Pictures with different content; the cards and panels around them still are (`tools/consistency.py`) | Development pages |
| Headings of "Our process" and "How it works" in one line, the others in two | Usman, 2027-01-01 | Service pages, `/migrations` |
| The lane labels and plan name of these pages (Architecture, Front end, Back end, Content, Launch, Next.js website) are measured like the earlier ones | Same components, same reasons (`tools/consistency.py`) | Development pages |

## 9.49.0 changes

| Change | Reason | Where |
|---|---|---|
| Titles of glossary terms are heading-2, left aligned, and the text is 18px | Article layout asked for by Usman, 2026-12-31 (after goodspeed.studio/glossary/astro) | `/glossary/<term>` |
| The contents list, the row of letters, the related-term chips and the whole-card links of the term list have no underline | They are menus, chips and card links, like those elsewhere (`tools/consistency.py`) | Glossary |
| "Glossary" in the footer under Resources; words in five answers link to their term | The pages need to be found | All pages; FAQ, Website design, Brand identity |

## 9.48.1 changes

| Change | Reason | Where |
|---|---|---|
| "New" tag beside Astro development in the services menu | Usman, 2026-12-31 | All pages |
| "How we work" is called "Our process" in both menus | Usman, 2026-12-31 | All pages |

## 9.48.0 changes

| Change | Reason | Where |
|---|---|---|
| Six new pictures under "What you get", without phones, 90% black, white, gray and yellow and 10% extended color, with content that fits every kind of client | Usman, 2026-12-31 | Mobile app design |
| The mobile pictures have no outcome note, stand in 24px corners, and the second message card leans by 2 degrees | Usman's references, 2026-12-31 | Mobile app design |
| Navigation: Services, Pricing, Our work, Company, Testimonials, FAQs, Contact, without the gray pill behind it and without the yellow dot; Process is only in the Our work menu | Usman, 2026-12-31 and 2027-01-01 | All pages |
| The eyebrow above a page title is a light gray pill | Usman, 2026-12-31 | All pages with an eyebrow in the hero |
| Platform logos in their own colors | Usman, 2027-01-01 | `/migrations` |
| The pictures in the homepage heading are links with a tag on hover | Usman, 2026-12-31, after awesomic.com | Homepage hero |
| Two small lines beside every price: what it covers over how long it takes | Usman, 2026-12-31 | Pricing, Service pages |
| Pricing switch 48px tall, 16 to 20px at the sides | Usman, 2026-12-31 | Pricing |
| A work menu under "Work" and a services menu under "Services" in the header with a veil over the page while it is open, and the list inside the phone menu. Case photos in the work menu are 40px thumbnails | Usman, 2026-12-31 | All pages |
| No gaps between the numbered results, closed ones in a lighter gray | Usman, 2026-12-31 | Service pages |

## 9.47.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Section links stand under the text at the top right | Usman, 2026-12-30 | Website design, Brand identity, Reviews, About, Services, Webflow to Astro |
| DBtune and Artisting leave the logo strip | Usman, 2026-12-30 | Every page with the strip |
| White, dashed bars in the schedule for optional work | Usman, 2026-12-30: the build is mentioned as optional | Product design, Mobile app design |
| Icons in place of the numbers 1 and 2 in the contact form | Usman, 2026-12-30 | Contact |
| Four service names, the service rows and the footer open their own pages | The pages now exist | Services, footer |
| On phones the Aliando clip in the service rows has 16px corners, like the pictures around it (was 24px) | One corner size for all pictures in the rows | Services, open rows below 900px |
| Pictures of the value tabs: screens inside them differ in padding, gaps and alignment | Each picture is another product screen; the texts beside it are still compared (`tools/consistency.py`) | None |
| The iOS and the Android parts side by side are drawn at 62% on small screens (`--visual-zoom`) | Both platforms have to be seen together; the picture has a full text alternative | None |
| The names on plan cards and the lane labels of the new pages are measured like those of the first two | Same components, same reasons as before (`tools/consistency.py`) | None |
| The names on plan cards and the lane labels of the four growth pages are measured like the earlier ones | Same components, same reasons as before (`tools/consistency.py`) | Growth pages |

## 9.46.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Brand identity and Website design rebuilt in a new order with three new sections | Usman, 2026-12-30: one pattern for every service page | Both pages |
| A new picture after "all" in the home heading | Usman, 2026-12-30 | Homepage hero |
| Logos in rows on small screens with reduced motion | They were cut at the edge | Pages with the logo strip, reduced motion only |

## 9.41.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| New home heading, share picture and the end of the text beside the heading | Usman, 2026-12-29: the old heading was another studio's | Homepage hero |
| Home heading one size smaller between 1001 and 1200px | It broke into four lines there | Homepage hero at 1024 |
| About page redone, without a founder section | Usman, 2026-12-29 | About |
| Reviews from WOD, KLUW and heyMia; Aliando in the logo strip | Usman's files, 2026-12-29 | Every page with the review strip or the logo strip, Reviews |
| Team portraits on light gray | Usman, 2026-12-29 | Homepage team row, About |
| Columns of the face wall start at different heights | They read as tiles in motion | About |
| Collage tiles on phones ask for pictures at 2.5 pixels per CSS pixel instead of 3 | They change every 2.4 seconds, and the page stays within its budget | None visible |

## 9.40.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| New Reviews page | Usman approved the draft, 2026-12-29 | New page |
| Service pages moved to `/services/<name>` | Usman, 2026-12-29 | Addresses only; the pages look the same |
| "Our founder's projects" and "HR tech" are gone; the Clutch line reads "from client reviews" | Usman, 2026-12-29 | Footer on every page, homepage, About, Contact, Services, both service pages, Workwize card |
| The footer's Clutch rating opens the Reviews page | It is the page about them | None |
| Client logos in black on the review wall, not as an icon with the name | Usman, 2026-12-29 | Reviews |

## 9.39.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Two new pages, Website design and Brand identity | Usman approved both drafts, 2026-12-29 | New pages |
| Prices, "Ongoing partnership", wording for any platform | Usman, 2026-12-29 | Homepage, FAQ, Process, Webflow to Astro |
| Lighter orange on full orange pills | Usman, 2026-12-29 (then yellow) | Every page with an orange tag or badge |
| ASCA and Spintr out of the logo strip | They are not clients (Usman, 2026-12-29) | Every page with the strip |
| Wemade's review with photo and logo | Usman's files, 2026-12-29 | Every review strip |
| A link to the service page in two rows on Services | The pages need to be found from there | Services |
| The service pills of `<TeamPlan>` use the extended palette | Usman, 2026-12-30 | Pricing |
| The pictures of `<ResultVisual>` use the extended palette, about 30%, on the mobile app page 10% | Usman, 2026-12-30 and 31 | The six design service pages |
| The picture on an offer card stands in a browser window as wide as the text, not 16px from the edge | Usman, 2026-12-30: like the reference | Pricing |
| Client logos in black on the result cards, not as an icon with the name | Usman, 2026-12-29 | Brand identity |

## 9.34.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Process page: header gaps of "Step by step" and "How we work inside", six-column step panels with smaller drawings, layers list centred on its drawing, "What we believe" in two lines | Usman's requests, 2026-12-28 | Process page |
| Process page: 128px between white sections instead of 192 | Usman, 2026-12-28 | Process page |
| Favicon in orange with a near-black "S" | Usman's file, 2026-12-28; orange since 2027-01-02 | None on the pages |

## 9.33.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Process page hero drawing in two staggered rows, one label at a time | Usman's request, 2026-12-28 | Process page hero |
| The hero drawing on a grey panel under the text and buttons, instead of on white above them | Usman's request, 2026-12-28 | Process page hero |
| Step drawings one column smaller (5 of 12), drawn by the scroll and without a pause button | Usman's request, 2026-12-28 | Process page steps |

## 9.32.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Process page redone: hero, beliefs, still picture beside scrolling steps, outline drawings, icons, "Keep exploring", more space between sections | Usman's requests, 2026-12-28 | Whole page |
| Page titles in two nearly equal lines, except the homepage; shorter wording on Work, Services, Contact and case studies | Usman, 2026-12-28 | Header of every inner page |
| Pills on white are light grey | Usman, 2026-12-28 | "You get" on the Process page; the others already were |
| New favicon and home screen icon | Usman, 2026-12-28 | None on the pages |
| The rows in "Keep exploring" are links without an underline, with an arrow at the end of the row | They are navigation items, like menus, and the whole row is the target | Process page |

## 9.31.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| The decisions table has two grays: a darker header bar over Mist rows (elsewhere one gray per panel) | Usman, 2026-12-30: "the header should be a darker gray than this and the rows should be this gray of header" | Brand identity |
| Client photos in the homepage numbers card are 32px on phones, so the "+" stays round | Phone check after Usman's comparison table report, 2026-12-29 | Home, 480px and narrower |
| Comparison table on phones: panel on its column, icons above text, swipe lands on a column | Usman: "on mobile why its looking like this? fix it like a pro", 2026-12-29 | Home, 1000px and narrower |
| "Thirty minutes" in the closing call to action; US spelling (Conversion optimization, inquiry, colors, center) | Launch check Usman asked for, 2026-12-28 | Every page with the closing call to action; footer; Services; privacy; terms; Compound case |
| Workwize logo icon in Workwize Blue instead of dark blue | Usman, 2026-12-28 | Every Workwize review |
| Client logos in reviews stand in a rounded tile instead of a circle | Usman, 2026-12-28 | Every review |
| "Design, engineering and growth partner for AI and tech startups" everywhere; hero pill without a dot; Clutch stars in Clutch's red (the color lives in the logo file, not in a token); white icon tiles under "What it leads to" | Usman, 2026-12-28 | Homepage, About, Work, contact page, footer, Process page |
| Smaller photo and name in the homepage case cards, logo icons centered in their circles and closer to the name, eight questions on the Process page | Usman, 2026-12-28 | Homepage case cards; every review; Process page |
| Client logos in their original colors in reviews; the "Trusted by teams at" strip stays one quiet grey | Usman, 2026-12-28 (twice: "I only asked you to use colored logos for reviews") | Reviews, testimonials, case study quotes; trust strip |
| Reviews show the logo icon in a circle of one size and the company name in our type; team figures as cards; the 80/20 strip fills on scroll and keeps moving; twelve questions on the Process page | Usman, 2026-12-28 | Every review; homepage; Process page |
| Nexigence AI opens a case study, with a new picture and fifth place on the Work page | Usman, 2026-12-28 | Work page, homepage "Also" line and founder story |
| Cloudwiise review added | Usman, 2026-12-28 | Review strips on the homepage and services |

## 9.30.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| New page `/process`; the Process menu item opens it instead of the homepage section | Usman's request, 2026-12-28 | Header, footer Studio column, one FAQ answer |

## 9.29.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Work page lists seven projects, three marked "Coming soon"; five earlier cards are gone | Usman's request, 2026-12-28 | Work page grid and filters, the homepage "Also" line |
| Sid D.'s full review and the Nexigence logo replace a one-line quote and the company name as text | Sent by Usman, 2026-12-28 | Wherever that review shows: homepage, services, contact |
| AI Penguin has no stage pill or fact; Usman's title changed | Corrections from Usman, 2026-12-28 | Homepage case card and team row, AI Penguin case study, About |
| The team row shows five people, and the homepage figure "Senior team members" is 5 | Usman, 2026-12-28 | Homepage |
| The SafeWorks review is gone; five reviews remain | Usman, 2026-12-28: not their client | Review strips on the homepage and services |

## 9.28.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Split section heads: title 8 columns, stacked from 1200px; one services heading reworded | Usman, 28 Dec 2026: two-line headings in the services sections | Homepage and services section heads |
| Work, Services, FAQ and Contact menu links open pages; the homepage scroll highlight follows only its own sections | Usman, same day | Header on the homepage while scrolling; current item on FAQ and Contact |
| Case card pills, hero number thumbnails, Sid's photo, "Industry" labels | Usman, same day | Homepage; review strips |
| Calendar panel narrower, 40px above the calendar | Usman, same day | Book a call page |

## 9.27.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Every text link has the moving 1px underline in black; the browser underline and the grey "Syncs with" links are gone | One link style (Usman, 28 Dec 2026) | Links only: services, FAQ, policies, contact, intro, Webflow to Astro |
| "See work" and the case study breadcrumb use the same link; "See work" has no arrow | Same | Homepage hero, case studies: those links only |

## 9.26.0 image quality, services icons, reviews
| Change | Reason | Screenshot diff |
|---|---|---|
| Full-size project pictures everywhere; two hero slides changed | Usman, 2026-12-28: the image quality went down | Every page with project pictures; homepage hero |
| No dots in the homepage service lists | Usman asked for it on 2026-12-28 | Homepage, services |
| Icon tiles on every service and deliverable; project pictures instead of stock; Brand identity first, with an animated case thumbnail | Usman asked for icons on all services as on DesignMe's services page, and for the animated thumbnail, on 2026-12-28 | Services page; footer order of the design links |
| The other studio's name is gone; reviews say they/them | Usman asked for it on 2026-12-28 | Reviews, ratings and the footer |

## 9.25.0 homepage cases
| Change | Reason | Screenshot diff |
|---|---|---|
| Case cards and hero slides: Workwize, AI Penguin, Aliando | Usman asked to remove Compound and set this order | Homepage |
| Aliando's card shows results where the others show a review | No review from Aliando exists, and none is invented | Homepage |
| People in the three "How startups work with us" pictures | Usman asked for it | Homepage |

## 9.24.0 card pictures
| Change | Reason | Screenshot diff |
|---|---|---|
| Pictures in cards inset 16px, no border | Usman asked for double the padding and no borders on images | Homepage, Work |
| Four new hero pictures; the Compound testimonial shows the billboard; the hero scrim ends at the numbers card | Usman asked for new hero images; no picture appears twice; captions stay readable on lighter pictures | Homepage |
| Service pills carry one set of solid icons | Usman sent the reference for the testimonials; the case studies share the same pill | Homepage, case studies |
| Reviews cut at four lines with "Read more", client logos beside the reviewers | Usman asked for both | Homepage and every page with the review strip |
| First words in the awards row semibold | Usman asked for it | Homepage |

## 9.23.0 one system for repeated blocks
| Change | Reason | Screenshot diff |
|---|---|---|
| Homepage case cards: picture inset 8px on all sides; title and text share one width | Usman asked for both | Homepage |
| Hero slider shows Compound, AI Penguin, Workwize and Aliando | Usman asked for the real cases | Homepage |
| Text under section headings 16px, card gaps 16px, head to content 48px, card pictures inset, same line above every numbered list | Usman asked for one system everywhere; siblings differed | Homepage, About, Webflow to Astro, Services, Intro call, case studies |

**Different on purpose** (measured by `tools/consistency.py`, or outside its scope)
| Where | Why |
|---|---|
| Offers with a picture on the pricing page have the price on its own row at the right and no button, the three main offers have it under the name | Two layouts of `<OfferCard>` for two widths |
| Open and closed panels in "How startups work with us" and the stories | They are two states of one card |
| The two halves of the 80/20 figure; the square inner corners of the joined sync bar | Each is one shape in parts |
| About's title at display size; the homepage hero | One opening statement each |
| Reading text in stories and case studies 18px, text under section headings 16px | Long reading and short introductions are different roles |
| Full-width case rows use the row gap (24 to 40px), not the card gap (16px) | Usman asked for more space between them |
| Case cards alternate the picture side; legal pages have their own text spacing | Approved layout; long-form text |

## 9.22.0 consistency
| Change | Reason | Screenshot diff |
|---|---|---|
| Eyebrow gap and size are the same everywhere | Usman, 2026-12-27: "why the gap between heading and eyebrow is not same?" A fix to the system, with a new check | Case studies, homepage FAQ, and split headings between 901 and 1100px |
| Light border on every pill | Usman's reference picture, 2026-12-27 | Every page with tags, filters or form choices |
| Case study title at heading 2, smaller service pills with icons, Workwize color image uncropped in place of swatches | Usman, 2026-12-27 | Case studies |
| Homepage: case cards without logos and 40px apart, 16px reviews, rewritten services, still team row with the real team, new pictures in "How startups work with us" | Usman, 2026-12-27 | Homepage |
| Work page at `/projects`, cards without logos | Usman, 2026-12-27 | Work page and "More work" |

## 9.21.0 homepage content
| Change | Reason | Screenshot diff |
|---|---|---|
| Services back to the layout approved before 9.20.0, with six services | Usman, 2026-12-27: "I only meant to use the services not their layout" | Homepage, services section |
| Full reviews with portraits; real project pictures and facts in the case cards, testimonials and "How startups work with us" | Usman asked for actual reviews, client photos and case images on 2026-12-27 | Homepage; portraits also on Contact, Services and the case studies |
| Testimonial cards are 640px tall on every desktop width, and their quote is body size at 1200px and below | Full reviews need the room | Homepage, testimonials |
| Below 900px a service's text keeps clear of the plus button | The longer summaries ran under it | Homepage, services |

## 9.20.0 homepage cases and services
| Change | Reason | Screenshot diff |
|---|---|---|
| Case cards: dates at the top right, the client's review instead of the number strip | Usman asked for it on 2026-12-27, with a reference picture | Homepage, three case cards |
| Services: six numbered rows with one image each instead of four rows with three images; the first row is open on load | Usman asked for the same services as DesignMe's homepage on 2026-12-27; wording, images and styling are Synq's own | Homepage, services section and everything below it moves |

## 9.19.0 buttons
| Change | Reason | Screenshot diff |
|---|---|---|
| Buttons lose the yellow dot and get a border, a soft fill and a top highlight, so each is 16px narrower | Usman asked for this style on 2026-12-27, with a reference picture | Every page, buttons only |

## 9.18.0 font
| Change | Reason | Screenshot diff |
|---|---|---|
| All text is Messina Sans instead of Geist; emphasis is semibold instead of medium | Usman asked for the font on 2026-12-27 | Every page. Five headings wrap one line more: Work card titles for Workwize (1440px) and Spintr (768px), the FAQ title (1200px), one FAQ question (768px), "Start with one sprint" (390px) |

## Standardised in 2.0.0

| Item | Change | Visible effect |
|---|---|---|
| `--font-size-13-13p5-v2` → `--font-size-13-13p5` | Same min/max, slope unified | Top bar text up to 0.2px different on phones |
| `--font-size-13-14-v3` → `--font-size-13-14` | Same | Contact meta text, sub-pixel on phones |
| `--font-size-17-20-v2` → `--font-size-17-20` | Same | One homepage label, under 0.5px |
| `--font-size-26-36-v2` → `--font-size-26-36` | Same | Homepage 3px shorter at 1440px |
| `--font-size-30-40-v2` → `--font-size-30-40` | Same | None measurable |
| `--font-size-34-76-v2` → `--font-size-34-76` | Case-study h1 now uses the same heading size as Work | Case-study h1 up to 2px larger at mid widths |
| `--radius-99` → `--radius-pill` | One pill used 99px, the rest 999px | None |
| `max-width:359px` → `360px` | Aligned with the other 360px queries | Only at exactly 360px wide |
| Reduced-motion hero headline | Visible state added | Headline now shows for reduced-motion users (bug fix) |

## Done in 3.0.0
The 2.0.0 candidates C1 to C8 (type, spacing, breakpoints, radius and duration consolidation) were carried out in 3.0.0 within a few pixels of the approved design.

## Standardised in 4.0.0

| Item | Change | Visible effect |
|---|---|---|
| Transparency | 57 alpha steps snapped to one scale (40 steps): .045/.06 to .05, .14/.16 to .15, .18/.22 to .2, .32 to .3, .46 to .45, .68/.72 to .7, .78/.82 to .8 and similar | At most 0.04 opacity, on small dots and rules. Secondary text 68% to 70% black, tertiary 46% to 45%, header overlay 78% to 80% |
| Image placeholders | `#e6e6e6` (project cards) and `#ddd` (story avatars) to `--color-surface-placeholder` (`#e9e9e9`) | Only visible while a photo loads |
| Breadcrumb separators | 25% to 30% black, the same as meta-line dots | Barely visible |
| Text measures | 16 widths to 4 title and 6 body measures: 16ch to 15ch, 28ch to 30ch, 34ch to 36ch, 44ch and 48ch to 46ch, 60ch to 62ch | Lines a few characters wider or narrower. One paragraph re-wraps: the team section at 768px, 4 lines to 3 (page 24px shorter) |
| Quote card width (Contact) | 500px to `--container-sm` (520px) | Quote text 20px wider at desktop, no re-wrap |
| Page header | Work, Intro, Contact and the case study share `.page-header`: title type, lede type and the gap under the title (12 to 16, 14 to 20 and 16 to 20px became 14 to 20px); the case study header's top padding 32 to 48px became 40 to 64px like the others | Case study header 8 to 16px lower; ledes move up to 2px |
| Motion distances | 2px and 3px nudges to 3px; 8px and 10px entrances to 10px | Hover nudges 1px longer; some entrances start 2px lower |
| Glass blur | 8px (reel pause button) to 10px | None visible |

## Standardised in 5.0.0

| Item | Change | Visible effect |
|---|---|---|
| Tertiary text (meta lines, counts, captions) | 45% to 55% black, for WCAG AA (3.4:1 to 4.7:1) | Meta text slightly darker (approved by Usman) |
| Tertiary text on black (footer column labels) | 45% to 50% white (4.4:1 to 5.3:1) | Footer labels slightly lighter |
| Spacing | 54 fluid pairs to 42: one-off near-duplicates merged into the nearest used pair (at most 4px at one end); the project card keeps its own gaps | Page heights within 0.18% |
| Quote dots (Contact) | 24px buttons with negative margins, the dot drawn inside | None |
| Stray closing tags | Unmatched `</div>` and `</section>` after the Work trust strip and in the Contact form removed | None: browsers ignored them |

## Standardised in 6.0.0: colour

| Item | Change | Visible effect |
|---|---|---|
| Black tints | 15 steps to 8 (3, 6, 12, 20, 30, 55, 70, 90%): 2.5 to 3, 5 to 6, 10 and 15 to 12, 25 to 20, 45, 50 and 60 to 55 | At most 5% on any pixel (14 of 255 levels): borders, dots, scrims and shadows |
| White tints | 10 steps to 7 (8, 15, 35, 50, 70, 80, 90%): 20 to 15, 40 to 35, 60 to 80 | Borders on black and the chip hover on Mist, barely visible |
| Yellow tints | 5 to 3 (20, 55, 70%): 60 to 55; 0 became `transparent` | None visible |
| Greys | 5 to 3: `#eeeeee` and `#e9e9e9` to `#ebebeb`; `#0d0d0d` to `#111` | None visible |
| Roles | 49 to 44: two glass levels, two dark-border levels, two dot colours and the code and media surfaces merged; the unused header overlay role removed | As above |

## Standardised in 7.0.0: tone grid

Each neutral moved to the exact tone its name states. Largest pixel change 10/255; no size changed on any page or width.

| Token | Was | Now |
|---|---|---|
| tertiary text `ink-450` | 55% black | 58.3% |
| secondary text `ink-350` | 70% | 67.7% |
| grey headline line, disabled `ink-750` | 30% | 27.6% |
| borders, ornament `ink-900` | 12% | 11.2% |
| dots, strong ornament `ink-800` | 20% | 22.2% |
| inverse strong border `chalk-400` | 35% white | 37% |
| inverse tertiary `chalk-550` | 50% white | 51.6% |
| accent soft `yellow-a60` | 55% yellow | 60% |
| placeholder `gray-925` | `#ebebeb` | `#e9e9e9` |

## Changed in 10.0.0: the new extended palette (Usman, 2027-01-01)

| Role | 9.58 | 10.0 |
|---|---|---|
| main text, icons | `#000` | `#141414` |
| secondary text | `#525252` | `#3F3F3F` |
| tertiary text | `#6b6b6b` | `#717171` (4.5:1 on Mist through the alpha step) |
| Mist hover, placeholder, card outline | `#e9e9e9` | `#E6E6E6` |
| strong ornament | `#c7c7c7` | `#D2D2D2` |
| schedule lanes | pink, orange, blue tints | lavender, peach, sky |
| service pills on pricing | pink, blue, orange, yellow tints | peach, sky, mint, butter |

## Standardised in 8.0.0: 12-step scales

Each role moved to the nearest step of its scale. Largest pixel change 8/255; DOM and layout unchanged.

| Role | 7.0 | 8.0 |
|---|---|---|
| hover tint on white | 2.8% black | `gray-a2` 4.3% (Mist) |
| nav pill, disabled fill | 5.7% | `gray-a3` 6% |
| Mist hover, placeholder | `#e9e9e9` | `gray-4` `#e9e9e9` |
| borders, ornament | 11.2% | `gray-a6` 12.5% |
| tertiary / secondary text | 58.3% / 67.7% | `gray-a10` 58% / `gray-a11` 68% |
| text on black: secondary / tertiary | 72.4% / 51.6% white | `white-a9` 70% / `white-a7` 50% (5.3:1) |
| header glass | 80% / 90% white | `white-a10` / `white-a11` (same) |
| shadows and scrims | tone-grid alphas | nearest `black-a` overlay (5 to 95%) |

## Changed in 9.0.0: delivery only

No element changed size on any page at any of the five snapshot widths. Remaining pixel differences (under 0.08% of pixels) are photos drawn from a resized `srcset` candidate instead of the full file. DOM differences are the bundled `<link>` and `<script>` tags, `srcset`/`sizes`/`loading` attributes, and clean URLs in links.

## Accessibility exceptions

| Where | Rule | Why it stays |
|---|---|---|
| Grey second line of headlines (`--color-text-disabled`, 30% black) | WCAG 1.4.3 contrast (2.1:1) | The approved signature device: large text continuing the heading's sentence. Changing it changes the look of every section; needs Usman's decision |
| Contact quote dots | WCAG 2.5.8 target spacing (24px targets 14px apart) | Covered by the "equivalent" exception: the previous and next buttons beside them do the same thing |

## Still open
| Item | Why not done |
|---|---|
| Space has 42 fluid pairs | The rest each carry a section's rhythm; merging more would visibly change spacing. New work reuses an existing pair |
| Near-black greys (`#111` media, `#0d0d0d` code panel) | Kept as roles (`--color-surface-media`, `--color-surface-code`): they sit behind imagery and code, not site UI |
| Stat, quote and avatar patterns (proof card, review cards, case results) | Each has one deliberate layout; they stay page compositions until a second use appears |

## Rule exceptions kept as built

| Where | Exception | Why it stays |
|---|---|---|
| `layout.css` | `!important` on top padding of `.cmp, .how, .faq` and on margins after eyebrows | Locks the approved section rhythm |
| `eyebrow.css` | `!important` on the eyebrow gap | Locks the approved 18px gap |
| `header.css` | `!important` hiding `.mobile-nav` above 1081px | Keeps the mobile sheet off desktop |
| `project-card.css` | `!important` on the card link hover | Overrides filter state styles |
| `base.css` | `!important` in the reduced-motion rule | Standard pattern |
| `pages/home.css` | Hero image pills, slideshow, proof card, comparison table, design-to-code panel and story accordion keep page-level styles (on tokens) | Intentional one-off compositions |
| Grid proportions on Home | Team headline 2.1 : 1, collaboration 1.3 : 1, Why Synq top 0.95 : 1.15, run block 1 : 1.05, written as `fr` ratios | Each composition's proportion is the design; the shared splits are `--grid-split-*` |
| Literal values | Rotation angles (45°, 90°, 180° for the plus, close and arrow icons; 7° to 20° for the tilted avatar stack) | Icon geometry, not values on a scale. Everything else is a token (`tools/lint_tokens.py`) |

## 9.2.0 standardisations
| Change | System reason | Screenshot diff |
|---|---|---|
| Homepage FAQ email link turns Dark Gold on hover (was black) | "Text link hover colour matches the button hover background": a page rule (`.faq .l a`) overrode the link component | Hover state only; 0 pixel differences at rest from 9.1.0 at five widths |
| Footer service links point to `/services#<service>` instead of the nearest homepage row | Each footer item now has its own destination; the labels were already the service names | No visible change |

## 9.7.0 additions
| Change | Reason | Screenshot diff |
|---|---|---|
| Footer Studio column lists About after Services | The new About page needs a way in; the top navigation is unchanged | Footer only, every page: one more link row in Studio |

## 9.16.0 closed scales
| Change | Reason | Screenshot diff |
|---|---|---|
| Spacing, sizes, corners, shadows, line heights, motion and text widths move to the nearest step of the new scales | Usman asked for the system to be redone from designed scales and the site to follow it | Every page, every width: a few pixels per element |
| Small buttons are 40px with 14px text (header, case facts, service panels, comparison table) | One small size instead of four mixes | Header on every page, Services, homepage |
| The homepage hero keeps 80px above it; other pages keep 64px | It is the only page that opens with a full-width media card | Homepage |

## 9.15.0 type scale
| Change | Reason | Screenshot diff |
|---|---|---|
| Every text size on the site moves to the nearest step of the 10-step scale; line breaks and section heights shift slightly | Usman asked for one type scale: 4px steps for headings, 2px for text | Every page, every width |
| Homepage team heading matches the other section headings; service rows are one step below them | The black section was 72px beside 61px, the rows 58px under 61px | Homepage |
| Homepage headline uses heading-3 up to 760px | Unchanged behaviour: the headline with its pictures stays short on phones | Homepage |

## 9.14.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Case studies: more images per section, in the existing figure and pair layouts | Usman asked for every project image | Compound, Workwize, AI Penguin: page height |
| Compound: real project images instead of stock pictures | Same | Compound page, its card on Work and in "More work" |
| Work: Aliando card added, counts All 9 and Brand 8 | New case study | Work page |

## 9.13.0 changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Homepage case cards: picture and text are equal halves on every card (the text was the wider side), and the title uses the full width of its panel, so it sets in two lines on desktop | Usman asked for a narrower text panel, a wider image and a two-line title (27 Dec 2026) | Homepage, work section |
| Homepage shows three cases; Spintr is named in the "Also" line | Usman's request | Homepage, work section: one card shorter |

## 9.11.0 content changes
| Change | Reason | Screenshot diff |
|---|---|---|
| Homepage stories show initials and real reviews, Spintr has no quote. The review strip was removed in 9.11.0 and restored in 9.16.1 with six real reviews (initials in place of the stock portraits) | The names were placeholders; Usman wants the strip on the homepage (27 Dec 2026) | Homepage, testimonials section |
| Contact carousel, services strip and Compound quote show real reviews with initials | Same | Contact, services, Compound: cards only |
| Compound facts lose "Series X" and "00 to 00 employees" | Placeholders | Compound: two fewer rows |
| Team cards without a confirmed name show the role; Usman's card uses the real portrait | Placeholders | Homepage and About: team reel |
| Footer addresses replaced by what happens in each place; the Clutch rating is credited to our founder's projects | Placeholder addresses | Footer, every page |

## 9.10.0 additions
| Change | Reason | Screenshot diff |
|---|---|---|
| Work and "More work" cards for Workwize and AI Penguin show real project images; AI Penguin's year reads 2024–2025 | The cards now open full case studies | Work and Compound pages, those two cards only |
| Homepage links for the two projects read "Read the case study" and open the new pages | The case studies now exist | Homepage, those two links only |

## Consolidation candidates
| Pattern | Where | Plan |
|---|---|---|
| Homepage services list (`.sl`, `.si`, `.sx`, `.col`, `.sxc`) | `pages/home.css` | A one-off layout Usman chose on 2026-12-27 over the shared Service component. Keep |
| Homepage FAQ layout (`.faq .l`, `.faq .list`) and accordion markup | `pages/home.css`, `index.astro` | Same as `.aside-split` and `<AccordionList>`. Move the homepage onto them the next time that section changes, with a screenshot diff |
| Topic list (`.faq-nav-list`, `.services-index-list`) | `pages/faq.css`, `pages/services.css` | Two pages use the same vertical link list. Add a list primitive if a third page needs it |

## Placeholder content
No placeholder names, reviews or addresses remain. Still to confirm with Usman: Compound's stage, size and dates.
