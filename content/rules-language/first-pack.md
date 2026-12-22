---
title: Your first pack, step by step
navTitle: Your first pack
description: "From an empty folder to a rule pack that the rules engine has checked: the pack file, a calendar, one rule, its examples worked out by hand, then compiling and checking."
weight: 1
audience: everyone
---

This page walks through a whole pack: one rule, from the text of the law to a checked rule pack. The office is **XX**, a fictional office, and every figure is made up. The other pages explain each part in detail; this one shows how they fit together.

You need a text editor, and krc installed (see [Compiling and checking](/rules-language/commands/#installing-krc); your IT team can do it). Writing `.krl` files needs nothing else.

{{% steps %}}

### Make a folder for the pack

A pack is a **folder**. Its name is up to you; call it after the pack:

```text
xx-example/
  pack.krl
  calendars/example-office.krl
  rules/prosecution.krl
```

Only `pack.krl` is required by name. The compiler reads every file ending in `.krl` in the folder and its sub-folders, so you can organise the rules as you like: by procedure, by chapter of the regulations, one file per person writing.

### Describe the pack

`pack.krl` says what the pack is, who wrote it and under which licence:

```krl
pack xx-example
  version 0.1.0
  format 1
  jurisdictions XX
  author "DocketLab"
  licence CC-BY-4.0
  published 2026-12-19
  changelog
    0.1.0 "First draft. INDICATIVE, not verified by a practitioner."
```

Indentation matters: two spaces for each level, never a tab. Each clause is explained in [Calendars and the pack file](/rules-language/calendars-and-packs/#the-pack-file).

### Give the office calendar

A deadline that falls on a day the office is closed moves to the next working day (or the previous one, depending on the rule). The compiler needs to know which days those are:

```krl
calendar EXAMPLE
  weekend saturday, sunday
  holidays
    2024-01-01 "New Year's Day"
    2024-05-01 "Labour Day"
    2024-12-24 to 2024-12-26 "Winter holidays"
  closures
    2024-03-11 to 2024-03-12 "Office closed: power failure"
```

### Read the law, then write the rule

Suppose the XX Patent Regulations say, in rule 12(1):

> *The applicant shall respond to an office action within four months of its notification. The notification is deemed received fifteen days after it is mailed.*

and that, after reading the practice of the office, you know that a period ending on a day that does not exist in a short month ends on that month's last day. That is the **clamp** convention. The rule is written in `rules/prosecution.krl`:

```krl
defaults
  profiles XX-national
  calendar EXAMPLE
  roll forward
  responsible attorney
  remind 30, 14, 7 days before

rule xx.oa.response "Response to an office action"
  on office_action_mailed from notification_date
  receipt presumed 15 calendar days later
  due 4 months after, clamp
  criticality fatal
  extendable
  unless done response_filed
  citation "XX Patent Regulations, rule 12(1)"
  verification "Fictional rule. Nothing to verify."
```

Read it line by line, against the statute:

- `defaults` gives the administrative values every rule of the file shares: where the rule applies (the *XX-national* profile), which calendar, which way a date rolls, who is responsible, when to remind. Legal choices are never shared: they are written on the rule.
- `on office_action_mailed from notification_date`: the event that starts the clock, and the date the period counts from.
- `receipt presumed 15 calendar days later`: the fifteen days of deemed receipt.
- `due 4 months after, clamp`: the period, with its end-of-month convention on the same line.
- `criticality fatal` and `extendable`: a right is lost if it is missed, and the office can extend it.
- `unless done response_filed`: once the response is filed, the deadline no longer applies.
- `citation` names the source, and `verification` says what remains to be checked. Both are required.

### Work out examples by hand

Under the rule, a `version` gives the date from which it applies, and its **examples**: a date in, and the dates the law gives. You work them out by hand, from the statute, with a calendar in front of you. Never copy them from a program's output: an example copied from the engine only tests the engine against itself.

```krl
  version 1 effective 2010-01-01
    examples
      2024-01-16 -> nominal 2024-05-31, due 2024-05-31
      2024-01-31 -> nominal 2024-06-15, due 2024-06-17
        note "Month-end anchor; the nominal date is a Saturday"
      2024-02-29 -> nominal 2024-07-15, due 2024-07-15
      2024-03-01 given done response_filed -> skipped
```

Take the second line. The office action is mailed on 31 January 2024. It is deemed received 15 days later, on 15 February. Four months after 15 February is 15 June: the **nominal** date, the one the law gives. 15 June 2024 is a Saturday, so the deadline rolls forward to Monday 17 June: the **due** date. The last line says that once the response is filed, the rule gives nothing.

A rule needs examples for the awkward cases: a 29 February, the last day of a month, a date that rolls. The compiler refuses a rule that lacks them; [Examples and coverage](/rules-language/examples/) says exactly which are needed and how to work them out.

### Compile

```shell
krc compile xx-example -o xx-example.yaml
```

If something is wrong, krc writes nothing and lists every problem, each with its file, line and column, in plain words. Leave out the convention, for instance, and it says:

```text
xx-example/rules/prosecution.krl:11:16: error: a period in months or years needs an end-of-month convention: add `, clamp`, `, overflow` or `, end of month`. They can give different dates (31 January + 1 month is the end of February with `clamp` or `end of month`, early March with `overflow`), so none is assumed
krc: the pack was refused (1 error); nothing was written
```

Correct the line and compile again. When it succeeds, `xx-example.yaml` is the rule pack: a readable file with every rule written out in full, which the rules engine reads.

### Have the engine check the examples

Compiling proves the rules are complete, not that your examples are right. The rules engine judges that:

```shell
krc check xx-example --runner "uv run --project <kalends-rules-lang>/engine kalends-pack-check"
```

where `<kalends-rules-lang>` is the folder of your copy of the krc repository, whose `engine/` folder holds the rules engine ([Compiling and checking](/rules-language/commands/#checking-with-the-engine) says what it needs). The engine computes every example and compares the result with the dates you wrote (krc compiles the pack to a temporary file, whose name is the first thing printed):

```text
/tmp/krc-check-1113953-1797704599198096450/xx-example.yaml: OK: 1 rule version(s), 4 fixture(s), 0 failing, 0 gap(s)
```

If an example fails, it says which one, what you expected and what the rule gives. Then **go back to the statute**: either the example is wrong (a miscounted day, a forgotten holiday) or the rule says something other than the law. Never change the example just to match the engine.

### Lay out the files

```shell
krc fmt xx-example
```

rewrites the files in one standard layout (indentation, spacing, long citations wrapped), so that every pack reads the same and a review shows only real changes. It never changes what the compiler reads.

{{% /steps %}}

The pack is ready for review. Before anyone relies on it, a qualified practitioner checks every rule against the current law and practice of the office, and records it in each rule's `verification` note. Until then, the pack is **indicative**.
