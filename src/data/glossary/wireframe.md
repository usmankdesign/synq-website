---
term: Wireframe
lines: ["What is a", "wireframe?"]
title: "What is a wireframe? Wireframe vs mockup vs prototype | Synq"
description: "A wireframe is a simple sketch of a screen's structure. How it differs from a mockup and a prototype, and when you can skip it."
lede: "A wireframe settles what goes where before anyone argues about colors. Here is when it helps and when to go straight to design."
definition: "A wireframe is a simple outline of a web page or app screen that shows its structure and content without final colors, fonts or pictures."
category: design
related: [ux-audit, design-system, landing-page, vibe-coding]
service: { label: "product design service", href: "/services/product-design" }
sources:
  - { name: "Interaction Design Foundation: Wireframing", url: "https://ixdf.org/literature/topics/wireframing" }
updated: "2026-12-31"
---

It is the floor plan of a screen. You can see that the kitchen is next to the dining room, and nobody asks about the tiles yet. Moving a wall is cheap at this point and expensive later.

```short
# In short
A wireframe answers **what is on the screen and in which order**.
Use real words. Placeholder text hides the biggest problems.
With a good design system you can often go straight to a realistic screen.
```

## Wireframe, mockup or prototype: what is the difference?

| | Shows | Answers |
|---|---|---|
| Wireframe | Structure and priority | Is the right content in the right order? |
| Mockup | Final look | Does it look right and feel like us? |
| Prototype | Behavior | Can people use it? |

They aren't strict stages. A clickable wireframe is also a prototype, and it is often the cheapest way to watch someone use an idea.

```flow
# From a question to a screen
Purpose | What should the person be able to do?
Content | Which words and data does that need?
Order | What comes first, and what can go?
Look | Colors, type and pictures.
```

A wireframe covers the first three. A project that starts with the fourth often has to go back.

## What should a wireframe show?

- The main message and the main action of the screen.
- The order of the content, with the real headline where possible.
- What happens when there is nothing yet, too much or an error.
- Where the person came from and where they go next.

Real words matter more than neat boxes. "Lorem ipsum" hides the most common problem, which is that nobody knows what the page should say.

```file
# A pricing page as a wireframe in plain text (example)
[ Headline ]   Payroll for contractors in 40 countries
[ Line ]       $12 per person a month. No setup fee.
[ Button ]     Start free

[ Free ]       [ Team ]          [ Company ]
3 people       Unlimited         Single sign-on

[ Question ]   What happens after the trial?
[ Question ]   Can I pay by invoice?
```

This took five minutes and already raises useful questions. Is the number of countries the right first message? Do three plans make sense? Nobody has to talk about yellow.

## Low or high fidelity?

The Interaction Design Foundation separates [rough layouts with placeholders](https://ixdf.org/literature/topics/wireframing) for early ideas from detailed ones for the final structure. Choose by the question you have. For "which of these three ideas?", use a pencil. For "does this form work?", use something people can click.

If a wireframe looks too finished, people comment on the details. If you want feedback on the idea, keep it plain.

| Question | Use | Time |
|---|---|---|
| Which of these ideas? | Paper sketch | Minutes |
| Is the order right? | Gray boxes with real text | An hour or two |
| Do people understand the flow? | Clickable wireframe | A day |
| Does it feel like us? | Finished design | Days |

The times are rough and meant for one screen or one short flow.

## How do you get useful feedback on a wireframe?

"What do you think?" brings opinions. Give people a task instead: "You want to know what this costs for eight people. Show me what you would do." Then stay quiet and watch where they look first.

Tell colleagues what is open and what is decided. "The content is fixed, the order isn't" saves a lot of comments. If someone asks about the font, write it down for later and go back to the question.

## When can you skip wireframes?

When your design system is good enough. If the parts exist, a designer can put together a realistic screen as fast as a gray one, and AI tools can turn a description into a working draft in minutes. The thinking behind the wireframe stays: what is this screen for, and what comes first? Skip the gray boxes and keep that question.

## How does Synq handle wireframes?

Synq starts with structure and real copy, in the simplest form that answers the question. For a website that is the outline of each page with its headlines. For a product it is a flow you can click through. Visual design starts when the order is right. See [product design](/services/product-design) and [website design](/services/website-design).

## Common questions about wireframes

### Which tool is best for wireframes?

The one your team already uses, usually Figma, or paper for the first ten ideas. The tool has little influence on the result.

### Who should make the wireframe?

Whoever understands the problem best can start. Founders often draw the best first version, and a designer then makes it work.

### Do developers build from wireframes?

They can start on data and logic. For the interface they need the final design or a design system that fills in the look.
