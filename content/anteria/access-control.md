---
title: Access control
weight: 5
---

People sign in to **accounts**; MCP clients send a **token**'s key. What a call may do is decided
on the server, in three layers:

```text
  on for the server  ∩  the account's ceiling  ∩  the token's choice  =  what the call may do
```

Each layer can only narrow the one before it.

## Accounts

An admin creates an account on the **Accounts** page and sets its **ceiling**: the tools and the
outside services its tokens may use, and its limits. Saving gives a **one-time setup link**, valid
7 days: the person opens it, chooses their password and lands on their tokens. The admin never
knows the password; **New setup link** on the account's page replaces a lost one (it asks for the admin's own password, as
do turning two-factor sign-in off and making an account an admin). A setup link
replaces the password only: an account with two-factor sign-in still gives its code.

- **Two-factor sign-in** (an authenticator app) is optional; an admin can **require** it for an
  account. Until it is set up, that account reaches only its Account page and its keys are refused.
  An admin can turn it off for an account whose authenticator is lost. Turning it on or off asks
  for the password; to move to another authenticator, turn it off and on again.
- **Admin** is a role: any account can be made one, and there can be several. The last enabled
  admin cannot be disabled, demoted or deleted, and an admin cannot take their own rights away.
  Changing an account's role, name, or disabling it signs it out everywhere. Changing its password
  (on the Account page or with a setup link) or turning two-factor sign-in on or off signs out its
  other sessions.
- A disabled account cannot sign in, and its keys are refused.

## Tokens

Every account, admins included, has a **Tokens** page. A token has a name, an optional expiry
date, and narrows the account's ceiling:

- **Outside services**: all the account's, or a chosen few, optionally **trusted only**;
- **Tools**: all the account's (also those an admin adds later), or a chosen few;
- **Limits**: its own calls per minute, calls and data per day, and largest response, at most the
  account's.

The key is shown once; only its SHA-256 hash is stored. A token can be turned off, and revoked;
an admin can revoke any account's token from the account's page.

## Outside services

A tool sends nothing to a service its call may not reach:

- a tool that **needs** the service is hidden and refused: every OPS tool needs EPO OPS,
  `web_search` needs Brave Search;
- a tool with **other sources** uses those: `literature_search` and `date_online_content` search
  only the sources in reach (asking for another is refused), `citations` leaves non-patent
  citations unresolved without Crossref, `published_fulltext` reads no US text from the USPTO.

On the account and token forms the services come first and the tools follow, without a reload:
a tool that could do nothing with the services ticked is unticked and greyed out (and ticked
again if a service brings it back, unless you changed it meanwhile), and one that will use fewer
sources is marked **limited**. Unticking one service or tool turns its "all" box off. Saving
applies the same rule, so a tool that could do nothing is never stored.

**Trusted only** narrows a grant to the services an admin marked as trusted on the Services page,
checked **at each call**: a service whose mark is removed is no longer reached from the next
call, and its tools drop out. A mark never widens a grant: a service marked later is reached only
if the grant already listed it, or lists all services. Trusted only on the account applies to all
its tokens.

Service ids: `epo_ops`, `uspto`, `openalex`, `arxiv`, `crossref`, `core`, `brave`,
`internet_archive`, `common_crawl`, `software_heritage`.

## Server switches

On the admin **Tools** page, every tool has an **on/off switch for the whole server**. A tool that
is off is hidden from every token and refused, and scheduled watches that need it are skipped.
Turning a tool off **keeps the accounts' ceilings**, so turning it back on gives it back. A tool
added in a later release starts on for the server, but reaches no account until an admin adds it
to its ceiling. Filter chips on the account form pick tools by kind, by whether all the services
they call are marked trusted, and by whether they send content queries.

## Limits

| Limit | Meaning |
|---|---|
| Calls per minute | A call over it waits up to 30 s (65 s when streamed) for its turn, and is refused only if the wait would be longer |
| Calls per day | Resets at 00:00 UTC. A call that sends several requests to OPS counts as that many |
| Data per day (MB) | The OPS data the calls received today |
| Largest response | The most a call may ask for with `max_chars`; never above the server's ceiling |

The **account's** limits count all its tokens together; a **token's** own count only its calls.
Empty means no limit. All accounts share the server's keys and their quotas (OPS's fair use, about
450 MB an hour plus a weekly free threshold; OpenAlex's and CORE's allowances; Brave's billed
searches), so these limits are how you divide them. Data per day counts OPS data, the only volume
metered.

## Keys

- `Authorization: Bearer <key>`. An unknown, revoked or expired key gets 401; a disabled account
  or token, or an account that must still set up two-factor sign-in, 403.
- A request with an `Origin` header must match `ANTERIA_ALLOWED_ORIGINS` (protection against DNS
  rebinding).

## What is logged

Every call is logged with its account, its token and its outcome: `ok`, `error` (reached OPS, had
invalid arguments, or was cancelled by its client while it ran), `denied` (tool not allowed) or `limited`. Only `ok` and `error` count toward
the daily limits. They are checked when a call starts, counting the calls still running; the data
per day is known only when a call ends, so the call that crosses it is answered in full and the next
is refused.

A call counts as one, or as many as the requests it sends to OPS: a batch of `numbers` (`family`,
`legal`) or `symbols` (`cpc_retrieve`), `citations` in both directions, `applicant_variants` with
`count`, or `published_fulltext` with `from_family`. A search answered from the cache, or a number
whose family was already fetched, sends none and adds nothing. When the day's calls run out during a
call, it stops: a batch returns what it has, with the rest in `not_tried`. Several calls running at
the same time can together go slightly over the limit.

Each search a `portfolio_stats` job sends counts as a call, with its data, for the account and the
token that started it, on top of the call that started it. The log shows them as one entry per day,
`job`, updated while the job runs. Before reading, a job is refused if it needs more searches than
the day's calls leave; it stops, keeping what it has read, when a daily limit is reached or when its
account or token is disabled. Its searches do not use up the calls per minute. Calls that only wait
for a job are logged as `job` too, but count as none, so a job's result can be fetched even when a
daily limit is reached.

The **Activity** page shows the latest calls and an audit log of every admin and account
action (sign-ins, accounts, tokens, permission and limit changes as before → after).
