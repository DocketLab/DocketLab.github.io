---
title: Writing a rule
description: "Every clause of a rule, in the order you meet them in the law: the trigger and anchor, the period and its end-of-month convention, presumed receipt, whichever is later, windows, rolling, reminders, criticality, conditions, chaining, citation and verification."
weight: 2
audience: everyone
---

A rule turns one provision of the law into something a docketing system can apply: *this event starts the clock, the period runs from this date, for this long, and ends on this day*. This page takes the clauses of a rule one at a time. Every example concerns the fictional office **XX**; every figure is made up.

A whole rule reads like this:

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
      ...
```

The clauses come under the `rule` line, indented by two spaces; their order does not matter, but each is written once. The versions and their examples come last ([When the law changes](/rules-language/versions/), [Examples and coverage](/rules-language/examples/)).

## The golden rule: no legal choice is assumed

The language never fills in a legal choice for you. The end-of-month convention, the counting of a presumed receipt, the criticality, whether a period can be extended, the citation and what remains to be verified are written on **every rule**. A rule that leaves one out is refused, with a message that says what to write. Two practitioners reading the same statute can disagree; the rule must show which reading it takes, so that the reviewer can see it.

## The name and title

```krl
rule xx.oa.response "Response to an office action"
```

The **id** (`xx.oa.response`) is how the pack, the firm's docketing system and other rules refer to the rule. It is made of lower-case words joined by dots; start it with the office, then the procedure. It never changes once the pack is published: a change of the law is a new [version](/rules-language/versions/), not a new id.

The **title** in quotes is optional but recommended: it is what a person reading the pack sees first.

## What starts the clock

```krl
  on office_action_mailed from notification_date
```

After `on` comes the **trigger**, the event that starts the clock; after `from`, the **anchor**, the date the period counts from. Both are names in lower case, with underscores between words. They must be the names the firm's docketing system uses for its events and dates: agree on them with whoever sets up the system, and keep them the same across all your rules.

## The period

```krl
  due 10 days after
  due 4 months after, clamp
  due 1 year after, end of month
  due 1 month before, clamp
```

`due` gives the period: a number, a unit (`day`, `days`, `month`, `months`, `year`, `years`) and a direction, `after` or `before` the anchor. `due 0 days after` is the anchor itself.

### The end-of-month convention

**A period in months or years states its end-of-month convention on the same line.** It says what happens when the anchor's day does not exist in the month where the period ends: 31 January plus one month, 30 August plus six months. Offices and courts do not all answer the same way, so the language makes you choose:

| Convention | What it does | 31 January 2024 + 1 month | 30 April 2024 + 1 month |
|---|---|---|---|
| `clamp` | keeps the anchor's day; in a month that is too short, takes its last day | 29 February | 30 May |
| `overflow` | keeps the anchor's day, and carries the days that do not exist into the next month | 2 March | 30 May |
| `end of month` | always takes the last day of the month where the period ends | 29 February | 31 May |

A period in days has no convention, and writing one is refused. A period in months without one is refused too, with a reminder of the three choices. There is no default, and no way to declare one for a file: each rule is read against its own statute.

### Counting backwards

A period that ends *before* an event uses `before`. A date that falls on a day the office is closed usually has to move **earlier**, not later, so such a rule normally says `roll backward`:

```krl
rule xx.hearing.submissions "Written submissions before a hearing"
  on summons_issued from hearing_date
  due 1 month before, clamp
  roll backward
  criticality important
  not extendable
  citation "XX Patent Regulations, rule 45"
  verification "Fictional rule. Nothing to verify."
```

With the hearing on Tuesday 4 June 2024, one month before is Saturday 4 May, and the deadline moves back to Friday 3 May.

## Presumed receipt

```krl
  receipt presumed 15 calendar days later
  receipt presumed 10 working days later
