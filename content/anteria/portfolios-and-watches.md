---
title: Portfolios and watches
weight: 7
---

## Portfolio statistics

`portfolio_stats` computes a portfolio's statistics on the server instead of passing every record
through the model.

{{% steps %}}

### Split the query

It counts the query and, above OPS's 2,000 results, splits it by publication year (and by month
for a year over 2,000) until every slice fits.

### Harvest

It reads every slice in pages of 100 with biblio and joins the families seen in several years.
Before reading, it estimates the search requests needed and stops if they exceed `max_searches`
(default 300, at most 1,000).

### Report

Families per publication year and per earliest-priority year, the main CPC subclass per priority
year, all CPC subclasses, the top applicants (spellings joined) and inventors with their countries.

{{% /steps %}}

The harvest runs as a **background job**: a call returns after up to 25 s with
`{job, status: "running", progress}`, and the client calls again with `job` until the result is
there, or with `cancel`. Jobs wait out pacing and suspensions. An account runs one job at a time and the
server at most four, as they share the search quota. A whole portfolio of about 19,000 families
takes a bit over an hour at four searches a minute.

`applicant_variants` helps write the query first: it samples up to 100 families of `pa="<name>"`
and lists the applicant names seen, with counts and ready CQL clauses.

## Watches

`watch` keeps an account's saved queries and number lists (at most 10 per account, whichever of its
tokens saved them) and reruns them in the background, weekly by default or daily, with the
account's tools.

- A **query watch** searches the publications since two weeks before its last run without an error
  and reports those not seen in the last 90 days, so a failed or skipped run loses nothing.
- A **numbers watch** (up to 100 numbers) reports new legal events, new publications under the
  number, a new office status, newly lapsed countries and changes of the expiry estimate.

The first run takes a baseline. Due watches run one at a time, in the owner's turn of the fair
queue, during a night window (`ANTERIA_WATCH_HOURS`, default 1–6 server time). A watch whose owner
is disabled, or may no longer call `watch` and the tool it reruns, is skipped with an error.
`action: "changes"` returns the changes not read yet; they are kept 180 days.

The admin **Watches** page lists every watch with its last run, errors, OPS requests and unread
changes, and can run one at once or delete it.

## Limits of jobs and watches

**Job lifecycle**
- A call returns after up to 25 s (55 s when streamed) with `{job, status: "running", progress}`.
- Call again with `job` until the result is there, or with `cancel` to stop and get what it has.
- A job waits out pacing and OPS suspensions, and stops if OPS rejects the quota.
- Each search counts as a call toward the daily limits of the account and token; waiting for the job
  does not. A job is refused if the day's calls cannot cover it, and stops when a limit is reached.
- Jobs are kept in memory for an hour after they end, visible only to their account.
- One job per account, at most four on the server.

Runs one search with biblio on up to 100 families of `pa="<name>"` and lists the applicant names
seen (joined across spacing, punctuation, case and country). With `count`, also the total of each
of the first 10.

Saved CQL queries and number lists, rerun in the background ([`src/watch.rs`](https://github.com/DocketLab/anteria/blob/main/src/watch.rs)).

| | Query watch | Numbers watch |
|---|---|---|
| Holds | A CQL query | Up to 100 numbers |
| Each run | Searches `(<query>) and pd>=<14 days before the last run without an error>` (30 days the first time), at most 5 pages of 100 | One inpadoc request per number |
| Reports | Publications not seen in the last 90 days | New legal events, new publications, new office status, newly lapsed countries, changed `expiry_estimate` |

- At most 10 watches per account, shared by its tokens; weekly by default, or daily.
- The first run takes a baseline.
- Due watches run one at a time, in the owner's turn of the fair queue, during the night window
  `ANTERIA_WATCH_HOURS` (server local time, default `1-6`), with the account's ceiling.
- A watch whose account is disabled, or may no longer use `watch` and the tool it reruns, is skipped
  with an error.
- `action: "changes"` returns unread changes and marks them read; changes are kept 180 days.
- The admin **Watches** page lists every watch and can **Run now** or delete it.
