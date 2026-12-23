---
title: Anteria
navTitle: Anteria
description: "Prior-art research for your AI assistant, with the keys kept on your server. A self-hosted MCP server for patents, papers and the web."
audience: everyone
status: "Early version (0.1.0-alpha.1)"
cascade:
  type: docs
  audience: it
---

![The Anteria admin dashboard: tool calls and service requests by account, token and period, in Overview, Services and Tools tabs](/images/anteria/admin/admin-dashboard.webp)

*The admin dashboard of an Anteria server: who used which tools and sources, and how much.*

## In plain language

<div class="dl-plain">

**Anteria lets an AI assistant, such as Claude, search prior art for you in the sources you already know** (Espacenet's data through the EPO, the USPTO, scientific literature, the web and its archives), while your firm keeps control of the access keys and of who may use what.

</div>

An AI assistant on its own can only answer from what it learned, which is often out of date or wrong for a precise patent question. Anteria gives it **tools**: "search the EPO for publications matching these terms", "get the family and legal status of EP 1 234 567", "find papers on this subject", "was this web page online before this date?". The assistant decides which tools to use, reads the results and reports back, citing its sources.

Your firm installs Anteria once, on a computer or a server. The administrator enters the firm's access keys to each source (for example, your EPO account) **once, on the server**: the attorneys never see or handle them. Each person then gets their own account, with only the tools and sources they need, and limits on how much they may use. Every search is recorded.

### What it can do for you

| You want to... | Anteria lets the assistant... |
|---|---|
| Check novelty before filing | Search worldwide patent publications and scientific literature, then compare the closest documents with your claims |
| Assess freedom to operate | Find in-force patents in a field, with their families, legal status and expected expiry |
| Classify an invention | Find the right CPC classes from a description, down to the finest subgroups |
| Prepare a family or legal-status report | Gather all members of a family and their legal events, in order |
| Watch a competitor or a field | Rerun a saved search every night and report what is new |
| Date a piece of non-patent prior art | Find when a web page, a document or a piece of code was first publicly online |

### Your clients' confidentiality

Searching for prior art means describing an invention, and a description sent to an outside search service leaves your firm. Anteria makes this visible and controllable:

- **Every tool says what it sends outside**: words describing an invention (a *content query*), only publication numbers or classification symbols (a *number lookup*), or nothing at all.
- The administrator can **withhold the tools that send content** from the people or the tokens that work on unpublished inventions, or limit them to the services the firm has checked and marked as **trusted**.
- The access keys to the sources are stored **encrypted** on the server.

{{% callout tone="warn" title="The AI provider is a separate question" %}}
Anteria controls what reaches the *search sources*. The conversation itself, including what you type to the assistant, goes to the AI provider that runs the assistant (for example, Anthropic for Claude), under that provider's terms. Choose the provider and its contract accordingly, or run a model yourself with [Hermes setup](/hermes/).
{{% /callout %}}

### What it takes

- **One person, one computer**: download the program for Windows, macOS or Linux, double-click it, and follow the setup page that opens in the browser.
- **A team**: someone in your IT team runs it as a service on a server, behind HTTPS; see [Getting started](getting-started/).
- **Access to the sources**: a free EPO Open Patent Services account for the patent tools; the literature and archive tools need no account. Some sources offer an optional key that raises their limits.
- **An AI assistant that speaks MCP**, the open standard Anteria uses to plug into assistants, and that can be given an access key in its settings: for example Claude Code or Mistral Vibe. Anteria does not offer the "sign in with..." (OAuth) connection that some assistants' web versions require.

{{% callout tone="info" %}}
Anteria is an **early version** (0.1.0-alpha.1). The name comes from the French *antériorité*, prior art.
{{% /callout %}}

## For the IT team

Anteria is a self-hosted [MCP](https://modelcontextprotocol.io) server, written in Rust (axum, rmcp) with a SQLite database. It exposes 23 tools over Streamable HTTP at `/mcp`, an administration UI at `/admin` and a public, self-describing documentation page at `/doc`.

```text
 MCP clients ──key──▶ /mcp ──┬─ checks: server ∩ account ∩ token, limits
                             ├─ usage log
                             └─ sources ─┬─▶ EPO OPS (paced to its fair use)
                                         ├─▶ USPTO Open Data Portal
                                         ├─▶ OpenAlex · arXiv · Crossref · CORE
                                         ├─▶ Brave Search
                                         └─▶ web archives
 People ────────────▶ /admin   (accounts, tokens, tools, limits, services, usage)
 Anyone ────────────▶ /doc     (this server's own documentation)
```

All accounts share one account or key per source. The server holds them, sealed with AES-256-GCM; people only ever see their own tokens' keys, stored as SHA-256 hashes. What each key may do is decided on the server (server switches ∩ account grants ∩ token grants, with per-period limits), and every call is logged. Source credentials never reach the clients.

{{< cards >}}
  {{< card link="/anteria/getting-started/" title="Getting started" icon="fa-solid fa-play" subtitle="Run it on a computer or a server, enter the sources' keys, create a token, connect a client." >}}
  {{< card link="/anteria/sources/" title="Sources" icon="fa-solid fa-globe" subtitle="Where the data comes from, and what each source needs." >}}
  {{< card link="/anteria/tools/" title="Tools" icon="fa-solid fa-toolbox" subtitle="The 23 tools, what each one calls and what it sends." >}}
  {{< card link="/anteria/resources/" title="Resources" icon="fa-solid fa-book" subtitle="The guides the server gives the assistant, and your own." >}}
  {{< card link="/anteria/results/" title="Results" icon="fa-solid fa-table-list" subtitle="How answers are reduced, and how status and expiry are worked out." >}}
  {{< card link="/anteria/access-control/" title="Access control" icon="fa-solid fa-key" subtitle="Accounts, tokens, server switches and limits." >}}
  {{< card link="/anteria/fair-use/" title="Fair use and response size" icon="fa-solid fa-scale-balanced" subtitle="Each source's limits, fair queues, results that fit a context." >}}
  {{< card link="/anteria/portfolios-and-watches/" title="Portfolios and watches" icon="fa-solid fa-chart-column" subtitle="Server-side statistics and scheduled reruns." >}}
  {{< card link="/anteria/admin-ui/" title="Admin UI" icon="fa-solid fa-desktop" subtitle="A tour of the pages." >}}
  {{< card link="/anteria/data-and-security/" title="Data and security" icon="fa-solid fa-shield-halved" subtitle="Where requests go, trusted services, encrypted credentials." >}}
  {{< card link="/anteria/configuration/" title="Configuration" icon="fa-solid fa-gear" subtitle="Environment variables, deployment." >}}
  {{< card link="/anteria/protocol/" title="Protocol" icon="fa-solid fa-plug" subtitle="Transport, streaming, versions and authentication answers." >}}
  {{< card link="/anteria/development/" title="Development" icon="fa-solid fa-code" subtitle="Tests, lints and the smoke test." >}}
{{< /cards >}}

{{% callout tone="info" %}}
A running server documents itself at `/doc`, without signing in: every tool's description as the model reads it, its parameters, the resources and settings, with the server's current figures. These pages describe the project; `/doc` describes one installation.
{{% /callout %}}

Source code: [DocketLab/anteria](https://github.com/DocketLab/anteria) on GitHub, MIT licence.
