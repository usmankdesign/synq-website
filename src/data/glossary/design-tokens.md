---
term: Design tokens
lines: ["What are", "design tokens?"]
title: "What are design tokens? Explained with examples | Synq"
description: "Design tokens store colors, sizes and spacing as named values that design tools and code share. How the layers work and when they are worth it."
lede: "Design tokens replace \"a slightly darker gray\" with a name everyone uses. Small idea, large effect. Here is how they work."
definition: "Design tokens are named values for design decisions, such as colors, font sizes and spacing, stored in one place so that design tools and code use the same ones."
category: design
related: [design-system, brand-guidelines, technical-debt, brand-identity]
service: { label: "product design service", href: "/services/product-design" }
sources:
  - { name: "W3C Design Tokens Community Group: First stable version (October 2025)", url: "https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/" }
  - { name: "Design Tokens Technical Reports 2025.10", url: "https://www.designtokens.org/tr/2025.10/" }
  - { name: "Nielsen Norman Group: Design systems 101", url: "https://www.nngroup.com/articles/design-systems-101/" }
updated: "2026-12-31"
---

Instead of writing the color #171717 in forty places, you write `text-primary`. Change the token once and all forty places follow, on the website, in the app and in the design files.

## How do the layers of design tokens work?

Good token sets have three levels. Each one refers to the level before it.

| Level | Example | Job |
|---|---|---|
| Primitive | gray-12 = #171717 | Lists the values that exist |
| Semantic | text-primary = gray-12 | Says what a value is for |
| Component | button-text = text-primary | Lets one component differ safely |

The middle level does most of the work. Dark mode, for example, gives `text-primary` a different value and leaves every component alone.

## Why do design tokens matter?

- A rebrand becomes a change in one file and not a search through the whole product.
- Designers and developers use the same words.
- Mistakes can be found by a machine: a color that isn't a token is an error.
- AI coding tools choose better when options have names that explain their purpose.

## Is there a standard for design tokens?

Yes, since recently. The Design Tokens Community Group at the W3C published its [first stable version](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/), called 2025.10, in October 2025. It defines a file format that tools can exchange. Figma, Sketch, Penpot and Framer are among those supporting it or working on it.

If you start now, use that format for storage. It keeps you free to change tools.

## How do you name design tokens?

Name the purpose, not the look. `yellow-button` is wrong the day the button turns blue, while `action-primary` stays true. Keep to one pattern, such as category, role and state, and stop adding names when two tokens always have the same value for the same reason.

## When are tokens not worth it?

For a single landing page, a handful of CSS variables is enough. Tokens pay off with more than one product, platform or theme, or with more than a few people touching the interface.

## How does Synq handle design tokens?

Synq sets up tokens at the start of a project, because adding them later means touching every screen. They follow the W3C format, feed both Figma and code, and an automatic check stops values that aren't part of the set. They are part of the [product design service](/services/product-design) and of every [brand identity](/services/brand-identity) that has to work on screen.

## Common questions about design tokens

### Are design tokens the same as CSS variables?

No. CSS variables are one way to deliver tokens to a website. The tokens themselves are independent of any language and can also feed iOS, Android and design tools.

### Are Figma variables design tokens?

They can hold tokens. They become useful as such when the same names and values also reach your code.

### How many design tokens do I need?

Fewer than you think. A small product works with a few dozen semantic tokens. If people can't remember which one to use, there are too many.
