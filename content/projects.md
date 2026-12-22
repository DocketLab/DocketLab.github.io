+++
title = "Projects"
eyebrow = "Projects"
lead = "Projects for patent practice: two early versions you can try, and a private team of AI agents, coming soon."
+++

| | [Anteria](/anteria/) | [Rules language](/rules-language/) |
|---|---|---|
| **In one sentence** | Gives your AI assistant tools to search prior art in patent, scientific and web sources | Lets you write deadline rules as the law states them, and turns them into rule packs with their own test cases |
| **You use it from** | Your AI assistant (Claude Code, Mistral Vibe, or another MCP client) | A text editor and a command line |
| **Typical tasks** | Novelty and prior-art searches, freedom to operate, classification, family and legal-status reports, portfolio overviews, watches | Writing, reviewing and checking deadline rules; publishing rule packs |
| **Runs on** | A Windows, macOS or Linux computer, or a server | Any computer with Rust to build it (tested on Linux) |
| **Installing it takes** | On a computer, a double-click. On a server, an IT person runs it as a service behind HTTPS | Building it from source with Rust: one command |
| **Outside parties** | The sources you enable (EPO, USPTO, literature databases, search engine, web archives), each labelled with what it receives | None: it works on local files |
| **Your controls** | Accounts, per-person and per-token permissions and quotas, trusted services, full usage log | Nothing to configure: rules are reviewed like any text, and the rules engine judges their test cases |
| **Maturity** | Early version (0.1.0) | Early version (0.1.0); no real rules yet |
| **Licence** | MIT (open source) | MIT (open source), language and rules engine; its rule packs CC-BY-4.0 |
| **Source code** | [DocketLab/anteria](https://github.com/DocketLab/anteria) | [DocketLab/kalends-rules-lang](https://github.com/DocketLab/kalends-rules-lang) |

## Which one do I need?

- **You already use an AI assistant** and want it to search patents properly, with your firm's access and controls: start with **Anteria**. A single attorney can try it on their own computer in minutes.
- **You want AI assistants that your whole team can use**, without sending conversations and documents to a hosted service: [Hermes setup](/hermes/) is coming soon.
- **You write or review deadline rules**, for your own firm or for others: the **rules language**. Its rules engine computes deadlines from the rule packs it produces and checks their test cases.

{{< cards >}}
  {{< card link="/anteria/" title="Anteria" icon="fa-solid fa-magnifying-glass" subtitle="Prior-art research for your AI assistant, with the keys kept on your server." >}}
  {{< card link="/hermes/" title="Hermes setup" icon="fa-solid fa-robot" subtitle="Coming soon: a private team of AI agents, on your own servers." >}}
  {{< card link="/rules-language/" title="Rules language" icon="fa-solid fa-scroll" subtitle="Deadline rules written as the law states them, with their own test cases. Open source." >}}
{{< /cards >}}
