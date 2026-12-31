---
term: A/B testing
lines: ["What is", "A/B testing?"]
title: "What is A/B testing? How it works and sample size | Synq"
description: "A/B testing shows two versions of a page to different visitors to see which works better. How to run one, how much traffic you need and when not to."
lede: "An A/B test replaces an argument with a measurement, if you have enough visitors. Here is how to know, and what to do if you don't."
definition: "A/B testing is an experiment that shows two versions of a page or feature to randomly chosen groups of users at the same time, to see which one performs better."
category: growth
related: [conversion-rate-optimization, landing-page, ux-audit, social-proof]
service: { label: "conversion optimization", href: "/services#conversion-optimization" }
sources:
  - { name: "Nielsen Norman Group: A/B testing 101", url: "https://www.nngroup.com/articles/ab-testing/" }
  - { name: "Nielsen Norman Group: Conversion rates", url: "https://www.nngroup.com/articles/conversion-rates/" }
updated: "2026-12-31"
---

Version A is what you have now. Version B has one change. Because both run at the same time, a holiday or a news story affects them equally, and the difference that remains comes from your change.

```short
# In short
Two versions, shown **at the same time** to randomly chosen visitors, and one metric that decides.
You need thousands of visitors per version. Without them, the result is noise.
Test big questions such as the offer and the headline before small ones such as a color.
```

## How do you run an A/B test?

Nielsen Norman Group describes [four steps](https://www.nngroup.com/articles/ab-testing/) before the start:

1. **Hypothesis.** "Showing the price on the first screen will bring more trials, because people ask about it in sales calls."
2. **Change.** One element, so you know what caused the result.
3. **Metrics.** The one you want to improve, and one that must not get worse.
4. **Duration.** Calculated from the sample you need, and at least one to two weeks.

Then leave it alone until the planned end. Stopping when the numbers look good is the most common way to fool yourself.

```flow
# From an idea to a decision
Hypothesis | What you will change and why it should help.
Sample | How many visitors you need, worked out in advance.
Run | Both versions at once, for full weeks.
Decide | Keep the winner, or keep the original.
```

Run for full weeks, because people behave differently on a Tuesday morning and a Sunday evening. A test that covers ten days counts one weekend and two Mondays, and that alone can tilt the result.

## How much traffic do you need?

More than most startups expect. In Nielsen Norman Group's example, a page with a 3% rate that hopes to detect a 20% improvement needs [about 13,000 users](https://www.nngroup.com/articles/ab-testing/). The lower your rate and the smaller the change, the more you need.

| Your situation | Better method |
|---|---|
| Thousands of conversions a month | A/B tests, also of small changes |
| Hundreds | Tests of large changes only |
| Dozens | Interviews, usability tests, before and after comparison |

```chart
# Visitors needed for each version, starting from a 3% conversion rate
To detect 10% more | 53208 | 53,208
To detect 20% more | 13911 | 13,911
To detect 30% more | 6451 | 6,451
*To detect 50% more | 2514 | 2,514
^ Our calculation with the usual settings: 95% significance and 80% power, two-sided. "20% more" means from 3% to 3.6%.
```

The pattern matters more than the exact figures. Halving the effect you want to detect takes about four times the visitors. That is why a small site should test bold changes: a new offer can move the rate by half, and a new button color can't.

Your starting rate counts too. With the same settings and a 20% improvement, a page at 1% needs about 42,700 visitors per version and a page at 5% about 8,200.

## What is statistical significance?

It tells you how surprised you should be. The usual level of 95% means that a difference this large would be rare if both versions were in fact equal. It doesn't say that the improvement is large, or that it matters to the business. A result can be significant and useless.

## What are the most common A/B testing mistakes?

- **Stopping early.** Results swing in the first days. If you check every morning and stop at the first good one, you will find a winner in two identical pages.
- **Changing several things.** The new version wins and nobody knows why.
- **Counting the wrong thing.** More clicks on "Start trial" are worth little if fewer people finish the setup.
- **Ignoring who took part.** A test during a big campaign tells you about campaign visitors.
- **Forgetting the result.** Write down what you tested, what happened and what you believe now. In a year, someone will suggest the same test.

## What is worth testing?

- The offer and its price.
- The headline, meaning what you promise and not how you phrase it.
- What people see before they have to sign up.
- The number of steps in a form.
- Proof: which customer, which number, where on the page.

The color of a button is the famous example and rarely the one that pays.

## How does Synq handle A/B testing?

Synq calculates the sample before proposing a test. If the traffic isn't there, we say so and use interviews and direct improvements. If it is, we design, build and evaluate the test and keep the version that wins. This belongs to [conversion optimization](/services#conversion-optimization).

## Common questions about A/B testing

### Does A/B testing hurt SEO?

Not if it is done properly. Show search engines and people the same thing, use temporary redirects if the versions have different addresses and end the test when you have a result.

### What is multivariate testing?

It tests several elements in all combinations at once. It shows how they affect each other and needs far more traffic than an A/B test.

### What if neither version wins?

Keep the original. You have learned that this change doesn't matter to visitors, so look for a bigger question.