```

Many laws count a period from the day a notification is **deemed received**, a fixed number of days after it was sent. With this clause, the period runs from the presumed date of receipt instead of the anchor. Say whether the days are `calendar` days or `working` days of the rule's calendar: the word is required, because the two can be a week apart. With `working`, the days the office is closed (weekends, holidays, closures) are skipped.

For example, with `receipt presumed 10 working days later`, a notification of Thursday 7 March 2024 at an office closed on 11 and 12 March is deemed received on Monday 25 March.

## Whichever is later

Some periods end on the later of two dates: *22 months from the priority date or 3 months from the transmittal of the report, whichever expires later*. Write the second period on an `or` line under the `due` line, and end the group with `whichever is later`:

```krl
rule xx.demand "Demand for examination"
  on report_transmitted from priority_date
  due 22 months after, clamp
    or 3 months after report_date, clamp
    whichever is later
  criticality fatal
  not extendable
  citation "XX Patent Act, section 40"
  verification "Fictional rule. Nothing to verify."
```

Each `or` line is a period counted from **another named date**, with its own convention. The line `whichever is later` is required: the rule then reads as the law states it, and an `or` without it is refused rather than guessed at. A presumed receipt applies to the main anchor only. The date is rolled once, after the later date is chosen.

## Windows: a period with no due date

Some periods are not a deadline but a **window**: something may be done from one date until an event nobody can date in advance. Write `opens` instead of `due`, then say what closes the window:

```krl
rule xx.divisional "Divisional filing window"
  on application_filed from filing_date
  opens 0 days after
  closes on grant_or_refusal
  criticality important
  not extendable
  citation "XX Patent Act, section 25"
  verification "Fictional rule. Nothing to verify."
```

- `closes on <event>`: the window closes when that event happens (here, grant or refusal of the application).
- `open until closed`: no event closes it; a person closes it.

One of the two is required. The opening date is **never rolled**: a window requires nothing on a given day, and moving its start would only shorten it. A window rule still names a rolling direction and a calendar, which it usually takes from the file's [defaults](#sharing-values-in-a-file-defaults).

## Non-working days: rolling and the calendar

```krl
  roll forward
  calendar EXAMPLE
```

- `roll forward`: a due date on a day the office is closed moves to the next working day. This is the usual case.
- `roll backward`: it moves to the previous working day, for periods that end before an event.
- `no roll`: it stays where it is, if the law says so.

`calendar` names the office calendar that says which days are working days ([Calendars](/rules-language/calendars-and-packs/#calendars)). It must be in the pack, or in a pack this one depends on.

## Who is warned, and when

```krl
  responsible attorney
  remind 30, 14, 7 days before
```

`responsible` is `attorney`, `paralegal` or `team member`: who in the firm the deadline is assigned to. `remind` gives the days before the due date on which a reminder is sent; `no reminders` says there are none. These are the firm's choices, not the law's, which is why they may be shared as [defaults](#sharing-values-in-a-file-defaults).

## How serious it is

```krl
  criticality fatal
  extendable
```

- `criticality fatal`: a right is lost if the deadline is missed.
- `criticality important` or `criticality routine` for the others.
- `extendable` or `not extendable`: whether the office can extend the period.

Both are legal statements and are required on every rule.

## When the rule applies

By default a rule applies every time its trigger happens. Three clauses narrow it. Use the first two whenever they can say what you mean; they read like the law.

### Only if

```krl
  only if entity_size is small
  only if language is "fr"
```

The rule applies only when the fact has that value. Several `only if` lines all have to hold; you can also join them on one line with `and`. The value is a word, or text in quotes. When the law gives two different periods for two kinds of applicant, write **two rules** with two ids, one `only if` each, so that each has its own citation and examples.

If the firm has not recorded the fact (the entity size is unknown), the engine reports an error instead of skipping the rule: a missing fact must be noticed, never silently give no deadline.

### Unless done

```krl
  unless done response_filed
```

The rule gives nothing once the act is recorded as done: no deadline to answer an office action that has already been answered.

### When: a condition the other two cannot state

```krl
  when attributes.language in ["fr", "de"]
