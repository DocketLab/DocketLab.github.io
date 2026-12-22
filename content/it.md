+++
title = "For IT teams"
eyebrow = "Start here"
lead = "Architecture, requirements, security model and network flows of the projects, in one page, with links to the full reference."
audience = "it"
+++

This page is the technical summary for whoever installs, secures or audits DocketLab's projects in a patent practice. Each section links to the project's own reference, which documents every setting. The attorneys you work with have [their own page](/attorneys/), which explains the decisions they will have to make; reading it will save you a few meetings.

## The projects at a glance

| Project | What it is | Status |
|---|---|---|
| [Anteria](/anteria/) | An MCP server: tools for AI assistants to search patent, scientific and web sources | Early version (0.1.0), MIT |
| [Rules language](/rules-language/#for-it-teams) | A command-line compiler for patent deadline rules, built from source with Rust; its page gives its commands | Early version (0.1.0), MIT |
| [Hermes setup](/hermes/) | An Ansible playbook that deploys a private team of AI agents on your own servers | Coming soon |

## Anteria

### Deployment patterns

| Pattern | When | How |
|---|---|---|
| **Desktop** | One attorney, no shared access | The `anteria` program, double-clicked. Listens on `127.0.0.1:8737`, data in the user profile. No configuration |
| **Team server** | Several users, or clients on other machines | `anteria-server --env anteria.env` as a systemd service, `ANTERIA_BIND` on loopback, a TLS reverse proxy in front |

For a team server, the essentials from [Configuration](/anteria/configuration/):

- Put it behind a **TLS reverse proxy**, and set `ANTERIA_COOKIE_SECURE=true` (secure cookie and HSTS). Set `ANTERIA_TRUST_PROXY=true` only if the proxy sets `X-Forwarded-For` and the server cannot be reached around it.
- Streamed responses are sent with `X-Accel-Buffering: no`, so nginx does not buffer them.
- Choose where the **master key** lives in the install wizard: a key file (unattended restarts) or a passphrase (nothing on disk can decrypt the secrets, and `/mcp` answers 503 until an admin unlocks it after each restart).
- **Back up** the database and, separately, the key file or the passphrase.
- Turn on **two-factor sign-in** for admin accounts.

{{% steps %}}

### Install and start

Download a release binary or build with `cargo build --release`, copy `.env.example` to `anteria.env`, and run `anteria-server --env anteria.env`.

### Run the setup wizard

Use the one-time code from the log at `/admin/setup`: admin account, master key storage, two-factor sign-in.

### Enter the sources' credentials

On the **Services** page: an EPO OPS consumer key and secret at the least; optionally USPTO, Brave Search, OpenAlex, CORE.

### Create accounts and tokens

One account per person, with the tools, sources and limits it may use. Each person creates tokens for their clients, narrowed further.

{{% /steps %}}

Full walkthrough: [Getting started](/anteria/getting-started/).

### Confidentiality controls

Every tool is labelled **content query** (words describing an invention leave the server), **number lookup** (only publication numbers or CPC symbols) or **nothing** (answered locally). Access is the intersection of server switches, account grants and token grants, so a token for unpublished matters can be limited to number lookups and local tools. An admin can mark a service **Trusted** after reviewing its terms; the mark is audited and shown on the public `/doc` page, but grants nothing by itself. Details: [Data and security](/anteria/data-and-security/), [Access control](/anteria/access-control/).

Anteria controls what reaches the sources. What the user types, and the tool results, go to the **AI provider** of the MCP client, which is outside Anteria's control: that choice belongs in the firm's policy.

### Outbound destinations

EPO OPS (`ops.epo.org`), the USPTO Open Data Portal, OpenAlex, arXiv, Crossref, CORE, the Brave Search API, the Internet Archive, Common Crawl and Software Heritage, each only when configured and used. The exact list, with what each receives, is on the server's **Services** page and in [Sources](/anteria/sources/). Anteria paces itself to the quotas EPO OPS announces, so that a shared account is not suspended: [Fair use](/anteria/fair-use/).

## Responsibilities after installing Anteria

| Task | What it takes |
|---|---|
| Security updates of the OS | Yours |
| Updating the software | Replace the binary; read the release notes |
| Backups | The database, and the master key kept apart |
| Watching | The admin dashboard and audit log |
| Revoking access | Disable a token or an account; it takes effect at once |
| Stopping everything | Stop the service |

## Report a problem

Questions, installation help and experience reports: the [DocketLab discussions](https://github.com/orgs/DocketLab/discussions). Bugs: an issue in the project's repository on GitHub ([Anteria](https://github.com/DocketLab/anteria/issues), [rules language](https://github.com/DocketLab/kalends-rules-lang/issues)). For a **security** problem, do not open a public issue: see [Contribute](/contribute/#reporting-a-security-problem).
