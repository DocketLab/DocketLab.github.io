# AGENTS.md

Guidance for agents and contributors working on the DocketLab website (<https://docketlab.github.io/>). Read the workspace's root `AGENTS.md` for the mission. The theme has its own `themes/hugo-theme-popular/AGENTS.md`: read it before touching the theme's configuration, and **never edit files under `themes/`**: override them from the site's own `layouts/`, `assets/` and `i18n/` instead.

## Two audiences, on every page

The readers are **patent attorneys**, who may know little about computers, networks and servers, and **their IT teams**, who need the details. Every documentation page says which it is written for, through `audience` in its front matter (or its section's `cascade`):

- `audience = "everyone"`: plain language. No unexplained jargon; explain a technical word the first time, or link to `/glossary/`. Say what something means for the practice (confidentiality, cost, effort) before how it works.
- `audience = "it"`: technical. Exact names, paths, ports, settings and defaults; link to the reference page that backs each claim.

Pages that serve both start with a plain-language part and end with a technical one (see `content/anteria/_index.md`). Add a new word to `content/glossary.md`.

## Writing rules

- **Every claim must be backed** by the project's code or reference documentation. Do not invent features, estimates, client lists or compatibility. Say when something is untested.
- **Keep the status honest**: Anteria is an early version; the rules language is an early version (0.1.0), with no real rules written yet; `kalends-rules-lang` is public, `kalends-rules` is not yet; Hermes setup is coming soon, not yet published: say no more than its page does, and do not link to its repository.
- **Keep the licences honest**: Anteria (MIT) and the rules language and its rules engine (MIT) are open source; Hermes setup will be (0BSD); rule packs are CC-BY-4.0.
- **Announce only what the site already names.** On the rules-language pages, say *the rules engine* or *a docketing system*. Repository, package and command names are identifiers and stay as they are.
- No em dashes; use a comma or a colon (the theme's rule).
- Images need meaningful alt text; a caption goes in an italic line after a Markdown image, or the `caption` of a shortcode.
- Never put secrets, client data or real case details in examples: use `example.org` and placeholders.

## Documentation travels with behaviour

The project repositories no longer hold their websites: their documentation lives here. A change of behaviour in a project and the page that describes it are two pull requests, in two repositories, opened together.

- **Anteria**: pages in `content/anteria/`. The admin screenshots in `static/images/anteria/admin/` are copies of the server's `assets/doc/`; copy them again when they change.
- **Hermes setup**: one *coming soon* page until the project is published.
- **Rules language**: `content/rules-language/`, an overview and a guide to writing rules (first pack, rules, examples and coverage, versions, calendars and the pack file, commands, clause reference), from the language's specification (`spec/language.md` in `kalends-rules-lang`, the ground truth) and the rules repository `kalends-rules`. Update it when the language, the commands, the status or the licences change. Every example concerns the fictional office *XX*, never a real rule, and every example date and output shown has been compiled by krc and judged by the engine's pack check (`krc check` with `kalends-pack-check`) before it is published; quote krc's messages as it prints them. Write rule source in ```` ```krl ```` blocks, which `layouts/_markup/render-codeblock-krl.html` colours when the site is built (Hugo's highlighter does not know the language; keep its word lists in step with the language's keywords), and krc's messages, file trees and outputs in ```` ```text ````.

## Shortcodes (layouts/shortcodes/)

| Shortcode | Use |
|---|---|
| `callout` (theme) | `{{% callout tone="info\|tip\|warn" title="..." %}}markdown{{% /callout %}}` |
| `steps` | numbered steps: each `###` heading inside is a step |
| `cards`, `card` | a grid of link cards: `{{< card link="/anteria/sources/" title="..." icon="fa-solid fa-globe" subtitle="..." >}}` |
| `tabs`, `tab` | tabs without JavaScript, up to 8: `{{< tabs >}}{{% tab tabName="..." %}}...{{% /tab %}}{{< /tabs >}}` |
| `faq`, `question`, `checklist`, `button`, `badge` (theme) | see the theme's documentation |

Use block shortcodes on their own lines, never inside a sentence or a table cell.

## Checks

Before committing, build and check:

```shell
hugo --minify && python3 tools/check-links.py public && python3 themes/hugo-theme-popular/scripts/check-image-alt.py public
```

CI runs the same, and publishes only when they pass. Internal links in Markdown are site paths (`/hermes/egress/`) or relative ones; both are checked, anchors included.

## Updating the theme

The theme is a submodule pinned to a release tag. To update: `git -C themes/hugo-theme-popular fetch --tags && git -C themes/hugo-theme-popular checkout vX.Y.Z`, read its `CHANGELOG.md`, compare the files this site overrides (`layouts/index.html`, `layouts/docs/`, `layouts/partials/head-extra.html`) with their theme counterparts, build, check, commit. Report anything wrong in the theme's instructions upstream, as its `AGENTS.md` asks.
