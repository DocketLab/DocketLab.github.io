---
title: Examples and coverage
description: "How to write a rule's examples: working out the dates by hand in the order the engine applies them, stating facts, the awkward cases every rule must cover, and what to do when the engine disagrees."
weight: 3
audience: everyone
---

Every version of a rule carries **examples**: an anchor date, the facts of the case if they matter, and the dates the law gives. They are the rule's test cases. When the pack is checked, the rules engine computes every example and compares the result with what you wrote; a rule whose examples fail is not ready.

**The examples are your statement of the law, worked out by hand from the statute.** Never copy them from the output of the engine or of any docketing tool: an example copied from the engine tests the engine against itself, and would pass even if both were wrong.

## The form of an example

```krl
  version 1 effective 2010-01-01
    examples
      2024-01-31 -> nominal 2024-06-15, due 2024-06-17
        note "Month-end anchor; the nominal date is a Saturday"
      2024-03-01 given done response_filed -> skipped
```

Each line under `examples` is: the **anchor date**, then optionally `given` and the facts, then the arrow `->`, then the **expected result**. A `note` on the next line, indented further, explains the example to the reader; it is worth writing for every example that is not obvious. A long example can continue on the next line, indented further.

### Expected results

| The rule is | Write | Meaning |
|---|---|---|
| a period (`due`) | `nominal <date>, due <date>` | the **nominal** date is the one the law gives; the **due** date is that date after rolling off a non-working day. They are equal when the nominal date is a working day |
| a window (`opens`) | `opens <date>` | the window opens on that date, and no closing event is known |
| a window | `opens <date>, closes <date>` | the closing event is given among the facts, and closes it on that date |
| either | `skipped` | the rule does not apply to this case |

An example of the wrong kind (a `nominal` for a window) is refused, since it could never pass.

### Facts

After `given`, separated by commas:

- `entity_size is small`, `language is "fr"`: an attribute and its value, for `only if` and `when`;
- `done response_filed`: an act recorded as done, for `unless done`;
- `date report_date 2024-09-10`: another date, for `or` periods, windows that close on an event, and `when`.

```krl
      2023-01-31 given date report_date 2024-09-10 -> nominal 2024-12-10, due 2024-12-10
      2024-03-15 given date grant_or_refusal 2025-06-02 -> opens 2024-03-15, closes 2025-06-02
      2024-02-29 given entity_size is large -> skipped
```

State every fact the rule reads. A rule with `only if entity_size is small` needs the entity size in **every** example, even those that expect a date: the engine treats a missing fact as an error, never as a reason to skip, and the check reports it:

```text
fixture failed: xx.small.reduction version 1, anchor 2024-01-15: MissingFact: rule xx.small.reduction needs 'entity_size', which is not stated
```

The anchor date must be on or after the version's effective date.

## Working out the dates by hand

The engine applies a rule in a fixed order. Follow the same order with a calendar in front of you:

1. **Presumed receipt.** If the rule has `receipt presumed`, count that many days from the anchor: calendar days, or working days of the rule's calendar (skipping weekends, holidays and closures). The period then runs from that date.
2. **The period.** Add the months, years or days, after or before. For months and years, apply the rule's convention: `clamp`, `overflow` or `end of month` ([the table](/rules-language/writing-rules/#the-end-of-month-convention)).
3. **Whichever is later.** For each `or` line, count its period from its own date (the presumption does not apply to it), and keep the latest of all the dates. That is the **nominal** date.
4. **Rolling.** If the nominal date is not a working day of the calendar, move it to the next working day (`roll forward`) or the previous one (`roll backward`), skipping weekends, holidays and closures. That is the **due** date. With `no roll`, it equals the nominal date. A window is never rolled.

Three examples, all with the fictional calendar *EXAMPLE* (weekends off, a holiday on 1 May 2024, the office closed on 11 and 12 March 2024):

