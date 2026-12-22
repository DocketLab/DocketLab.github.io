+++
title = "Contribute"
eyebrow = "Community"
lead = "DocketLab is built in the open. You do not need to write code to help."
+++

## Ways to help

| You are... | You can... |
|---|---|
| **A patent attorney or paralegal** | Try the tools on non-confidential matters and tell us what works and what does not. Suggest workflows (how you search, what a good report looks like). Point out where the documentation is unclear |
| **In an IT team** | Install them, and report what the documentation missed. Share your deployment notes, reverse-proxy configurations and hardening tips |
| **A developer** | Fix bugs, add sources and tools to Anteria, write tests |
| **Anyone** | Fix a typo: every documentation page has a *Suggest a change to this page* link at the bottom |

## Where things live

Everything happens on GitHub, in the [DocketLab organization](https://github.com/DocketLab), and its forum, [Discussions](https://github.com/orgs/DocketLab/discussions):

| Repository | What it holds |
|---|---|
| [anteria](https://github.com/DocketLab/anteria) | Anteria: the Rust server, its admin UI, its tests |
| [kalends-rules-lang](https://github.com/DocketLab/kalends-rules-lang) | The rules language: its specification, the compiler krc, the rules engine, their tests. MIT |
| kalends-rules (not public yet) | DocketLab's deadline rules, written in the language, and their compiled rule packs. CC-BY-4.0; ask the maintainer, [R. VINCENT](https://www.linkedin.com/in/romain-v-59bb77255/), for access until it is public |
| [DocketLab.github.io](https://github.com/DocketLab/DocketLab.github.io) | This website, including the documentation of the projects |

**Questions, ideas and experience reports** go to the [DocketLab discussions](https://github.com/orgs/DocketLab/discussions), the organization's forum: how to install, whether a tool fits a use, a workflow you would like, how you use the projects in your practice. You need a free GitHub account to post; reading needs none.

To report a **bug**, or a precise change you would like, open an **issue** in the repository concerned. Say what you did, what you expected and what happened instead; for an installation problem, include the version. **Never paste secrets, client data or real case details into an issue or a discussion**: both are public.

A change of behaviour and the documentation page that describes it travel together: when a pull request changes what a project does, open a matching pull request on this website.

## Reporting a security problem

If you find a vulnerability, **do not open a public issue**. Report it privately through GitHub's *Report a vulnerability* button, on the **Security** tab of the repository concerned, so that it can be fixed before it is made public.

## Code of conduct

Everyone who takes part, on GitHub or elsewhere, follows our [code of conduct](/code-of-conduct/).

## Licences

Contributions are accepted under each repository's licence: MIT for Anteria and the rules language and engine, CC-BY-4.0 for the deadline rules.
