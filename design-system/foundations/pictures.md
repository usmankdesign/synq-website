# Pictures

Every drawn picture on the site belongs to one family: "What you get" on all service pages and `/migrations`, the cards of "Why Astro" and "Why Next.js", the covers of the articles, the small pictures of the self check, and every picture that comes next (Usman, 2027-01-01: "every visual is under same language"). A picture shows a piece of a real product that somebody without a technical background understands at a glance.

## The frame

One component draws it: `<Picture>` (`src/components/Picture.astro`, `css/components/scene.css`). `<ResultVisual>` uses the same frame for pictures written as data.

| Part | Rule |
|---|---|
| Ground | Plain black or plain white, in turn inside one set of six. No gradient, no dots, no glow, no texture |
| Space | `--scene-pad` on all four sides of the window. Nothing runs out of the picture |
| Window | One window, dark (`dark`) or white, with a hairline and a soft shadow |
| Bar | On the left one outline icon or the logo of the platform and a name of two to four words; on the right one quiet state, such as "Live", or "Example" |
| Body | One idea. The parts stand in the middle, with the same space around them |
| Result | One note at the bottom: what this means for the client, in one short line and one quieter line |

## The language

1. **One idea in a picture.** If it needs a second sentence to explain, take parts out.
2. **Plain words.** "Old address, new address", not "301". "Loads in 0.9 seconds", not "LCP". No code, file names, terminals, logs or panels full of settings.
3. **Half simple, half real.** The platform's own look (its logo, its way of selecting, its color on what is selected) around content anybody reads.
4. **Show before and after, a choice and its effect, or a question and its answer.** These read without knowing the tool.
5. **Real content.** Real names, prices and buttons, never gray bars in place of text. Example addresses are ours, synq.design. On the design pages and `/migrations` the content fits every kind of client, never one product.
6. **Honest.** Made-up numbers carry "Example". No client's name, number or words unless they are real. Faces are our team.

## Color

About 70% black, white, gray and yellow.

- **Yellow** marks the one thing to look at. On a development page the platform's color (`--color-platform-*`) does that job.
- **The soft colors** mark what belongs together or how it went (growth, passed and live mint; wrong and removed rose; AI butter; build sky; design peach; strategy lavender): as a colored edge of 4px on the left of a small card or row, never of a large one, a small tile or a pill. Never as the ground of a whole card, column or section.
- A color always stands with a word or an icon.
- Inside a dark window, a page, a slide or a card that is white in real life stays white.

## Type and shape

Caption and body sizes, one large number or line at most. Icons are the outline set of `src/icons/ui/`. Corners: surface outside, control inside, chip on small parts. The picture sits inside its card at `--card-media-inset` on every side and has no border.

## Motion

The parts arrive one after the other once. With reduced motion the finished picture stands still.

## Phones

Shown at 390px before it ships: every word readable, nothing cut. Up to 480px columns beyond the second leave (`is-extra`), icons in the result note go, rows get smaller sides.

## Accessibility

One image with a text alternative that says what it shows. Nothing inside takes focus.

## Before a new picture ships

- [ ] `<Picture>` or `<ResultVisual>`, not a frame of its own
- [ ] Somebody who never opened the tool can say what it shows
- [ ] One idea, one marked thing, one result
- [ ] Ground alternates with its neighbors
- [ ] Same space on all four sides
- [ ] "Example" on made-up numbers
- [ ] Seen at 1440 and 390px

**Outside this family:** photos and real project pictures, the line illustrations of `/process`, and the animated demos on `/pricing`, which already share window, bar and spacing.
