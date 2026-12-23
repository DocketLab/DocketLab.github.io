---
title: Configuration
weight: 10
---

`anteria-server` is configured with environment variables (`.env.example` lists them all), which
it can also read from a file: `anteria-server --env anteria.env` (variables already set win).
Settings that an admin changes at run time (service credentials and keys, trusted marks, tool
switches, the query log) are kept in the database instead.

The double-click program `anteria` needs none of them: in desktop mode it keeps the database and key
file in the user's data folder, listens on `127.0.0.1:8737` and runs watches at any hour (see
[Getting started](../getting-started#on-your-computer)). Variables set in the environment still win.

| Variable | Default | Meaning |
|---|---|---|
| `ANTERIA_ADMIN_USER` | `admin` | With `ANTERIA_ADMIN_PASSWORD`: the admin account it applies to (created if missing) |
| `ANTERIA_ADMIN_PASSWORD` | (unset) | Lockout recovery: gives that account this password at each start (12+ characters), makes it an enabled admin and turns its two-factor sign-in off. The install wizard creates the first admin otherwise |
| `ANTERIA_BIND` | `127.0.0.1:8080` | Address and port to listen on |
| `ANTERIA_DATABASE` | `anteria.db` | SQLite database: accounts, token key hashes, encrypted credentials, usage and audit logs, watches |
| `ANTERIA_CPC_TITLES` | `cpc-titles.db` next to the database | CPC title index for `cpc_title_search` (about 85 MB, rebuilt from the published list) |
| `ANTERIA_ARXIV_INDEX` | `arxiv.db` next to the database | Local copy of arXiv's metadata, when turned on under **Settings** (about 5 GB once complete) |
| `ANTERIA_MASTER_KEY` | (unset) | Master key for the stored credentials, base64 of 32 bytes (`openssl rand -base64 32`) |
| `ANTERIA_KEY_FILE` | `anteria.key` | Where the master key is kept when `ANTERIA_MASTER_KEY` is unset and it is not sealed with a passphrase in the database |
| `ANTERIA_OPS_BASE_URL` | `https://ops.epo.org/3.2` | OPS base URL, including the version |
| `ANTERIA_COOKIE_SECURE` | `false` | Set to `true` behind HTTPS |
| `ANTERIA_TRUST_PROXY` | `false` | Set to `true` behind a reverse proxy that sets `X-Forwarded-For`: failed sign-ins are then counted per client address, not only per account |
| `ANTERIA_ALLOWED_ORIGINS` | (none) | Browser origins allowed to call `/mcp`, comma-separated |
| `ANTERIA_MAX_RESPONSE_CHARS` | `100000` | Default result size |
| `ANTERIA_MAX_RESPONSE_CHARS_CEILING` | the default size | The most a call may ask for with `max_chars` |
| `ANTERIA_RESULT_CACHE_MB` | `200` | Memory for result parts kept for `continue_result` (0: off) |
| `ANTERIA_RESULT_CACHE_MINUTES` | `15` | How long those parts are kept |
| `ANTERIA_USAGE_RETENTION_DAYS` | `365` | How long the usage log is kept |
| `ANTERIA_WATCH_HOURS` | `1-6` | Hours of the server's local day when due watches run (`0-24`: any time) |
| `RUST_LOG` | | Log filter, e.g. `anteria=info,warn` |

## Deployment

- Put the server behind a **TLS reverse proxy** for anything beyond localhost, and set
  `ANTERIA_COOKIE_SECURE=true`, and `ANTERIA_TRUST_PROXY=true` if the proxy sets
  `X-Forwarded-For` (nginx: `proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;`) and
  the server cannot be reached around it. Behind nginx, streamed responses are sent with
  `X-Accel-Buffering: no`, so they are not buffered.
- **Back up** the database (`anteria-server admin backup DIR`, safe while the server runs) and,
  separately, the master key (or remember its passphrase). The CPC title index can be rebuilt at
  any time and needs no backup; so can the local arXiv copy, downloaded again in a few hours.
- The MCP endpoint is Streamable HTTP; see [Protocol](../protocol).

### The two programs and desktop mode

- `anteria-server` always runs as a server. `--env FILE` reads `KEY=value` lines first (blank lines,
  `#` comments and `export ` allowed, matching quotes removed); variables already set win.
- `anteria` is the one to double-click. It enters desktop mode when started with no arguments, no
  `ANTERIA_*` setting and no `anteria.db` in the current folder, or with
  `--desktop`. Otherwise it runs as a server with a warning.
- Both are built from the same code: `src/lib.rs` and the modules; the binaries only choose the mode.

**Desktop mode**
- It changes defaults only: database and key file in the user's data folder, `ANTERIA_BIND`
  `127.0.0.1:8737`, `ANTERIA_WATCH_HOURS` `0-24`. Settings given in the environment still win.
- The browser opens on `/admin`; on a new install, on `/admin/setup?code=…` with the setup code
  filled in and hidden (the wizard ignores a wrong code in the address).
- If the address is taken by a running Anteria (its `/healthz` answers), the new start opens the
  browser on it and exits. If another program holds it, startup fails with a message.
- On Linux, started without a terminal, it reopens itself in one (`x-terminal-emulator`,
  `gnome-terminal`, `konsole`, `xfce4-terminal`, `mate-terminal`, `kitty` or `xterm`), so there is a
  window to close. After a startup error the window waits for Enter.

**Downloads** are built by `.github/workflows/release.yml` on a `v*` tag, for Linux x86_64 and ARM64
(built on Ubuntu 22.04 for an older glibc), Windows x86_64, and macOS (one binary for Apple silicon
and Intel): `anteria-<system>` holds `anteria`, `anteria-server-<system>` holds `anteria-server`.
They are not code-signed.

### Admin commands

`anteria-server admin` sets a server up without a browser, for scripts and playbooks. Run it as the
service's user with the server's settings, `--env FILE`, and give absolute paths in them.

| Command | What it does |
|---|---|
| `init --username NAME --password-file F` | Creates the first admin and, if no master key is given, the key file |
| `source set SOURCE --secret-file F` | Stores a source's key, encrypted: `ops` (consumer key on line 1, secret on line 2), `uspto`, `brave`, `openalex`, `core` |
| `source list` | Which sources have a key, never the keys |
| `tool list` | Every tool, the services it uses, whether it is on for the server |
| `service list` | Every service: its ID, its name for `source set`, whether it needs a key and has one, whether it is trusted |
| `account list`, `account show NAME` | Accounts with their rules, and their tokens with theirs; never a key, only its first characters |
| `account ensure NAME [rules]` | Creates an ordinary account without a password; `--update` changes an existing one |
| `token new-key` | Prints a new random token key |
| `token ensure --account NAME --name TOKEN --key-file F [rules]` | Creates a token with that key; only its hash is stored. `--replace` changes the key of an existing token, `--update` its rules |
| `cpc load --version 2026.08` or `--zip F` | Builds the CPC title index |
| `backup DIR` | Copies the database while the server runs (not the key file) |
| `status` | Whether an admin exists, which sources have keys, the CPC version, where the master key is |

A file given as `-` is read from standard input, so secrets never appear on the command line. Each
command can be repeated and says whether it changed anything, in one line of JSON; exit status 0
(done or nothing to do), 1 (failed or refused), 2 (wrong usage). Nothing is deleted.

The rules of accounts and tokens:

| Rule option | Values | Meaning |
|---|---|---|
| `--tools a,b` | tool names, or `all` | The tools allowed |
| `--services a,b` | `epo_ops`, `uspto`, `brave`, `openalex`, `arxiv`, `crossref`, `core`, `internet_archive`, `common_crawl`, `software_heritage`, or `all` | The outside services allowed |
| `--trusted-only` | `true`, `false` | Only services marked as trusted |
| `--rate-per-minute`, `--daily-requests` | a number, or `none` | Calls per minute and per day |
| `--daily-mb` | MB, or `none` | Data per day |
| `--max-chars` | characters, or `none` | Largest response |
| `--expires` | `YYYY-MM-DD`, or `none` | Tokens only: the key is refused from that date (UTC) |

A new account or token has no limit unless one is given. A rule left out is not touched, and
changing one of an existing account or token needs `--update`. The rules are checked as the web forms
check them: a token stays within its account, and a tool or service asked for by name that could not
work is refused. Tools that cannot work with the services chosen are left out otherwise. Note that the
source `ops` of `source set` is the service `epo_ops` here.

New accounts and tokens work at once. Restart the server after `init`, `source set` and `cpc load`
(their answer says `restart_needed`). `source set` does not test the key with the source, and needs
the master key from `ANTERIA_MASTER_KEY` or a key file, not only a passphrase.

### Sessions, data and debugging

- Sessions are in memory: a restart signs everyone out.
- The SQLite database (`ANTERIA_DATABASE`) holds accounts (password hashes, sealed two-factor
  secrets), token key hashes, encrypted credentials, the usage and audit logs, watches and their
  changes.
- The usage log is pruned after `ANTERIA_USAGE_RETENTION_DAYS`; watch changes after 180 days.
- The CPC title index can be rebuilt any time, so it needs no backup.

**Debugging OPS queries**: turn on **Query log** under Settings. Every OPS request is then logged at
`info` with account id, service, path, parameters (CQL `q`, `Range`), body and OPS's answer. The
switch is audited and persists across restarts (startup warns while it is on). It is off by default
because queries show what people are researching.
