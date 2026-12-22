# DocketLab website

The source of <https://docketlab.github.io/>: DocketLab's front page, the plain-language pages for patent attorneys, the technical summary for IT teams, and the documentation of the projects:

- **Anteria** (repository [anteria](https://github.com/DocketLab/anteria)), under `content/anteria/`;
- **Rules language** (repository [kalends-rules-lang](https://github.com/DocketLab/kalends-rules-lang)), an overview and a guide to writing rules under `content/rules-language/`: the language's specification is its reference;
- **Hermes setup**, coming soon: one page, `content/hermes/_index.md`.

Built with [Hugo](https://gohugo.io) and the [Popular](https://popular.mariatta.ca/) theme, pinned as a git submodule. The site loads nothing from third parties: fonts and icons come with the theme.

## Build it

You need Hugo 0.146 or newer (the deploy workflow pins 0.154.5) and Python 3 for the checks. Nothing is downloaded at build time.

```shell
git clone --recurse-submodules git@github.com:DocketLab/DocketLab.github.io.git
cd DocketLab.github.io
hugo server                                # http://localhost:1313, reloads on change
hugo --minify                              # build into public/
python3 tools/check-links.py public        # every internal link and #anchor resolves
```

Each push to `main` builds and publishes the site with GitHub Actions (`.github/workflows/deploy.yml`); the build fails on a broken internal link or an image without alt text. One-time setting: repository **Settings → Pages → Source: GitHub Actions**.

## Layout

| Path | Holds |
|---|---|
| `hugo.toml` | site settings, menus, footer, brand colours |
| `content/` | the pages: `_index.md` (home), `about.md`, `attorneys.md`, `it.md`, `glossary.md`, `projects.md`, `contribute.md`, `code-of-conduct.md`, `blog/`, `events/`, `talks/`, `organizers/`, `authors/` |
| `content/anteria/`, `content/rules-language/` | the projects' documentation (layout `docs`, set by the `cascade` of each `_index.md`) |
| `content/hermes/` | the *coming soon* page of Hermes setup |
| `static/images/docketlab/` | the DocketLab logo (`logo.jpg`) and its "d" mark (`mark.png`), used in the header, footer and favicon |
| `static/images/anteria/` | the Anteria admin screenshots and logo |
| `layouts/` | the site's own templates: home page, documentation layout, shortcodes |
| `assets/css/docketlab.css` | the site's own styles, on top of the theme's |
| `i18n/en.toml` | the site's own interface strings |
| `tools/check-links.py` | the link checker |
| `themes/hugo-theme-popular/` | the theme (submodule, pinned to a release tag) |
| `DECISIONS.md`, `.popular-setup.json` | the answers given to the theme's setup wizard |

See `AGENTS.md` for the conventions: audiences, shortcodes, keeping the documentation in step with the projects.

## License

[CC-BY-4.0](LICENSE): reuse what you like from this website, with credit to Romain Vincent, DocketLab. The theme (`themes/hugo-theme-popular/`) is a separate project with its own licence, and the [code of conduct](content/code-of-conduct.md) is the Contributor Covenant, under its authors' terms.
