---
title: When the law changes
description: "Versions of a rule: why a rule is never edited in place, how a version replaces clauses, the effective date, and the examples each version needs."
weight: 4
audience: everyone
---

Laws change: a period is shortened, a fee is introduced, a rule is renumbered. A deadline computed last year under the old text must still be explainable, and a case filed before the change may still be governed by it. So a rule is **never edited in place**: the change is a new **version** of the same rule, with the date from which it applies, and the old version stays in the pack.

## A rule with two versions

Suppose that from 1 July 2024, the response period of the fictional office XX is shortened from four months to three:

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
      2024-01-16 -> nominal 2024-05-31, due 2024-05-31
      2024-01-31 -> nominal 2024-06-15, due 2024-06-17
        note "Month-end anchor; the nominal date is a Saturday"
      2024-02-29 -> nominal 2024-07-15, due 2024-07-15
      2024-03-01 given done response_filed -> skipped
  version 2 effective 2024-07-01
    due 3 months after, clamp
    citation "XX Patent Regulations, rule 12(1), as amended in 2024"
    examples
      2024-07-31 -> nominal 2024-11-15, due 2024-11-15
      2024-08-01 -> nominal 2024-11-16, due 2024-11-18
        note "The nominal date is a Saturday"
      2027-11-14 -> nominal 2028-02-29, due 2028-02-29
```

The clauses written under the `rule` line are those of every version. Version 2 states only what changes: the period and the citation. Everything else (the presumption, the criticality, the condition, the verification note) is the same as in version 1.

## How a version replaces a clause

**A clause written in a version replaces the rule's clause of the same kind as a whole.** Nothing is merged inside a clause:

- a `due` line in a version replaces the rule's `due` line, **with** its `or` lines and its `whichever is later`. Write them again if they still apply;
- the convention is part of the `due` line, so a version that changes the period states its convention again (`due 3 months after, clamp`);
- one `only if` line in a version replaces **all** the rule's `only if` lines.

Any clause can be replaced in a version, including the citation and the verification note. When the law changes, the verification note usually should change too: the new text has not been verified yet.

## Numbering and effective dates

- Versions are numbered 1, 2, 3, in order, without gaps.
- `effective <date>` is the date from which the version applies. Each version's date is later than the previous one's.
- The examples of a version have anchors on or after its effective date and, so that they test the version that will really apply, before the next version's.

The engine computes a deadline with the version **in force on the anchor date**: the one with the latest effective date that is not after it. So the effective date is compared with the rule's **anchor**, and has to be read that way in the transitional provision. If the new period applies to office actions *notified* from 1 July 2024, and the rule's anchor is the notification date, the effective date is 1 July 2024. A deadline already computed keeps its version: a new version does not silently change what was due under the old one. If the transitional provision is anything more complicated (applications *filed* after a date, for instance, whatever the date of the office action), say so in the `note` and the `verification`, and check with a practitioner how the rule should be split.

## Each version has its own examples

A version is a rule of its own when deadlines are computed, so it needs its own examples, and the [coverage](/rules-language/examples/#coverage-the-awkward-cases-every-rule-must-have) rules apply to each version separately: a 29 February, a month-end anchor, a rolled date, a presumption. When no 29 February falls after the effective date in a convenient place, look further ahead: version 2 above uses an office action of 14 November 2027, whose period ends on 29 February 2028.

## In the compiled pack

Each version becomes a complete, separate entry in the rule pack, with every field written out. A firm reading the pack sees the whole rule for each period of time, without having to combine versions in its head.
