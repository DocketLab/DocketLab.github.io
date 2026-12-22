---
title: Getting started
weight: 1
---

There are two ways to run Anteria:

| | On your computer | As a server |
|---|---|---|
| **For** | One person, nobody else connects | A team, or clients on other machines |
| **Program** | `anteria`: double-click it | `anteria-server`, run as a service |
| **Settings** | None needed | `ANTERIA_*` variables, or a file given with `--env` |
| **Address** | `http://127.0.0.1:8737`, this computer only | `ANTERIA_BIND` (default `127.0.0.1:8080`) |
| **Data** | Your user data folder (see below) | `ANTERIA_DATABASE`, by default the current folder |

## On your computer

1. Download `anteria` for your system from the releases and unzip it: `anteria-windows-x86_64.zip`,
   `anteria-macos-universal.zip` (Apple silicon and Intel), or `anteria-linux-x86_64.tar.gz` /
   `anteria-linux-aarch64.tar.gz`. The programs are not signed: on Windows, SmartScreen may warn
   (**More info → Run anyway**); on macOS, right-click → **Open** → **Open**.
2. **Double-click it.** A small window shows the addresses, and the browser opens on the setup page
   with the setup code already filled in.
3. Choose your username and password. Keep the master key in a key file (the default) unless you
   want to type a passphrase at every start.
4. Continue with [Enter the sources' keys](#enter-the-sources-keys) and
   [Create a token](#create-a-token) below, with `http://127.0.0.1:8737/mcp` as the address.

To stop Anteria, close its window; double-clicking again while it runs just opens the admin UI.
Watches run whenever the computer is on. The database and key file are kept in:

| System | Folder |
|---|---|
| Windows | `%LOCALAPPDATA%\Anteria` |
| macOS | `~/Library/Application Support/Anteria` |
| Linux | `~/.local/share/anteria` (or `$XDG_DATA_HOME/anteria`) |

Back up `anteria.db` and `anteria.key` together: the key decrypts the stored API keys. Any
`ANTERIA_*` setting still applies; `anteria` started with such settings, or next to an
`anteria.db`, runs as a server instead (with a warning), and `anteria --desktop` forces desktop mode.

## As a server

You need the `anteria-server` program (a release download, or `cargo build --release` →
`target/release/anteria-server`), and the keys of the sources you want to use. The patent tools need an
EPO OPS account (free registration at [developers.epo.org](https://developers.epo.org), then
*My Apps* for a consumer key and secret); the literature and archive tools need none. See
[Sources](../sources) for what each one needs.

{{% steps %}}

### Configure and start the server

```sh
cp .env.example anteria.env     # then edit it
anteria-server --env anteria.env
```

Variables already in the environment win over the file, so a service manager (systemd) or a
container can set them directly.

The server listens on `127.0.0.1:8080` by default (`ANTERIA_BIND`). See
[Configuration](../configuration) for every setting.

### Run the install wizard

On first start the server writes a one-time **setup code** to its log. Open
<http://127.0.0.1:8080/admin/setup>, enter the code, and choose the admin username and password,
where the master key is kept (a key file, or the database sealed with a passphrase that you enter
after each restart; see [Data and security](../data-and-security#credentials-at-rest)) and whether
to turn on two-factor sign-in.

### Enter the sources' keys

Sign in at <http://127.0.0.1:8080/admin> and open **Services**. Each outside service has a card that
says what it needs. On the EPO OPS card, enter the consumer key and consumer secret and click
**Save & test**; add the keys of the other services you want the same way (USPTO, Brave Search, and
optionally OpenAlex and CORE). Keys are stored encrypted and take effect at once, with no restart.

### Create a token

Under **Tokens → New token**, give it a name (the client it is for) and save: the key is shown
once, and only its SHA-256 hash is stored. A token can be narrowed to some tools and outside
services, with its own limits.

To give someone else access, create an **account** for them under **Accounts → New account**,
with the tools and services they may use and their limits, and pass on the one-time setup link:
they choose their password and create their own tokens. See [Access control](../access-control).

### Connect a client

In Claude Code:

```sh
claude mcp add --transport http anteria http://127.0.0.1:8080/mcp \
  --header "Authorization: Bearer anteria_…"
```

Or in a client's JSON configuration:

```json
{
  "mcpServers": {
    "anteria": {
      "type": "http",
      "url": "http://127.0.0.1:8080/mcp",
      "headers": { "Authorization": "Bearer anteria_…" }
    }
  }
}
```

The page that shows a new token's key shows both, filled in.

{{% /steps %}}

{{% callout tone="warn" %}}
For anything beyond localhost, put the server behind a TLS reverse proxy and set
`ANTERIA_COOKIE_SECURE=true`. See [Deployment](../configuration#deployment).
{{% /callout %}}

## Optional extras

- **CPC title index** for `cpc_title_search`: load the official CPC Title List under
  **Settings → CPC title index** (the server downloads it, or you upload the ZIP).
- **Outside services** on the **Services** page: OpenAlex and CORE keys for `literature_search`, a
  Brave Search key for `web_search`, a USPTO Open Data Portal key for US full text.

## Clients and tool lists

A client sees a newly granted tool only when it fetches the tool list again: the server does not
notify clients of changes. Most clients do that when they reconnect (in Claude Code, `/mcp`).
Mistral Vibe keeps tool lists for 24 hours in `~/.vibe/logs/mcp-descriptors/`: remove the server's
file there and restart Vibe.

## If the client cannot connect or find the guides

- **"Authorization failed" or an OAuth sign-in window**: the server takes only the API key in the
  `Authorization: Bearer …` header and offers no OAuth. Some clients start an OAuth sign-in on any
  `401`; check that the header is set and the key copied whole.
- **The model cannot read `anteria://guides/cql`**: many clients show resources to the model only
  when you attach them. The model can read the same guides with the `read_guide` tool, which every
  key with any tool has.
