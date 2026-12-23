---
title: How results are shaped
linkTitle: Results
weight: 3
---

OPS answers in verbose JSON. The server reduces each kind of result before it reaches the model.

## General

- JSON is compacted (`{"$": "x"}` → `"x"`, namespace attributes dropped).
- Results over the response limit are shrunk without breaking JSON ([`src/fit.rs`](https://github.com/DocketLab/anteria/blob/main/src/fit.rs)):
  trailing items of the largest list (or the end of the longest text) are dropped, and a `truncated`
  member says what was left out.
- When search results are dropped, the note gives `shown` and `next_range`; for records it lists
  `not_returned`, so `published_retrieve` can fetch them from the retrieval quota instead of the
  scarce search quota.
- `published_retrieve` and `family` list dropped records/members in `not_returned` (docdb numbers).

## Search results

Taken out of OPS's envelope to `{query, total, range, hits}`.

- OPS returns one hit per DOCDB simple family, so `total` counts families, not publications
  (`total_counts` says so). Per-office counts add up to more than the total.
- `count_only` returns `{query, total, total_counts}`.
- Hits without constituents are reduced to publication and family id.

## Bibliographic records

Code: [`src/biblio.rs`](https://github.com/DocketLab/anteria/blob/main/src/biblio.rs). About a third of OPS's size:

- publication, family id, dates, application, priorities;
- title and abstract by language (paragraph numbers such as `[0000]` removed);
- applicants and inventors as `{name, country}`, duplicates joined (e.g. `MOREAU FRAN-OIS` /
  `MOREAU FRANCOIS`);
- IPC, original IPC, CPC (`cpc`: inventive symbols, first = main field; `cpc_additional`), other
  classifications and citations, numbers in docdb form.
- `omit` (`citations`, `original_names`, `classifications`) and `language` (e.g. `en`) shrink them
  further: a 100,000-character response then holds about 70 records instead of 40 (13 unreduced).
- When a title lacks the language asked for, `title_language` says which it has.
- `published_retrieve` returns `{records}`, one record per publication stage.

## CPC entries

Code: [`src/cpc.rs`](https://github.com/DocketLab/anteria/blob/main/src/cpc.rs). Requested as XML (OPS's JSON variant fails),
reduced to symbol, level, title, notes and children.

## Legal events

Code: [`src/legal.rs`](https://github.com/DocketLab/anteria/blob/main/src/legal.rs). Reduced to code, description, influence,
gazette date and details, in date order. Each member with renewal or lapse events gets a `status`:

| Field | Meaning |
|---|---|
| `renewed_in` | Countries whose last such event is a fee paid, or a reinstatement after a lapse |
| `lapsed_in` | Countries whose last such event is a lapse |
| `by_event` | Each event once, with its countries, e.g. `{"lapsed 20241031: non-payment of due fees": ["BE", "CH", "FR"]}` |
| `office_status` | The office's latest status event (EP STAA, US STCF/STCH/…) |

A granted EP patent's ~78 events (~26,000 characters) come down to a few lines.

## Expiry estimate

Code: [`src/expiry.rs`](https://github.com/DocketLab/anteria/blob/main/src/expiry.rs). Computed locally per member:
- 20 years from filing, or from the filing date of the PCT application it entered from (the latest
  priority of kind `W`; an earlier one is a PCT whose priority was claimed);
- a US application from its earliest US or PCT parent, followed through the family;
- for US applications filed before 8 June 1995, the longer of 17 years from grant and 20 from filing;
- lists countries that lapsed more than a month earlier, an office status ending the right early,
  and countries with SPC events;
- US patent term adjustment and extensions are not in OPS: US estimates say so in `not_included`.

## Families

Code: [`src/family.rs`](https://github.com/DocketLab/anteria/blob/main/src/family.rs). Members reduced to publication, date,
application, family id and claimed priorities; priority dates given once. Results are
`{number, family_id, total, granted_as, summary, priorities, members}` (`legal`:
`{number, family_id, members}`).
- `summary`: members per country and kind; `granted_in` (B kinds, C kinds except WO and US, and US
  kind A, the US grants until 2001; not whether still in force); `utility_models_in` (U or Y kinds).
- `granted_as`: the granted publications of the number's own application (e.g. `EP.3346425.B1` for
  `EP3346425A1`).
- A 42-member family goes from ~35,000 to ~10,000 characters.

## Search cache and pacing notes

- `published_search` keeps each response for `ANTERIA_RESULT_CACHE_MINUTES`, per account, in a
  quarter of `ANTERIA_RESULT_CACHE_MB` (`SearchCache` in [`src/cache.rs`](https://github.com/DocketLab/anteria/blob/main/src/cache.rs)).
- The same search (query, range, constituents), or a count of a query already seen, is answered
  without OPS; `from_cache` gives the age in seconds.
- A call that waited for pacing says so: `"paced": {"waited_s": 41, "service": "search", "budget_per_min": 12}`.

## Family summaries for many numbers

With `numbers` (up to 20) instead of `number`, `family` returns each family's `summary`,
`priorities` (~300 characters each) and the number's `granted_as`.

- Each number is one paced OPS request; the call counts **once** toward call limits, and all its
  data toward the daily data limit.
- A number already in a family fetched earlier in the call gets `same_family_as`, without a request.
- A number in a family fetched by the account's earlier calls (kept as long as result rests) also
  gets that family's `summary`, `priorities` and `from_earlier_call`.
- When pacing holds a request, the call waits up to 45 s (90 s with progress messages). If it cannot,
  it lists the numbers to resend in `not_tried`, with `retry_after`.
