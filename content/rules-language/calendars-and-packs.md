---
title: Calendars and the pack file
description: "The office calendar a rule rolls against, the pack file that describes a pack, packs that depend on others, and the writing rules every .krl file follows."
weight: 5
audience: everyone
---

## Calendars

A calendar says which days an office is closed. Rules name it, and a due date that falls on a closed day rolls to a working day of that calendar.

```krl
calendar EXAMPLE
  weekend saturday, sunday
  holidays
    2024-01-01 "New Year's Day"
    2024-05-01 "Labour Day"
    2024-12-24 to 2024-12-26 "Winter holidays"
  closures
    2024-03-11 to 2024-03-12 "Office closed: power failure"
  note "Fictional office, for examples only."
```

| Clause | What it says | Required |
|---|---|---|
| `calendar <name>` | the calendar's name, which rules use in their `calendar` clause | yes |
| `weekend <day>, …` or `no weekend` | the days closed every week, `monday` to `sunday` | yes |
| `holidays`, then one line per date or range, or `no holidays` | public holidays | yes |
| `closures`, then one line per range, or `no closures` | days the office was closed for another reason | yes |
| `note "<text>"` | anything a reader should know | no |

Every list is stated, even an empty one: write `no holidays` rather than leaving the clause out, so that a forgotten list never looks like an empty one.

- A **holiday line** is a date, or a range `<date> to <date>` that includes both ends, followed by an optional label in quotes. The label is for people reading the file. A range is at most 366 days long, and a date may be listed once only.
- A **closure line** is a range and a **reason**, which is required: a closure moves deadlines, and the firm must be able to see why. Use it for an office closed by a strike, a power failure, a system outage, or a period the office has declared extended.

**Holidays and closures change every year.** Add the new year's days before the year starts, and publish a new version of the pack. A rule never rolls correctly against a year its calendar does not list: a holiday that is missing is simply treated as a working day.

Calendars are often shared by many packs. You can put them in a pack of their own (for example `xx-calendars`) that the rule packs [depend on](#packs-that-depend-on-others).

## The pack file

Every pack has one `pack.krl` at the top of its folder, holding one `pack` block:

```krl
pack xx-example
  version 0.1.0
  format 1
  jurisdictions XX
  author "DocketLab"
  licence CC-BY-4.0
  published 2026-12-19
  depends on xx-calendars 1.0.0
  changelog
    0.1.0 "First draft. INDICATIVE, not verified by a practitioner."
```

| Clause | What it says | Required |
|---|---|---|
| `pack <name>` | the pack's name | yes |
| `version <version>` | the pack's version, such as `0.1.0`; a new one for every change you publish | yes |
| `format 1` | the version of the rule pack format; krc writes format 1, the only one | yes |
| `jurisdictions <name>, …` | the offices the pack covers | yes, at least one |
| `author "<text>"` | who wrote it | yes |
| `licence <name>` | the licence it is published under, such as `CC-BY-4.0` | yes |
| `published <date>` | the date of this version | yes |
| `depends on <pack> <version>` | another pack this one needs (repeat the line for several) | no |
| `changelog`, then `<version> "<text>"` lines | what each version changed | yes, at least one entry |

The compiled pack also carries a **checksum**, a fingerprint of its whole content that the engine verifies when it reads the pack, so that a pack altered after it was compiled is noticed. krc computes it; it is never written by hand.

### Packs that depend on others

`depends on xx-calendars 1.0.0` says that the pack uses calendars, or follows rules, held in another pack. A pack that depends on others is legitimately partial: the compiler cannot see the other packs' calendars and rules, so it leaves those references to the engine, which checks them in `krc check` when it is given the other packs too ([Compiling and checking](/rules-language/commands/#checking-with-the-engine)).

## Writing rules for every file

A few rules hold everywhere, so that a file reads the same on every computer and nothing invisible changes its meaning:

- **Indentation** gives the structure: two spaces per level, never a tab. A clause sits one level under the line that opens its block.
- **Comments** start with `#` and run to the end of the line. They are for people reading the source and never reach the pack.
- **Keywords** are in lower case and in English. A misspelt one is refused, with the list of what is allowed at that point:

  ```text
  rules/appeal.krl:13:3: error: unknown clause `unles`; a rule takes `profiles`, `on`, `receipt presumed`, `due`, `opens`, `closes on`, `open until closed`, `roll`, `no roll`, `calendar`, `responsible`, `remind`, `no reminders`, `criticality`, `extendable`, `not extendable`, `only if`, `unless done`, `when`, `starts when`, `citation`, `verification`, `note`
  ```

- **Names of events, dates, acts and facts** (`office_action_mailed`, `notification_date`, `response_filed`, `entity_size`) are lower-case letters, digits and underscores, starting with a letter.
- **Rule ids** are lower-case words joined by dots: `xx.oa.response`. Words may contain digits, `_` and `-`.
- **Text** goes in double quotes, on one line; a long text continues on the next lines, each in its own quotes. Inside quotes, write `\"` for a double quote and `\\` for a backslash.
- **Dates** are written `YYYY-MM-DD` and must exist: `2023-02-29` is refused.
- **Numbers** are whole and have no sign: a direction is a word, `after` or `before`.
- Files are plain text in UTF-8. Tabs, invisible characters and Windows line endings are refused, because they cannot be seen on the page. Most text editors can be set to use spaces and Unix line endings.

The order of the files in the folder, and of the blocks in a file, never changes the compiled pack: rules are sorted by id, calendars by name.
