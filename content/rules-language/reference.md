---
title: Clause reference
description: "Every clause of the rules language on one page: the pack file, calendars, defaults, rules, versions and examples, with what each compiles to."
weight: 7
audience: everyone
---

Every form the language accepts, on one page. `<n>` is a whole number, `<date>` is `YYYY-MM-DD`, `<name>` a name, `"<text>"` text in double quotes, and `a|b` a choice of one. The pages of this guide explain each clause; the last column says where.

## The pack file (`pack.krl`)

| Clause | Required | See |
|---|---|---|
| `pack <name>` | yes | [Pack file](/rules-language/calendars-and-packs/#the-pack-file) |
| `version <version>` | yes | |
| `format 1` | yes | |
| `jurisdictions <name>, …` | yes | |
| `author "<text>"` | yes | |
| `licence <name>` | yes | |
| `published <date>` | yes | |
| `depends on <pack> <version>` | no, repeatable | [Dependencies](/rules-language/calendars-and-packs/#packs-that-depend-on-others) |
| `changelog`, then `<version> "<text>"` lines | yes, at least one | |

## Calendars

| Clause | Required | See |
|---|---|---|
| `calendar <name>` | yes | [Calendars](/rules-language/calendars-and-packs/#calendars) |
| `weekend monday\|…\|sunday, …` or `no weekend` | yes | |
| `holidays`, then `<date> ["<label>"]` or `<date> to <date> ["<label>"]` lines; or `no holidays` | yes | |
| `closures`, then `<date> to <date> "<reason>"` lines; or `no closures` | yes | |
| `note "<text>"` | no | |

## Defaults

A file may open with one `defaults` block holding only these five clauses, which every rule of the file takes unless it states them itself:

`profiles`, `calendar`, `roll`, `responsible`, `remind` ([Defaults](/rules-language/writing-rules/#sharing-values-in-a-file-defaults)).

## Rules

| Clause | Required | Default allowed | See |
|---|---|---|---|
| `rule <id> ["<title>"]` | yes | | [Name and title](/rules-language/writing-rules/#the-name-and-title) |
| `profiles <name>, …` | yes | yes | [Defaults](/rules-language/writing-rules/#sharing-values-in-a-file-defaults) |
| `on <trigger> from <anchor>` | yes | | [What starts the clock](/rules-language/writing-rules/#what-starts-the-clock) |
| `due <n> day\|days after\|before` | one period | | [The period](/rules-language/writing-rules/#the-period) |
| `due <n> month\|months\|year\|years after\|before, clamp\|overflow\|end of month` | one period | | [Conventions](/rules-language/writing-rules/#the-end-of-month-convention) |
| `opens …` (the same forms as `due`) | one period | | [Windows](/rules-language/writing-rules/#windows-a-period-with-no-due-date) |
| `or <n> <unit> after\|before <date name>[, <convention>]` lines under the period, then `whichever is later` | no | | [Whichever is later](/rules-language/writing-rules/#whichever-is-later) |
| `closes on <event>` or `open until closed` | with `opens`, one | | [Windows](/rules-language/writing-rules/#windows-a-period-with-no-due-date) |
| `receipt presumed <n> calendar\|working days later` | no | | [Presumed receipt](/rules-language/writing-rules/#presumed-receipt) |
| `roll forward\|backward` or `no roll` | yes | yes | [Rolling](/rules-language/writing-rules/#non-working-days-rolling-and-the-calendar) |
| `calendar <name>` | yes | yes | [Rolling](/rules-language/writing-rules/#non-working-days-rolling-and-the-calendar) |
| `responsible attorney\|paralegal\|team member` | yes | yes | [Who is warned](/rules-language/writing-rules/#who-is-warned-and-when) |
| `remind <n>, … days before` or `no reminders` | yes | yes | [Who is warned](/rules-language/writing-rules/#who-is-warned-and-when) |
| `criticality fatal\|important\|routine` | yes | | [How serious it is](/rules-language/writing-rules/#how-serious-it-is) |
| `extendable` or `not extendable` | yes | | [How serious it is](/rules-language/writing-rules/#how-serious-it-is) |
| `only if <attribute> is <value> [and …]` | no, repeatable | | [Only if](/rules-language/writing-rules/#only-if) |
| `unless done <act>` | no | | [Unless done](/rules-language/writing-rules/#unless-done) |
| `when <expression>` | no | | [When](/rules-language/writing-rules/#when-a-condition-the-other-two-cannot-state) |
| `starts when <rule id> is completed` | no | | [Chaining](/rules-language/writing-rules/#a-deadline-that-follows-another) |
| `citation "<text>"` | yes | | [Citation](/rules-language/writing-rules/#citation-verification-and-notes) |
| `verification "<text>"` | yes | | [Citation](/rules-language/writing-rules/#citation-verification-and-notes) |
| `note "<text>"` | no | | [Citation](/rules-language/writing-rules/#citation-verification-and-notes) |

Each clause is written once per rule. A legal choice (the period, its convention, the presumption, the alternatives, criticality, extendability, the conditions, the citation and the verification) is never a default.

## Versions and examples

| Form | See |
|---|---|
| `version <n> effective <date>`, under the rule; clauses written under it replace the rule's clause of the same kind as a whole | [When the law changes](/rules-language/versions/) |
| `examples`, under a version, then one example per line | [Examples](/rules-language/examples/) |
| `<date> [given <fact>, …] -> nominal <date>, due <date>` | [Expected results](/rules-language/examples/#expected-results) |
| `<date> [given <fact>, …] -> opens <date>[, closes <date>]` | [Expected results](/rules-language/examples/#expected-results) |
| `<date> [given <fact>, …] -> skipped` | [Expected results](/rules-language/examples/#expected-results) |
| facts: `<attribute> is <value>`, `done <act>`, `date <name> <date>` | [Facts](/rules-language/examples/#facts) |
| `note "<text>"`, on the line after an example | [Examples](/rules-language/examples/#the-form-of-an-example) |

## Specification

The normative text is `spec/language.md` in the [kalends-rules-lang repository](https://github.com/DocketLab/kalends-rules-lang) ([installing krc](/rules-language/commands/#installing-krc)): what this guide summarises, it defines exactly.