```

For the rare condition the other two cannot express, `when` takes a short formula, at most 500 characters, which the engine evaluates. It can read:

- `anchor`, the date the rule counts from;
- `attributes.<name>`, a recorded fact such as the language;
- `dates.<name>`, another recorded date;
- `done.<act>`, true if the act is recorded as done.

It can compare (`==`, `!=`, `<`, `<=`, `>`, `>=`), test membership (`in ["fr", "de"]`), add or subtract days to a date (`dates.report_date + 30`), subtract two dates to get a number of days, and combine with `and`, `or`, `not` and parentheses. It has no months or years, on purpose: they would need an end-of-month convention that a formula cannot show. krc checks only the length; the engine checks the formula when it checks the pack.

## A deadline that follows another

```krl
rule xx.appeal.grounds "Statement of grounds of appeal"
  on appeal_filed from completion_date
  due 2 months after, clamp
  starts when xx.appeal.notice is completed
  ...
```

`starts when <rule id> is completed` chains the rule to another: when the deadline of `xx.appeal.notice` is completed (the notice of appeal is filed), this rule starts, counting from the date of completion. A rule cannot follow itself, and a loop of rules is refused.

## Citation, verification and notes

```krl
  citation "XX Patent Regulations, rule 12(1)"
  verification "Checked against the 2024 consolidated text; rule 12(2) on extensions not yet read."
  note "Two versions: the second shortens the period."
```

- `citation` names the legal source: the article, rule or section, and the text it comes from. It is required.
- `verification` says what has been checked and what has not. It is required, and stays honest: until a qualified practitioner has verified the rule against the current law and practice, say so. A firm reading the pack relies on this line.
- `note` is optional: anything a reader of the pack should know. It is compiled into the pack with the title.

Long text can be wrapped onto the next lines, each indented further and in its own quotes; the pieces are joined with single spaces. `krc fmt` re-wraps such text at 100 characters, without changing it:

```krl
  citation "XX Patent Regulations, rule 12(1), as amended by the Order of 3 June 2024,"
    "published in the Official Journal of the office"
```

A `#` starts a **comment**, for the people reading the source; it is not compiled. Put anything the pack's reader must see in a `note`.

## Sharing values in a file: defaults

A file may begin with one `defaults` block, before any rule:

```krl
defaults
  profiles XX-national
  calendar EXAMPLE
  roll forward
  responsible attorney
  remind 30, 14, 7 days before
```

Every rule **of that file** takes these values unless it states the clause itself. Only five clauses may be defaults: `profiles`, `calendar`, `roll`, `responsible` and `remind`. They say where a rule applies and how the firm is warned, not what the law counts. Putting a legal choice in `defaults` is refused:

```text
xx-example/rules/prosecution.krl:7:3: error: `criticality` cannot be a default: it is a legal choice and is written on each rule. Only `profiles`, `calendar`, `roll`, `responsible` and `remind` may be shared
```

Defaults never reach another file, so a rule can always be read in full in the file that holds it.

`profiles` names the kinds of application a rule applies to, such as `XX-national` or `XX-pct-national`; the names are those of the profiles in the firm's docketing system.

## A checklist for every rule

| Clause | Required | Written on the rule, or a default |
|---|---|---|
| `rule <id> "<title>"` | yes (the title is optional) | the rule |
| `on <trigger> from <anchor>` | yes | the rule |
| `due …` or `opens …`, with its convention for months and years | exactly one | the rule |
| `receipt presumed <n> calendar\|working days later` | if the law presumes receipt | the rule |
| `or …` lines and `whichever is later` | if the law says so | the rule |
| `closes on <event>` or `open until closed` | for a window, exactly one | the rule |
| `criticality fatal\|important\|routine` | yes | the rule |
| `extendable` or `not extendable` | yes | the rule |
| `only if`, `unless done`, `when` | if the law says so | the rule |
| `starts when <rule id> is completed` | if the rule follows another | the rule |
| `citation "…"` and `verification "…"` | yes | the rule |
| `note "…"` | no | the rule |
| `profiles`, `calendar`, `roll`, `responsible`, `remind` | yes | either |
| `version <n> effective <date>`, with examples | at least one | the rule |

The [clause reference](/rules-language/reference/) lists every form of every clause on one page.
