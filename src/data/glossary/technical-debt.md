---
term: Technical debt
lines: ["What is technical debt", "in a startup?"]
title: "What is technical debt? A founder's explanation | Synq"
description: "Technical debt is the extra work caused by quick decisions in code. How to spot it, when to accept it and how to pay it back without stopping."
lede: "Every startup takes shortcuts to ship. Technical debt is the bill. Here is how to tell useful debt from the kind that stops you."
definition: "Technical debt is the extra work a team faces later because of shortcuts, old decisions or neglected quality in its code."
category: website
related: [vibe-coding, design-system, website-migration, design-tokens]
service: { label: "AI MVP cleanup", href: "/services/ai-mvp-cleanup" }
sources:
  - { name: "Martin Fowler: Technical Debt", url: "https://martinfowler.com/bliki/TechnicalDebt.html" }
updated: "2026-12-31"
---

Ward Cunningham coined the metaphor in 1992. Martin Fowler explains it with the terms of a loan: the principal is the work of cleaning up, and the [extra effort for every new feature](https://martinfowler.com/bliki/TechnicalDebt.html) until then is the interest.

```short
# In short
Technical debt is **extra work tomorrow** in return for speed today.
It is fine when you chose it, wrote it down and know when to pay.
Clean the parts you touch often. Leave the quiet corners alone.
```

## Is technical debt always bad?

No. A shortcut that gets you to ten customers this month can be a good loan, because most of what you build before you find a market is thrown away. Debt turns bad when nobody knows it is there, or when you build the next three years on top of it.

```pair
+ Useful debt
Taken on purpose, for a date or a test
Written down
In a part you may delete
Has a point at which you will fix it
- Harmful debt
Nobody remembers deciding it
Found by surprise
In the part everything depends on
Has no plan, only "later"
```

```chart
# When does cleaning up pay off?
One feature, without cleaning | 6 | 6 days
One feature, cleaning first | 9 | 9 days
Three features, without cleaning | 18 | 18 days
*Three features, cleaning first | 17 | 17 days
^ Based on [Martin Fowler's example](https://martinfowler.com/bliki/TechnicalDebt.html): a feature takes six days in messy code and four in clean code, and the cleaning takes five.
```

For a single feature, cleaning first is a loss. By the third it has paid for itself. So the question isn't whether the code is ugly. It is how often you will be back.

## What are the signs of too much debt?

- Small changes take days, and the estimate keeps growing.
- Fixing one screen breaks another.
- Only one person dares to touch a certain part.
- The same button exists in six versions.
- New hires need months before they ship anything.

The last two show up in design as well. Seven shades of gray and four date pickers are debt, and people using the product can see it.

| Kind of debt | How you notice it | Who feels it first |
|---|---|---|
| Code | Small changes take days | Developers |
| Design | Every page looks a little different | Customers |
| Tests | Nobody dares to release on a Friday | The whole team |
| Dependencies | Security warnings pile up | Whoever is on call |
| Knowledge | One person has to be asked | New colleagues |

## How do you pay back technical debt?

Rarely with a rewrite. Fowler's advice is practical: clean up the parts you work in often, and leave the ugly corner nobody visits. Three habits do most of the work.

1. Keep a list, with what each item costs you every month.
2. Reserve a fixed share of each cycle for it, so it doesn't compete with features every time.
3. Fix it on the way. When you change a part, leave it cleaner than you found it.

```flow
# Decide what to do with each item
List | Write it down with a rough monthly cost.
Ask | Will we work here in the next three months?
Yes | Fix it together with the next change.
No | Leave it, and look again next quarter.
```

## How do you explain it to people who don't write code?

Use time and money. "The billing code is messy" sounds like a complaint. "Each new plan takes eight days because of how billing was built. Two weeks of work would bring that down to two" is a decision someone can make.

Show the trend as well. If comparable features took three days in spring and six in autumn, everyone in the room understands the problem without a technical word.

## Does AI-written code create technical debt?

It can, quickly. AI tools produce working code faster than a team can understand it, and code nobody understands is debt from the first day. The same tools are also good at paying it back, for example by writing missing tests or replacing repeated code, as long as someone reviews the result.

## How does Synq handle technical debt?

Synq starts with an honest list: what blocks you now, what will block you at the next stage and what can stay. Then we fix it in parts while the product keeps shipping. Prototypes built with AI tools are a common case, covered by [AI MVP cleanup](/services/ai-mvp-cleanup).

## Common questions about technical debt

### How much time should go into technical debt?

There is no universal number. A steady share of every cycle works better than one big cleanup, because the debt is paid where the work happens.

### Do investors look at technical debt?

In technical due diligence, yes. A known list with a plan makes a better impression than the claim that there is none.

### Is an old technology always debt?

No. Boring technology that works and that your team knows is an asset. It becomes debt when it slows you down or stops receiving security updates.