**Response to an office action**: presumed receipt 15 calendar days, 4 months, `clamp`, roll forward. Mailed on **31 January 2024**:

- receipt presumed 15 days later: 15 February 2024;
- 4 months after: 15 June 2024, the nominal date;
- 15 June 2024 is a Saturday: the due date is Monday **17 June 2024**.

```krl
      2024-01-31 -> nominal 2024-06-15, due 2024-06-17
```

**Payment of a fee**: presumed receipt 10 *working* days, 2 months, `clamp`, roll forward. Notified on **Thursday 7 March 2024**:

- working days after: Friday 8 (1); Monday 11 and Tuesday 12 are closure days, not counted; 13, 14, 15 (2 to 4); 18 to 22 (5 to 9); Monday 25 March (10);
- 2 months after 25 March: 25 May 2024, a Saturday;
- the due date is Monday **27 May 2024**.

```krl
      2024-03-07 -> nominal 2024-05-25, due 2024-05-27
        note "Receipt presumed on 25 March: 11 and 12 March are closure days"
```

**Demand for examination**: 22 months from priority, or 3 months from the report, whichever is later, both `clamp`. Priority on **31 January 2023**, report on 1 June 2024:

- 31 January 2023 + 22 months: 31 November does not exist, so `clamp` gives 30 November 2024;
- 1 June 2024 + 3 months: 1 September 2024;
- the later is 30 November 2024, a Saturday: the due date is Monday **2 December 2024**.

```krl
      2023-01-31 given date report_date 2024-06-01 -> nominal 2024-11-30, due 2024-12-02
        note "The priority date governs; 31 + 22 months clamps to 30 November, a Saturday"
```

## Coverage: the awkward cases every rule must have

A rule that works on 15 March can still be wrong on 31 January or 29 February. The compiler therefore refuses a version of a rule whose examples do not cover the cases where rules usually go wrong:

| Every version of a rule needs | Because |
|---|---|
| an example that states **29 February** as its anchor, nominal, due or opening date | leap days break periods in months and years, and periods in days that cross February |
| for a period in **months or years**: an example whose anchor is the **last day of a month** | that is where `clamp`, `overflow` and `end of month` differ |
| for a rule that **rolls** and is not a window: an example whose **due date differs from its nominal date** | it proves the calendar and the rolling direction are the right ones |
| for a rule with a **presumed receipt**: an example that is not `skipped` | it proves the presumption is counted as the law says |

A `skipped` example computes no date, so it covers none of these: a skipped case dated 29 February does not count.

A gap is an error:

```text
xx-guide/rules/prosecution.krl:43:3: error: rule xx.grant.fee version 1 has no example that is not skipped and states 29 February as its anchor, nominal, due or opening date; add one (or compile a draft with --allow-gaps)
```

While you are drafting, `krc compile --allow-gaps` turns gaps into warnings, so that you can compile a rule before all its examples are written. A pack for others is never compiled with it, and `krc check` reports the gaps again.

Coverage is a minimum. Add an example for each case the statute treats specially: each branch of a `whichever is later` (one where each date governs), an example per condition (applies, and `skipped`), a date that lands on a holiday or a closure, a date at the turn of the year.

## When the engine disagrees

`krc check` reports every failing example with what you expected and what the rule gives:

```text
fixture failed: xx.hearing.submissions version 1, anchor 2024-06-04: expected due 2024-05-06, got 2024-05-03
```

The rule and the example then disagree, and one of them is wrong. Here, the example rolled the date forward to Monday when the rule says `roll backward`. Go back to the statute and to the calendar:

- if the example is miscounted (a forgotten holiday, a month counted wrong), correct the example;
- if the rule says something other than the law (the wrong convention, the wrong rolling direction, a presumption in calendar days that should be working days), correct the rule, and check its other examples again.

**Never change an example only because the engine gives another date.** If you cannot tell which is right, ask another practitioner; the disagreement is exactly what the examples are there to find.
