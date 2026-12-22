---
title: Rules language
navTitle: Rules language
description: "A small language for writing patent deadline rules the way the law states them, and krc, the program that turns them into rule packs with their test cases. Open source (MIT)."
audience: everyone
status: "Early version (0.1.0)"
cascade:
  type: docs
  audience: it
---

{{% callout tone="warn" title="An early version, and no rules written yet" %}}
The language and its compiler, krc, are in their first version (0.1.0). **No real deadline rule has been written with it yet**; the examples on this page are for a fictional office, with made-up figures.
{{% /callout %}}

## In plain language

Docketing software computes a firm's deadlines from **rules**: "the response to an office action is due four months after its notification", and so on, for every office and every procedure. A wrong rule gives a wrong date on every case it touches, so a rule has to say exactly what the law says and leave nothing to a guess. One month after 31 January is the end of February under one office's practice and early March under another's.

The **rules language** is a way of writing those rules that a patent attorney or paralegal can read and check against the statute, without knowing anything about software. It is meant for **anyone who writes or reviews deadline rules**: a firm keeping its own rules, a docketing team, or an author publishing rules for others to use. A rule for a fictional office, *XX*, reads:

```krl
rule xx.oa.response "Response to an office action"
  on office_action_mailed from notification_date
  receipt presumed 15 calendar days later
  due 4 months after, clamp
  criticality fatal
  extendable
  unless done response_filed
  citation "XX Patent Regulations, rule 12(1)"
  verification "Fictional rule. Nothing to verify."

  version 1 effective 2010-01-01
    examples
      2024-01-31 -> nominal 2024-06-15, due 2024-06-17
      2024-03-01 given done response_filed -> skipped
```

A program, **krc**, turns a folder of such rules into a **rule pack**: one readable file holding every rule with every detail spelled out, its legal source, and its test cases. A **rules engine** reads rule packs and computes deadlines from them. It lives beside krc, open source like it.

### What it promises

- **No legal choice is ever assumed.** Whether a period in months clamps to the end of a short month (`clamp`), runs over into the next one (`overflow`) or always ends on the last day (`end of month`) is written on every rule. So are the criticality, whether the period can be extended, the legal source, and what remains to be checked. A rule that leaves one out is refused, with a message that says what to write.
- **Every rule carries its own test cases**, worked out by hand from the law: a date in, the expected dates out. They must include the awkward cases: a 29 February, the last day of a month, a deadline falling on a holiday, a presumed date of receipt. A rule without them is refused.
- **The engine is the judge.** krc does no date arithmetic of its own. `krc check` hands the pack to the rules engine, which runs every test case and says whether the rules give the dates their authors expect. There is never a second calculator that could disagree with the first.
- **Rules change by versions, not by edits.** When the law changes, a rule gets a new version with the date it takes effect, and the old version stays, so a deadline computed three years ago can still be explained.

## Writing rules: the guide

{{< cards >}}
  {{< card link="/rules-language/first-pack/" title="Your first pack" icon="fa-solid fa-play" subtitle="From an empty folder to a pack the engine has checked, step by step." >}}
  {{< card link="/rules-language/writing-rules/" title="Writing a rule" icon="fa-solid fa-pen" subtitle="Every clause, in the order you meet them in the law, with the end-of-month conventions." >}}
  {{< card link="/rules-language/examples/" title="Examples and coverage" icon="fa-solid fa-list-check" subtitle="Working out the dates by hand, the awkward cases every rule needs, and what to do when the engine disagrees." >}}
  {{< card link="/rules-language/versions/" title="When the law changes" icon="fa-solid fa-code-branch" subtitle="Versions, effective dates, and replacing a clause." >}}
  {{< card link="/rules-language/calendars-and-packs/" title="Calendars and the pack file" icon="fa-solid fa-calendar-days" subtitle="Office calendars, the pack file, dependencies, and the writing rules of every file." >}}
  {{< card link="/rules-language/commands/" title="Compiling and checking" icon="fa-solid fa-terminal" subtitle="Installing krc, its commands, the engine's check, and a repository of rules." >}}
  {{< card link="/rules-language/reference/" title="Clause reference" icon="fa-solid fa-table-list" subtitle="Every clause on one page." >}}
{{< /cards >}}

## Rules for everyone

DocketLab will publish the rules it writes with the language as rule packs under the **CC-BY-4.0** licence: anyone may reuse and share them, provided they credit the author. **None is written yet.** Each rule will be **indicative** until a qualified practitioner has verified it against the current law and practice of the office concerned, and adopting a rule pack never transfers the professional responsibility for it: a firm that imports one verifies each rule before relying on it.

## Licences

The language, krc and the rules engine are **open source**, under the **MIT** licence. Writing rules and compiling them into packs needs krc only; having them checked needs the engine too, from the same repository.

## For IT teams

| | |
|---|---|
| **What it is** | `krc`, a compiler from `.krl` source files to rule packs: YAML, pack format 1, with a SHA-256 checksum; and the rules engine, `kalends_engine`, which computes deadlines from packs and judges them (`kalends-pack-check`). The pack format is the only interface between them |
| **Stack** | krc: Rust (1.85 or later), a hand-written parser, one dependency (`sha2`). The engine: Python 3.12 or later, one dependency (PyYAML), managed with `uv`. Tested on Linux |
| **Outside parties** | None: it reads and writes local files, and opens no network connection |
| **Install** | Build from source with Cargo, which gives `target/release/krc` ([Installing krc](/rules-language/commands/#installing-krc)). There are no prebuilt binaries |
| **Maturity** | krc 0.1.0, the first release; engine 0.2.0, with its tests. CI has the engine judge the sample packs on every change |
| **Licence** | MIT (open source); the repository, [DocketLab/kalends-rules-lang](https://github.com/DocketLab/kalends-rules-lang) |

The commands, their options and the engine's check are described in [Compiling and checking](/rules-language/commands/).

### The DocketLab rules

The rules DocketLab writes live in their own repository, `DocketLab/kalends-rules` (CC-BY-4.0, not public yet): the `.krl` sources in `packs/`, and the compiled packs in `dist/`, committed so that a firm can read and import a pack without installing anything. Its CI builds krc at the commit of its release and refuses a compiled pack that differs from its sources.
