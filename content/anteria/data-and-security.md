---
title: Data and security
weight: 9
---

## Where requests go

Every tool is labelled with what it sends outside the server:

- **Content query**: words describing an invention go to an outside service (a CQL search to OPS,
  keywords to OpenAlex or Brave). Leave these tools, or their services, out of the accounts and
  tokens that work on unpublished inventions.
- **Number lookup**: only publication numbers or CPC symbols leave the server.
- **Nothing**: answered from local data (`cpc_title_search`, `quota_status`, `continue_result`,
  `read_guide`).

The labels are on the account and token forms, the tool pages and the server's public `/doc` page.

`literature_search` stays a content query, but its arXiv part can stay on the server: with
**Settings → Local arXiv copy** on, arXiv is searched in a copy of its metadata kept on the server,
and never receives the query, even before the copy is ready (see
[Sources](../sources/#a-local-copy-of-arxiv)). OpenAlex, Crossref and CORE still receive it when
chosen.

## Trusted services

The **Services** page lists every outside service: EPO OPS, OpenAlex, arXiv, Crossref, CORE, Brave
Search, the USPTO Open Data Portal and the web archives. An admin who has read a service's terms and
data protection notice and found them safe for the requests it gets (no training on them, no keeping
them longer than needed, no passing them on) marks it **Trusted**, with a note on what was checked.

The mark records who made it and when, is audited, and is shown on the tool pages and, with its date
and note but not the admin's name, on `/doc`. It is the admin's statement, not something the server
can check, and it never grants anyone access by itself.

## Credentials at rest

The outside services' keys and credentials (the EPO OPS consumer key and secret among them) are stored in the database sealed
with **AES-256-GCM**: a random 96-bit nonce per write and the setting name as associated data, so a
value cannot be moved to another setting. They are decrypted into memory at startup; the database
never holds them in clear text.

The 256-bit master key is kept in one of two ways, chosen in the install wizard and changed later
under **Settings → Encryption**:

- **in the configuration**, `ANTERIA_MASTER_KEY` (base64) or `ANTERIA_KEY_FILE` (default
  `anteria.key`, mode 0600): the server starts on its own;
- **in the database, sealed with a passphrase** (Argon2id, 64 MiB, 3 passes): nothing on disk can
  decrypt the secrets, and after each restart the server is locked (`/mcp` answers 503) until the
  passphrase is entered at `/admin`.

Keep the key, or the passphrase, apart from the database backups. A lost passphrase cannot be
recovered: the stored secrets must then be entered again.

{{% callout tone="info" %}}
If the key file is lost, the server still starts and the Services page says the stored credentials
could not be decrypted, so you can enter them again. A key that is not valid base64 for 32 bytes
stops startup instead, so that a damaged key is never silently replaced.
{{% /callout %}}

**Switching and recovery**
- Moving the key to the database deletes the key file. A key in `ANTERIA_MASTER_KEY` must be removed
  by hand (until then the server checks it is the same key). A configured key differing from the
  sealed one stops startup.
- Lost passphrase: the secrets cannot be recovered. Delete the `master_key_wrapped` setting, restart
  and enter the credentials again.
- Lost key file (a new one is generated) or a different valid key: the server starts, Settings
  reports that the credentials could not be decrypted, and you enter them again.
- A key that is not valid base64 for 32 bytes stops startup, so a damaged key is never silently
  replaced.
- Keep the master key or passphrase **separate from database backups**.

## API keys and the admin

The admin account is created by the install wizard, which a one-time setup code from the server
log protects. Its password is stored as an Argon2id hash. Two-factor sign-in (TOTP, any
authenticator app) can be turned on in the wizard or under **Account**; its secret is sealed with
the master key.

Failed sign-ins, wrong passwords and wrong codes together, are counted per account name and per
client address, never for the whole server. After five failures for one account name (from any address), or twenty from one address
(at any accounts), those sign-ins are refused for 1 s, doubling with each further failure up to
5 minutes. A sign-in counts as failed until its password is checked, so guesses sent at once are
slowed too. A success clears the account's count, and a count with no failure for an hour is
forgotten. Behind a reverse proxy, set `ANTERIA_TRUST_PROXY=true` so that the client address is
read from `X-Forwarded-For`. At most two password checks run at once. A restart clears the counts.

A browser that has signed in to an account is remembered for 180 days by a sealed cookie, and its
failures are counted apart from everyone else's. Someone who knows an account's name and keeps
failing under it can therefore delay a sign-in from a new browser, but not from one its owner
already uses. The cookie replaces neither the password nor the two-factor code.

An open admin session is not enough to take over an account: making a setup link, turning an
account's two-factor sign-in off and giving admin rights ask for the admin's own password again.

{{% callout tone="warn" %}}
Locked out? Set `ANTERIA_ADMIN_PASSWORD` (and optionally `ANTERIA_ADMIN_USER`) and restart: it
replaces the stored password and turns two-factor sign-in off. Every admin page shows a warning
while it is set; remove it once you are back in.
{{% /callout %}}

The database file is created readable by its owner only (mode 0600), and so are backups made with
`anteria-server admin backup`. Token keys are stored as SHA-256 hashes and shown once; passwords as Argon2id hashes, two-factor
secrets sealed with the master key, setup links as SHA-256 hashes. Admin forms carry a CSRF token, and the
session cookie is marked `Secure` when `ANTERIA_COOKIE_SECURE=true`, which also sends
`Strict-Transport-Security`. Every page carries a Content-Security-Policy that runs only the
server's own scripts (no inline event handlers, nothing loaded from elsewhere) and forbids framing.

## Query log

To debug OPS queries, turn on **Query log** under Settings: every OPS request is then logged with the
account id, service, path, CQL query and body. Requests to the other services are not logged this way. It is off by default because queries show what users
are researching; the switch is audited and startup warns while it is on.
