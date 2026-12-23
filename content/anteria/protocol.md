---
title: Protocol
weight: 11
---

**Transport**
- Streamable HTTP, `POST /mcp`, served by [rmcp](https://crates.io/crates/rmcp) without sessions.
- Clients must accept `application/json` and `text/event-stream` (406 otherwise) and send `Host`.
- Responses are JSON, except a tool call still waiting after 0.5 s: it is answered with an SSE
  stream reporting what it waits for every 10 s, then the result.
  - With `_meta.progressToken`: `notifications/progress`.
  - Otherwise: `notifications/message` at level `info` (`logging` capability; `logging/setLevel` kept
    per key, in memory).
  - A client asking for `warning`+ and sending no progress token gets no messages, so its calls are
    held at most 30 s.
- A client that goes away gives up its call and its place in line; a cancelled call is dropped.
- No server-initiated stream (`GET /mcp` → 405). Behind nginx the stream carries
  `X-Accel-Buffering: no`.
- Protocol versions: `2026-07-28` (no `initialize`; per-request metadata and `Mcp-Method` header),
  `2025-11-25`, `2025-06-18`, `2025-03-26`, `2024-11-05`.

**Authentication**
- `Authorization: Bearer <key>`; no OAuth (no `/.well-known/oauth-protected-resource`).

| Request | Answer |
|---|---|
| No key | `401`, `WWW-Authenticate: Bearer realm="anteria"` |
| Wrong, revoked or expired key | `401` with `error="invalid_token"` (RFC 6750) |
| Disabled account or token, or two-factor setup pending | `403` |
| `Origin` not in `ANTERIA_ALLOWED_ORIGINS` | refused (DNS-rebinding protection) |

Some clients start an OAuth sign-in on any 401 and report that authorization failed: the cause is a
missing or mistyped header.

**Logged outcomes**: `ok`, `error` (reached OPS, invalid arguments, or cancelled by the client while
it ran), `denied` (tool not granted), `limited`. Only `ok` and `error` count toward the calls per
day, once for each request sent to OPS and at least once. `job` is what a portfolio job sent (each search counts as a call, with its data), or a call that
only waited for a job, which counts as none.
