+++
title = "For patent attorneys"
eyebrow = "Start here"
lead = "What these tools can do for your practice, where your clients' information goes, and what it costs. No technical background needed."
audience = "everyone"
+++

This page is for the attorney, partner or practice manager who decides whether to use AI tools, and who answers for them. It explains the ideas behind DocketLab's projects in everyday words. When a technical word is unavoidable, it is explained, and the [glossary](/glossary/) has the rest. Your IT team has [its own page](/it/).

## AI assistants in five minutes

An **AI assistant** (Claude, ChatGPT, Mistral's Le Chat...) is a program you talk to in plain language. Behind it is a **language model**: a very large statistical model, trained on huge amounts of text, that writes the most plausible continuation of a conversation. That makes it remarkably good at some tasks and unreliable at others.

| Good at | Not reliable for |
|---|---|
| Reading long documents quickly and summarising them | Facts it has not been given: it may invent a plausible but false citation, date or number |
| Comparing a claim with a prior-art document, feature by feature | Anything recent, unless it can look it up |
| Proposing search terms, synonyms and classification codes | Legal conclusions: it has no professional duty and no liability |
| Drafting a first version of a report, a letter or a table | Knowing what it does not know |

Two things change the picture.

**Tools.** On its own, a model can only answer from what it learned. Given **tools**, it can act: run a search in a patent database, fetch a document, check a legal status, then read the results and continue. Its answers are then grounded in real documents that you can open and check. [Anteria](/anteria/) provides such tools for patent and scientific sources.

**Agents.** An **agent** is an assistant that works on a task on its own for a while: it plans, uses several tools one after the other, writes files, and reports back when done. [Hermes setup](/hermes/), coming soon, will give your firm a team of agents of its own.

{{% callout tone="warn" title="You remain the professional" %}}
An AI assistant is a fast, tireless junior who sometimes makes things up with total confidence. Use it to search wider and to read faster, then check every document it cites and every conclusion it draws. Your professional responsibility does not move to the software.
{{% /callout %}}

## Where does the information go?

This is the question that matters most for a patent practice. Describing an invention to search for prior art means writing down what is, until filing, a client's secret.

When you use an AI tool, information can end up in three kinds of places:

| Place | What it sees | Who controls it |
|---|---|---|
| **The machine running the tool** (your computer, or your firm's server) | Everything | You, with DocketLab's projects |
| **The AI provider** that runs the language model | The conversation: what you type, the documents you give the assistant, the results of its searches | The provider, under its contract. You choose which one, and whether to run a model yourself |
| **The sources searched** (patent offices, scientific databases, search engines) | The search queries, and nothing else | The source, under its terms of use |

With a typical online AI service, all three are someone else's machines, and the service decides which sources it calls and what it keeps. DocketLab's projects bring the first place back to your firm and make the other two **visible and choosable**:

- **Anteria** labels every tool with what it sends to the source: words describing an invention, only publication numbers, or nothing. Your administrator can remove the tools that send descriptions from the people who work on unpublished inventions, and record which outside services the firm has checked and trusts. Every search is logged on your server.

{{% callout tone="info" title="Before you send an unpublished invention anywhere" %}}
Check your professional rules, your client agreements and the AI provider's contract: whether it keeps your data, for how long, where, and whether it may use it to train its models. Business and API contracts usually differ from free consumer plans on exactly these points. DocketLab's tools make the flows visible; deciding what is acceptable for each matter remains yours.
{{% /callout %}}

## "Hosted" or "self-hosted"?

Most AI products are **hosted**: you sign up on a website, and the software runs on the vendor's computers. DocketLab's projects are **self-hosted**: the software runs on computers your firm controls.

| | Hosted service | Self-hosted (DocketLab) |
|---|---|---|
| **Where it runs** | The vendor's servers, often abroad | Your computer, your office server, or a server you rent from a provider and in a country you choose |
| **Your files** | Stored by the vendor | Stored by you |
| **Access keys to databases** | The vendor's, or yours handed to the vendor | Yours, kept on your server |
| **Price** | A subscription, per user | No licence fee. You pay for the server, the AI model's usage, and someone's time |
| **If the vendor changes its terms or closes** | You follow, or you leave and lose your history | Nothing changes: you keep running the copy you have (Anteria is open source) |
| **Setting up** | Minutes | Hours to days, by someone at ease with servers |
| **Upkeep** | The vendor's job | Your IT team's or contractor's job |

Self-hosting is a trade: more control and confidentiality, in exchange for some technical work. For a solo practitioner, Anteria can run on a single computer with a double-click.

## Which project do I need?

| If you want... | Use |
|---|---|
| Your AI assistant to search patents, papers and the web for prior art, family and legal-status information, with the firm's keys and controls | [Anteria](/anteria/) |
| A private team of AI assistants your staff can chat with, on your own server | [Hermes setup](/hermes/), coming soon |

The [projects page](/projects/) compares them side by side.

## What it costs

Anteria and the rules language are free: open source, with no licence fee and no per-user price. The running costs are:

- **A computer or server.** Anteria runs on an ordinary computer or a small server.
- **The AI model's usage.** Providers charge by the amount of text processed. A long agent task costs more than a short question. Prices vary widely between models.
- **Access to some sources.** The EPO's Open Patent Services, which Anteria uses for patent data, offers free access up to a volume limit. Others are free or need an optional key.
- **Someone's time**, to install and then to look after it: updates, backups, the occasional problem.

## Questions to ask your IT team

When you hand this over, these questions help both sides:

1. Where will it run, and who can reach it from outside the office?
2. How are the access keys and passwords protected, and who holds them?
3. Which outside services will receive data, and what exactly do they receive?
4. Where are the logs, and who looks at them?
5. How is it backed up, and has a restore been tried?
6. How are security updates applied, and how often?
7. How do we switch it off quickly if something goes wrong?

Each project's documentation answers these in detail; the [page for IT teams](/it/) points to the right places.

## Read next

- [Why DocketLab](/about/): the principles behind the projects.
- [Anteria in plain language](/anteria/).
- [Glossary](/glossary/): server, MCP, token, sandbox, egress and the other words.
