---
term: AI agent
lines: ["What is", "an AI agent?"]
title: "What is an AI agent? Agents vs chatbots and workflows | Synq"
description: "An AI agent plans its own steps and uses tools to reach a goal. How it differs from a chatbot, where it helps a startup and what can go wrong."
lede: "An agent doesn't only answer, it acts. That makes it useful and risky at once. Here is how to decide whether you need one."
definition: "An AI agent is a system in which a language model decides its own steps and uses tools, such as search, code or other software, to complete a task."
category: ai
related: [model-context-protocol, retrieval-augmented-generation, vibe-coding, llms-txt]
service: { label: "AI workflows", href: "/services#ai-workflows" }
sources:
  - { name: "Anthropic: Building effective agents", url: "https://www.anthropic.com/engineering/building-effective-agents" }
  - { name: "Model Context Protocol: Introduction", url: "https://modelcontextprotocol.io/docs/getting-started/intro" }
updated: "2026-12-31"
---

You give it a goal instead of an instruction for every step. "Find out why signups fell last week" may lead it to open the analytics, compare two days, read the release notes and come back with an explanation.

```short
# In short
An agent **chooses its own steps**. A workflow follows steps that someone wrote down.
If you can describe the steps, build the workflow. It is cheaper and easier to test.
Give an agent a narrow job, few tools and a person who approves anything final.
```

## Agent, workflow or chatbot: what is the difference?

Anthropic draws a line that is useful when you compare offers. In a workflow, models and tools follow [paths someone wrote in code](https://www.anthropic.com/engineering/building-effective-agents). In an agent, the model directs its own process.

| | Chatbot | Workflow | Agent |
|---|---|---|---|
| Does | Answers | Follows fixed steps | Chooses its steps |
| Predictable | Fairly | Very | Less |
| Good for | Questions | The same task every day | Open tasks with an unknown path |
| Main risk | A wrong answer | A step that breaks | A wrong action |

```flow
# What an agent does, again and again until the task is done
Goal | "Find out why signups fell."
Plan | It decides what to look at first.
Act | It uses a tool and gets a result.
Check | It compares the result with the goal and goes on or stops.
```

The loop between acting and checking is what makes it an agent. It is also where cost and mistakes come from, because each round is another call to a model and another chance to go the wrong way.

## When does a startup need an agent?

Less often than the market suggests. The same article recommends the simplest solution that works, and adding complexity only when it is needed. If you can write the steps down, build a workflow. It is cheaper, faster and easier to test.

An agent earns its place when the path differs each time: research, support cases that cross several systems, or code changes that need reading before writing.

## Which patterns come before a full agent?

Anthropic describes [five workflow patterns](https://www.anthropic.com/engineering/building-effective-agents) that solve many tasks without handing over control. They are worth knowing, because a supplier may call any of them an agent.

| Pattern | How it works | Example |
|---|---|---|
| Prompt chaining | One step after another, each using the last result | Outline, draft, then translation |
| Routing | Sort the request first, then treat each kind differently | Refund, bug or sales question |
| Parallelization | Several calls at once, then combine | Three reviews of one contract |
| Orchestrator and workers | One model splits the task and hands out the parts | A change across many files |
| Evaluator and optimizer | One writes, another criticizes, repeat | Copy that must meet a style guide |

## What should be in place before an agent goes live?

- A narrow job with a clear end.
- Access to only the tools and data that job needs.
- A person who approves anything that can't be undone, such as sending, paying or deleting.
- A record of what it did and why.
- A set of real cases to test against each time you change it.

```pair
+ Safe to let it run
Reading documents and data
Drafting a reply or a report
Sorting and labeling
Working in a copy or a preview
- Ask a person first
Sending something to a customer
Paying, refunding, ordering
Deleting or overwriting
Changing who has access
```

Start with the first list only. After a few weeks of records you will see which approvals are always yes, and you can lift those one by one.

## What does an agent mean for product design?

People need to see what the agent is doing, correct it halfway and undo the result. A chat box alone hides all three. Good agent interfaces show the plan before the action, mark what is uncertain and make "stop" easy to find.

## How do agents affect your website?

Agents also visit websites on behalf of people: they compare plans, read documentation and fill in forms. Clear HTML, real labels on fields and prices in plain text help them for the same reason they help someone using a screen reader.

## How does Synq handle AI agents?

Synq builds agent workflows for marketing work, such as updating and reporting on a site, with a person approving each change. We also design the interfaces of AI products. Start with [AI workflows](/services#ai-workflows) or [product design](/services/product-design).

## Common questions about AI agents

### Is ChatGPT an AI agent?

It can act as one when it browses, runs code or uses connected apps to finish a task. When it only answers a question from what it knows, it works as a chatbot.

### Are AI agents reliable?

For narrow tasks with checks, they can be. Small mistakes add up over many steps, so long tasks without review are where they fail.

### Do agents replace employees?

They replace tasks. Someone still has to choose the goal, judge the result and answer for it.
