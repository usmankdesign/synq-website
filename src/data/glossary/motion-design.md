---
term: Motion design
lines: ["What is", "motion design?"]
title: "What is motion design? Uses in product and brand | Synq"
description: "Motion design uses movement to explain, guide and express a brand. Where it helps on a website or in a product, and rules that keep it usable."
lede: "Good motion explains something in two seconds that text needs a paragraph for. Bad motion makes people wait. Here is the difference."
definition: "Motion design is the use of movement in graphics and interfaces to explain an idea, guide attention or give a brand its character."
category: design
related: [brand-identity, core-web-vitals, brand-guidelines, landing-page]
service: { label: "motion design service", href: "/services/motion-design" }
sources:
  - { name: "W3C: Understanding Pause, Stop, Hide (WCAG 2.2)", url: "https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide" }
  - { name: "GitHub Brand Toolkit: motion identity", url: "https://brand.github.com/" }
updated: "2026-12-31"
---

It covers a wide field, from a launch video to the small nod of a password field that didn't accept your entry. What connects them is timing: when something appears, how fast it moves and where it comes to rest.

```short
# In short
Motion should **explain, confirm or guide**. If it does none of these, leave it out.
What people see fifty times a day has to be almost instant.
Offer a calm version and a way to stop anything that keeps moving.
```

## Where does motion design help a startup?

| Place | Job | Typical length |
|---|---|---|
| Launch video | Tell what is new and why it matters | 30 to 90 seconds |
| Product demo on a website | Show how one feature works | 5 to 15 seconds, silent |
| Interface | Confirm, connect, orient | A fraction of a second |
| Logo and brand | Make you recognizable in video | 1 to 3 seconds |

```flow
# One small animation, step by step
Before | The item sits in the list.
Trigger | The person taps "Archive".
Change | The item slides away and the gap closes.
After | A short note offers "Undo".
```

Without the movement, the item is simply gone and people wonder if they pressed the wrong button. With it, they know what happened and where to look if it was a mistake.

## What makes interface motion good?

It answers a question the person has at that moment. Where did the item go? Did my click work? Is it still loading? If an animation answers none, it is decoration, and decoration should be rare on a screen people use every day.

Speed matters more than style. Something you see once can take its time. Something you see fifty times a day has to be almost instant.

```pair
+ Motion that helps
A panel opens from the button that was pressed
A field shakes once when the entry is wrong
A progress bar for anything that takes seconds
Numbers that count up when a chart appears
- Motion that gets in the way
Text that fades in while you try to read it
A menu that takes half a second every time
Everything on the page moves at once
Scrolling that is slowed down for effect
```

## What are the accessibility rules for motion?

- Movement that starts by itself, lasts more than five seconds and plays next to other content [needs a way to pause, stop or hide it](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide).
- People can ask their device for less motion. Your site should notice that setting and show a calm version.
- Nothing important should exist only in the movement. Add a caption or text.
- Avoid flashing.

## How does motion affect page speed?

Heavily, if nobody watches it. A background video can weigh more than the rest of the page together. Load it after the main content, give it a still picture, keep it short and use code instead of video for simple shapes. A page that moves beautifully after six seconds has already lost people.

| Format | Best for | Watch out for |
|---|---|---|
| CSS | Hover states, small changes | Complex sequences get hard to maintain |
| Lottie or Rive | Icons, illustrations | The player is extra code on the page |
| Video | Real footage, 3D | Size, and it needs a still picture |
| GIF | Almost nothing today | Very large for its quality |

Movement also counts in [Core Web Vitals](/glossary/core-web-vitals). An element that pushes others aside while it appears raises the layout shift score. Moving something without changing the space it takes doesn't.

## How do you brief a motion project?

Write down one sentence the viewer should remember. Then say where it will be shown, for how long and with or without sound. Most people watch on a phone without sound, so the story has to work in pictures and captions. A clear script saves more money than any other step.

```flow
# How a short film gets made
Script | The message, in words.
Storyboard | Still pictures of each scene.
Style | One scene, finished in detail.
Animation | Movement, then sound.
```

Each step costs more to change than the one before. If you want a different message, say so at the script. At the animation stage it means starting again.

## How does Synq handle motion design?

Synq starts with the script and a still storyboard, because changes are cheap there. Motion for websites is built with speed limits and a reduced version from the beginning. The [motion design service](/services/motion-design) covers launch videos, product animation and website motion.

## Common questions about motion design

### Is motion design the same as animation?

Animation is the craft of making things move. Motion design applies it to graphics, brands and interfaces, usually to explain or persuade.

### Which format is best for a website?

Short video for real footage or complex scenes, code or a vector format such as Lottie or Rive for icons and simple graphics. Avoid GIFs, because they are large and look worse.

### Does motion increase conversion?

It can when it makes a product easier to understand. Test it like any other change, because it can also distract from the button.
