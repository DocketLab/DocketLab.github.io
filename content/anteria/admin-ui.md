---
title: Admin UI
weight: 8
---

The admin UI is at `/admin`. Every account signs in there; accounts with the admin role see all the
pages below, the others their **Dashboard** (limited to their own calls), **Tokens** and **Account**. The first admin account is created
by the install wizard. Sessions are held in memory, so a restart signs everyone out.

## Dashboard

Usage in three tabs, filtered by account, token and period (today, 7 or 30 days):

| Tab | Shows |
|---|---|
| **Overview** | Tool calls, requests to outside services, refused calls, active accounts; calls per day; the busiest services and tools; recent calls; retired CPC symbols (admins) |
| **Services** | Every outside service: calls, requests, failures, bytes received, quota. A service's view adds its quota in full, requests per day, and requests by tool and by account or token |
| **Tools** | Every tool called: calls, errors, refusals, data, mean duration. A tool's view adds calls per day, the services it reached, and calls by account or token |

Quotas are the services' own, for the whole server: OPS's fair use (traffic lights, hourly and
weekly volume, rejections, suspended services), OpenAlex's daily budget, CORE's rate limit and
Brave's monthly quota. An admin sees every account; any other account sees the same pages limited
to its own calls. The page refreshes itself every 5 seconds; **Refresh** updates it at once.

- **Requests to outside services** are counted per call, service, account and token (table
  `service_usage`): a call can send several requests to several services, and one answered from a
  cache sends none. Watch runs count for the watch's owner, without a token; a portfolio job counts
  for the call that started it.
- **Quotas**, in each service's view, are the services' own for the whole server, as their last
  answer gave them:

| Service | Quota shown |
|---|---|
| EPO OPS | Fair use: `X-Throttling-Control` traffic lights, hourly volume (≈450 MB) and weekly volume (4 GB free), quota rejections, suspended services |
| OpenAlex | Daily budget left, and when it resets |
| CORE | Rate-limit tokens left in the current window |
| Brave Search | Monthly requests left, and when they reset |

- **Retired CPC symbols** (admins, on the Overview): symbols `cpc_retrieve` was asked for in the last 30 days that OPS no
  longer knows, with request count, first/last seen, last account, the nearest existing group, and a
  *stale* flag when the local title index still lists it. Dismiss a symbol once its source is fixed.

![The dashboard](/images/anteria/admin/admin-dashboard.webp)

## Accounts

Create, edit, enable or disable, delete. Creating an account gives a one-time setup link to pass
on. On the account's page, under **Lost password or authenticator**, **New setup link** replaces a
lost one and **Turn two-factor off** helps with a lost authenticator. Both ask for the admin's own
password, as does making an account an admin. An account's page shows calls and data today against its limits, calls per day, the
tools used, its tokens (each can be revoked), and the form with its role (admin), whether
two-factor sign-in is required, and its ceiling: the tools (each labelled with what it sends), the
outside services and the limits. See [Access control](../access-control).

![An account's page](/images/anteria/admin/admin-user.webp)

## Tokens

Every account's own MCP keys: name, key prefix, tools and services (all the account's, or a
chosen few), limits, expiry, calls today and last use. A new token's key is shown once.

![The Tokens page](/images/anteria/admin/admin-tokens.webp)

## Tools

Every tool with its on/off switch for the whole server, the quota it draws on, what it sends,
how many accounts may use it and its usage. A tool's page shows its description as the model reads
it, its parameters, which accounts may use it and its recent calls.

## Resources

Add your own Markdown guides for the assistant. See [Resources](../resources).

## Watches

Every account's watches with their last run, errors, OPS requests and unread changes; **Run now** and
**Delete**.

![The Watches page](/images/anteria/admin/admin-watches.webp)

## Services

Every outside service the tools call, with a status row at the top: what it needs, the tools that
use it and what they send, what it keeps of requests, and its last success and failure (kept across
restarts). Each service's credentials are set on its card: the EPO OPS consumer key and secret,
the Brave Search and USPTO keys, and the optional OpenAlex and CORE keys. They are tested before they
are saved, stored encrypted (a secret is never shown again), and can be tested again.

- **Refused keys.** When a service refuses a key that worked, the card says what to do; for the
  USPTO, complete the account profile at data.uspto.gov or create a new key.
- **Unused keys.** The USPTO deletes keys unused for 90 days. The card shows when the key was last
  used and warns from day 75; a test counts as use.
- **Hidden tools.** `web_search` does nothing without a Brave Search key, so it is hidden from every
  user until one is set.
- **Contact address.** Crossref serves requests that carry a contact address from a faster pool, and
  OpenAlex can email a free key. Set a default address (an alias such as `name+anteria@…`) on the
  **Account** page; each of the two services can use its own. Crossref gets it with every request
  only once switched on; OpenAlex only when **Request a key** is pressed. It is never shown on `/doc`
  or to MCP users.

An admin who has read a service's terms marks it **Trusted**, with a note on what was checked. See
[Data and security](../data-and-security).

![The Services page](/images/anteria/admin/admin-services.webp)

## Settings

The CPC title index, the **Local arXiv copy** (search arXiv on the server rather than send queries to
arXiv, its download and **Update now**), the OPS **Query log** switch, and where the master key that
encrypts the stored secrets is kept.

## Activity

The latest tool calls from all accounts, and the audit log of what admins and accounts did.
**Clear log & statistics** empties the tool-call log, its statistics, the unknown CPC symbols and the
OPS call counters. Kept: each account's and token's usage of the day (so daily limits still count),
the rate limiter, OPS pacing and OPS signals, the results cache, and the audit log (which records the
clear).

## Account

Your password and two-factor sign-in; for admins, also the contact address sent to outside services
that ask for one (see [Services](#services)). The username is changed by an admin.
