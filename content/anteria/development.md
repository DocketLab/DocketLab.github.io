---
title: Development
weight: 12
---

```sh
cargo test                  # unit tests + end-to-end tests against a mock OPS server
cargo clippy --all-targets
cargo fmt --check           # rustfmt.toml: 100 columns
cargo build && ci/inspector-smoke.sh target/debug/anteria-server   # needs Node 22.23+ and jq
```

`ci/inspector-smoke.sh` starts the server on a scratch database without OPS credentials, creates an
account through the admin UI, uses its setup link, creates a token as that account, and drives
`/mcp` with its key and the
[MCP Inspector](https://github.com/modelcontextprotocol/inspector) CLI: tools are listed, tool calls that cannot succeed must come back as tool errors, and a wrong key
must be refused.

To have git refuse unformatted commits, run `git config core.hooksPath .githooks` once per clone.

The EPO publishes the OPS reference guide, OpenAPI spec and schemas the server is based on at
<https://developers.epo.org>.

## The documentation website

These pages are part of the DocketLab website, in its own repository,
[DocketLab/DocketLab.github.io](https://github.com/DocketLab/DocketLab.github.io), under
`content/anteria/`. A change of behaviour and the page that describes it are two commits in two
repositories: open both together.

The admin screenshots on these pages are copies of `assets/doc/`, the files the server's own `/doc`
page serves. When a screenshot changes, copy it to `static/images/anteria/admin/` in the website
repository too.
