---
title: Fair use and response size
linkTitle: Fair use
weight: 6
---

All accounts share one account or key per source, so their quotas are shared too. The accounts'
and tokens' limits (see [Access control](../access-control#limits)) divide them; the server adds what each
source needs on top:

| Source | Its limit | What the server does |
|---|---|---|
| EPO OPS | Requests per minute per service, data per hour and week, announced in each answer | Paces each service under the lowest limit announced, in a fair line between accounts (below) |
| USPTO | 60 requests a minute per key | Two requests per document |
| OpenAlex | A daily budget: $0.10 shared by the IP address, $1 with a key | Reports what is left; keeps an answer 1 hour |
| CORE | Tokens per day and per minute | Asked only when chosen; waits after a refusal until it allows again |
| arXiv | One request every 3 s, as its terms ask, for all of a server's requests | Spaces its requests 3 s apart, the local copy's downloads included, and waits as long as a refusal asks |
| Brave Search | A monthly quota, each request billed | Reports what is left; keeps an answer 1 hour |
| Web archives | Rate limits, and refusals of data-centre addresses | Paces each archive, backs off after a refusal, keeps an answer 24 hours |

OPS's limits are the tightest and change minute by minute, so most of this page is about them.

## Pacing to OPS

OPS announces, per service (retrieval, search, inpadoc, images, other), how many requests it allows
per minute, and lowers this when it is busy. Going over gets the service refused and then suspended
for several minutes, for the whole account. So the server:

- paces itself to **80% of the lowest limit OPS reported in the last minute**;
- holds a call up to 30 s for a free slot, or up to 65 s when its response is streamed with progress
  messages;
- when the wait would be longer, answers with an error saying when to retry, without calling OPS:

  ```json
  {"error": "…", "service": "search", "retry_after": 60}
  ```

- when OPS sets a service to *black*, stops calling it until `Retry-After` expires.

Search is the strictest service, at a few to 30 requests a minute, so `published_search` keeps each
response for a while per account: the same search repeated is answered without OPS, with `from_cache`
giving its age.

## Fair queues

Waiting calls line up per OPS service and **take turns by account** (round robin), each account's
calls in the order they came. An account that sends many requests at once does not hold up another
account's single
one.

## Progress while waiting

A tool call still waiting after 0.5 s is answered as a stream: what it is waiting for, every 10 s,
then the result. A client that sent a progress token gets `notifications/progress`, others get
`notifications/message`. A client that goes away gives up its call and its place in line.

## Response size

Every tool result goes into the model's context, and OPS results range from a few hundred
characters to megabytes. Results are shrunk **on the server**, where they stay valid JSON and a
`truncated` member says what was left out. A client that cut a long result itself would break the
JSON and lose that note.

| Setting | Default | Meaning |
|---|---|---|
| `ANTERIA_MAX_RESPONSE_CHARS` | 100,000 | The limit of a call that does not ask for one |
| `ANTERIA_MAX_RESPONSE_CHARS_CEILING` | the value above | The most any call may ask for |
| Account's or token's **largest response** | the server's ceiling | The most its calls may ask for (the lower of the two) |

- A call asks for another limit with `max_chars` (5,000 up to its key's ceiling), on every tool except
  `published_image`, `number_convert`, `classification_map`, `quota_status` and `date_online_content`.
- Each key's tool list shows its own default and maximum. Asking for more than the ceiling is refused
  before any OPS request.
- Example: a page of 100 search results with abstracts takes ~140,000 characters with `omit` and
  `language`, ~250,000 without.
- A key's ceiling below the server's default also lowers its default. With default settings calls
  can only ask for less: raise the ceiling to allow more. Startup fails if the ceiling is below the
  default.

When search results are dropped, the note gives `next_range` and lists the records left out in
`not_returned`, so that `published_retrieve` can fetch them from OPS's retrieval quota instead of
spending another search.

## Continuing a truncated result

OPS sends every result in full, so what the server cuts is still in hand. When the cutting happened
in one place, the note gives a `continuation` token, and `continue_result` returns the next part in
the same format, using no OPS request at all.

- A part is served only to the account whose call produced it; the token is 128 random bits.
- Parts are kept in memory for `ANTERIA_RESULT_CACHE_MINUTES` (default 15), within
  `ANTERIA_RESULT_CACHE_MB` of text (default 200; 0 turns it off). Nothing is written to disk.
- Can be asked for again until it expires (e.g. after a lost response).
- Other hints (`next_range`, `not_returned`) remain once a part has expired.
- Cutting in several places (e.g. members and one member's legal events) gives no `continuation`.
- Each call is logged and counts toward call limits, with no OPS data.
