+++
title = "Why DocketLab"
eyebrow = "About"
lead = "Patent attorneys handle their clients' most valuable secrets: inventions before they are filed. The tools they use with AI should be theirs."
+++

## Project status

{{% callout tone="warn" title="Work in progress" %}}
DocketLab is young. Its projects work, but they are **early versions**: they are still changing, and they have not yet been used for long in a real practice. **Do not rely on them for client work yet.**
{{% /callout %}}

| Project | Status | What has been tested |
|---|---|---|
| [Anteria](/anteria/) | Early version (0.1.0), no formal release yet | Automated tests: unit tests, end-to-end tests against a simulated EPO service, and a smoke test with an MCP client; see [Development](/anteria/development/) |
| [Hermes setup](/hermes/) | Coming soon | Not yet published |
| [Rules language](/rules-language/) | Early version (0.1.0), no real rules written yet | Automated tests on every change, comparing its output with rule packs that the rules engine has read and checked |
| This website | New | Its links and images are checked on every change; some pages may still be incomplete |

What this means for you:

- **Try them on test data**: public patents, non-confidential documents, a spare computer or server. Not on unpublished inventions or client files.
- **Expect changes.** Settings, behaviour and documentation can change from one version to the next. Read what changed before updating, and keep backups.
- **Check what they produce.** As with any AI tool, verify every document and conclusion before it reaches a client.
- **Tell us what you find.** Problems, surprises and missing explanations help the projects mature: see [Contribute](/contribute/).

This section, and the banner at the top of every page, will change when the projects are ready for client work.

## The problem

AI assistants are becoming useful for patent work: reading long documents, searching prior art more widely, preparing reports. Most of them are **hosted services**: the software runs on the vendor's computers, the access keys to databases are the vendor's, and the firm's questions, documents and results pass through systems it neither sees nor controls.

For most professions that is a matter of convenience. For patent attorneys it is a matter of duty. An invention described in a search query is, until filing, confidential information that the attorney has promised to protect. Its owner may lose rights if it is disclosed. The attorney must be able to say where it went.

## What DocketLab does

DocketLab builds tools that a patent practice can **own**: install on its own computers or servers, run with its own keys, and inspect. They are designed around three commitments.

### Your tools

**Anteria** and the **rules language** are **open source**, under the permissive MIT licence: anyone can read the code, keep a copy, have it audited, and run it without asking permission or paying a fee. The deadline rules DocketLab writes with the language are to be published as open data (CC-BY-4.0). The software is **self-hostable**: no part of it depends on a DocketLab service, because there is none. Versions are **pinned and verifiable**, so the software you run today is the software you checked, and nothing updates behind your back.

### Your files

**Confidentiality comes first.** Client and case data stay on machines the practice controls. Anything sent to an outside service is **explicit** (the tool says what it sends), **minimal** (no more than the task needs), **logged** (you can see what went where) and **documented** (every outside party is listed, with what it receives). Secrets, such as the keys to paid databases, stay on the server: they are never shown to users, printed in logs or copied to clients.

### Your practice

The tools are built for **how patent attorneys work**: prior art, patent families, legal status, classification, freedom to operate, deadlines. **Administrators stay in control** of who may do what: which person may use which tool, on which sources, within which limits. And the documentation is written for **non-experts as well as for whoever installs it**: every project explains itself in plain language first, then in full technical detail.

## What DocketLab is not

- **Not a hosted service.** There is no DocketLab cloud, account or subscription. You run the software, which is the point.
- **Not a law firm, and not legal advice.** The tools help professionals work; the professional judgement, and the responsibility, stay with the attorney.
- **Not a support contract.** The projects are maintained in the open, on a best-effort basis. Firms that need guaranteed support can hire any IT provider to install and look after them, since everything is documented.

## Who is behind it

DocketLab is a GitHub organization, [github.com/DocketLab](https://github.com/DocketLab), maintained by [R. VINCENT](https://www.linkedin.com/in/romain-v-59bb77255/). It is open to contributions from attorneys, paralegals, IT people and developers: see [Maintainers](/organizers/) and [Contribute](/contribute/).

## Common questions

{{< faq >}}
{{< question q="Do I need to be technical to use these tools?" open="true" >}}
To use them, no: once installed, Anteria plugs into your AI assistant. To install them, someone at ease with computers is needed: for Anteria on a single computer, a double-click; for a server, your IT team or a contractor. See [For patent attorneys](/attorneys/).
{{< /question >}}
{{< question q="Is it free?" >}}
Anteria and the rules language are: no licence fee, no per-user price. You pay for what it runs on (a computer or server), for the AI model's usage at the provider of your choice, and for the time of whoever installs and maintains it.
{{< /question >}}
{{< question q="Does DocketLab see my data?" >}}
No. There is no DocketLab server: the software runs on your machines and talks only to the services you configure. Each project's documentation lists every outside party and what it receives.
{{< /question >}}
{{< question q="Can I use it with my existing AI assistant?" >}}
Anteria works with AI assistants that support MCP, the open standard for giving assistants tools, and that let you set an access key: for example Claude Code or Mistral Vibe.
{{< /question >}}
{{< question q="Is it ready for production?" >}}
Not yet, fully. Anteria is an early version (0.1.0); Hermes setup is not yet published; the rules language is an early version (0.1.0), with no real rules written yet. Try them on non-confidential matters before relying on them, and report what you find.
{{< /question >}}
{{< /faq >}}
