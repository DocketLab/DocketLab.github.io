---
title: Compiling and checking
description: "Installing krc, and its three commands: compile (and checking in CI that a committed pack matches its sources), fmt, and check with the rules engine. Exit statuses and a repository of rules."
weight: 6
---

krc reads and writes local files only. It opens no network connection and sends nothing anywhere.

## Installing krc

krc is built from source. You need [Rust](https://www.rust-lang.org/tools/install) 1.85 or later; krc has one dependency (`sha2`), which Cargo fetches at build time.

```shell
git clone https://github.com/DocketLab/kalends-rules-lang.git
cd kalends-rules-lang
git checkout v0.1.0
cargo build --release --locked
```

The program is `target/release/krc`; copy it to a folder on your `PATH`. The repository, [DocketLab/kalends-rules-lang](https://github.com/DocketLab/kalends-rules-lang). There are no prebuilt binaries. krc is tested on Linux.

```shell
krc --version     # krc 0.1.0
krc --help
```

### The rules engine

`krc check` hands the pack to the **rules engine**, which computes deadlines from rule packs. It is in the same repository, in the `engine/` folder, under the same MIT licence. It needs **Python 3.12 or later** and [uv](https://docs.astral.sh/uv/), which installs the engine and its one dependency, PyYAML, the first time it runs:

```shell
cd kalends-rules-lang
uv run --project engine kalends-pack-check --help   # the first run installs the engine
```

The engine is tested on Linux, with Python 3.13 and 3.14. It needs no database, no settings and no network.

## krc compile

```shell
krc compile <pack folder> -o <pack.yaml>
```

Reads every `.krl` file under the folder and writes the rule pack. If anything is wrong, it reports **every** error, each as `file:line:column: error: …`, writes nothing, and **leaves any previous `<pack.yaml>` as it was**. The output file is replaced only once the whole pack has compiled.

The compiled pack is always written the same way: the same sources give the same file, byte for byte, on any machine and in any order of files. It starts with a comment saying it is generated and by which krc version, and each rule, calendar and example is preceded by a comment naming the source file and line it came from. Rules are sorted by id then version, calendars by name. Its checksum (`manifest.checksum`) is computed as the pack format defines it.

| Option | Effect |
|---|---|
| `--allow-gaps` | missing [coverage](/rules-language/examples/#coverage-the-awkward-cases-every-rule-must-have) is a warning instead of an error, for drafts. Never for a pack that is published |
| `--check` | compiles in memory and writes nothing; exits with status 1 if `<pack.yaml>` differs in any byte from what the sources give. For CI: it proves the committed pack is the compiled sources, and was not edited by hand |

What krc checks itself: the writing rules, every required clause, the closed lists of values, periods and their conventions, versions and effective dates, examples of the right kind, duplicates, the calendars and parent rules a pack without dependencies must hold, loops of chained rules, and coverage. It does **no date arithmetic**: whether an example's dates are right is for the engine to say.

## krc fmt

```shell
krc fmt <file or folder>...
krc fmt --check <file or folder>...
```

Rewrites `.krl` files in the canonical layout: two spaces per level, single spaces between words, `->` as the arrow, one blank line between top-level blocks, and `citation`, `verification` and `note` text re-wrapped at 100 characters, split only at spaces. Comments are kept as written, and a `when` expression is never touched. **Formatting never changes the compiled pack**, apart from the source line numbers in its comments. A file that breaks the writing rules (a tab, a bad indentation) is reported and left untouched.

`--check` changes nothing and exits with status 1, naming the files that are not in the canonical layout.

## Checking with the engine

```shell
krc check <pack folder> --runner "uv run --project <kalends-rules-lang>/engine kalends-pack-check"
```

compiles the pack to a temporary file and runs the **pack check** of the rules engine on it, `kalends-pack-check`, from a copy of the `kalends-rules-lang` repository (`<kalends-rules-lang>` is its folder). The engine lives in that repository beside krc. It reads the pack and verifies its checksum, builds every rule, checks the chains of rules, computes every example and judges coverage, and prints the result:

```text
/tmp/krc-check-…/xx-guide.yaml: OK: 10 rule version(s), 30 fixture(s), 0 failing, 0 gap(s)
```

or every failing example and gap, with what was expected and what came out:

```text
/tmp/krc-check-…/xx-guide.yaml: fixture failed: xx.hearing.submissions version 1, anchor 2024-06-04: expected due 2024-05-06, got 2024-05-03
/tmp/krc-check-…/xx-guide.yaml: FAILED: 10 rule version(s), 30 fixture(s), 1 failing, 0 gap(s)
```

- The pack check needs the engine ([The rules engine](#the-rules-engine)): Python 3.12 or later and uv, but no database, no settings and no network.
- The runner can be set once in the environment instead: `export KRC_RUNNER="uv run --project <kalends-rules-lang>/engine kalends-pack-check"`. `--runner` wins over it.
- The command is split at spaces and run directly, without a shell, with the pack file as its last argument. A path with spaces cannot be given.
- A pack that [depends on others](/rules-language/calendars-and-packs/#packs-that-depend-on-others) is checked with their compiled files, given to the runner with `--with`, one for each, including the packs those depend on in turn. If two of them give different days for a calendar your rules use and your pack does not hold, the check refuses it, so that the order of the files never decides a date:

  ```shell
  krc check packs/xx-example --runner "uv run --project <kalends-rules-lang>/engine kalends-pack-check --with dist/xx-calendars.yaml"
  ```

- **Without a runner, `krc check` fails**: it never reports success on its own judgement.

```text
krc: no runner is configured, so nothing can judge the pack. Give --runner "uv run --project <kalends-rules-lang>/engine kalends-pack-check" or set KRC_RUNNER
```

## Exit status

| Status | Meaning |
|---|---|
| `0` | success |
| `1` | the sources or the pack were refused: an error, a gap, a failing example, a file not formatted, a compiled pack that differs from its sources, or no runner |
| `2` | the command was misused: an unknown option, a missing argument |

`krc check` exits with the runner's status.

## A repository of rules

The rules DocketLab writes are kept the way a firm can keep its own, in a git repository: `DocketLab/kalends-rules` (CC-BY-4.0, not public yet).

```text
packs/<name>/pack.krl      the sources of each pack, in a folder named after it
packs/<name>/...
dist/<name>.yaml           the compiled pack, committed
tools/check_packs.sh       the checks, run before every push and in CI
```

The compiled packs are committed so that a firm can read and import a pack without installing anything. `tools/check_packs.sh` refuses a change unless:

- every `.krl` file is in the canonical layout (`krc fmt --check packs`);
- each `packs/<name>/pack.krl` declares `pack <name>`;
- each pack has its `dist/<name>.yaml`, exactly what its sources compile to (`krc compile --check`), and every `dist/` file has its sources;
- with `KRC_RUNNER` set, the engine also judges every pack (`krc check`).

Its CI builds krc at the commit of its release and runs the script; the engine's judgement is run before pushing:

```shell
KRC_RUNNER="uv run --project <kalends-rules-lang>/engine kalends-pack-check" tools/check_packs.sh
```

Changes go through pull requests, and a rule change is reviewed by a second person before it is merged. No rule is presented as verified law until a qualified practitioner has verified it.
