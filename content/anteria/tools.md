---
title: Tools
weight: 3
---

Each tool is a separate permission, in an account's ceiling and narrowed per token, and can be
switched off for the whole server (see [Access control](../access-control)). A token can also leave
out outside services: a tool that needs one is then hidden, one with other sources uses those. Two tools are not permissions of their own:
`continue_result` comes with any tool whose results can be cut (see
[Response size](../fair-use#response-size)), and `read_guide` with any tool.

Every tool description ends with the quota the call draws on: an OPS throttle bucket
(`Quota: OPS 'search', the scarcest …`), the allowances of the other services it calls
(`Quota: Brave Search's …`), or none (`Quota: none (answered on this server …)`), so that a model
can compare costs across tools.

## Patent publications

| Tool | Source (OPS service) | What it does |
|---|---|---|
| `published_search` | `published-data/search` | CQL search of worldwide publications (one hit per simple family), optionally with biblio, abstract or full cycle, or just the count |
| `published_retrieve` | `published-data/…` | Biblio, abstract, full cycle, equivalents or image list for up to 100 numbers |
| `published_fulltext` | `…/description`, `…/claims`, `…/fulltext` | Description, claims or full-text availability, by language; from a family member when the number has none. US text from the USPTO Open Data Portal when a USPTO key is set |
| `published_image` | `published-data/images/…` | One page of a document image (PDF, PNG, TIFF) |
| `citations` | biblio and `ct=` search | What a publication cites and the families citing it; `resolve_npl` looks up non-patent citations in Crossref |
| `number_convert` | `number-service/…` | original ↔ docdb ↔ epodoc numbers |

## Families and legal status

| Tool | Source (OPS service) | What it does |
|---|---|---|
| `family` | `family/…` | INPADOC family with a summary (members per country and kind), optionally with biblio and legal; or the summaries of up to 20 families per call |
| `legal` | `legal/…` | INPADOC legal events in date order, per-country renewal and lapse status, office status and an expiry estimate |
| `register_search` | `register/search` | CQL search of the EP Register, as compact records |
| `register_retrieve` | `register/…` | EP Register biblio, events, procedural steps, UPP: the latest version of each element |

## Classification

| Tool | Source (OPS service) | What it does |
|---|---|---|
| `cpc_title_search` | none (local index) | Words → CPC entries down to the deepest subgroups, searched in the official CPC title list |
| `cpc_search` | `classification/cpc/search` | Keywords → the CPC main groups most often assigned to matching documents |
| `cpc_retrieve` | `classification/cpc/…` | CPC scheme entries with depth, ancestors and navigation, one symbol or up to 20 |
| `classification_map` | `classification/map/…` | CPC → IPC concordance |

## Portfolios

| Tool | Source (OPS service) | What it does |
|---|---|---|
| `portfolio_stats` | `published-data/search` | Statistics of every family matching a query, harvested on the server as a background job |
| `applicant_variants` | `published-data/search` | The applicant spellings in a sample of `pa="<name>"`, with counts and ready CQL clauses |
| `watch` | search and legal, at night | Saved queries and number lists rerun weekly or daily, reporting what changed |

See [Portfolios and watches](../portfolios-and-watches).

## Beyond patents

| Tool | Service | What it does |
|---|---|---|
| `literature_search` | OpenAlex, arXiv, Crossref, CORE | Papers, proceedings and preprints by keywords, optionally only those published before a date |
| `web_search` | Brave Search API | Web pages, datasheets and manuals for prior art, with page dates (off without a Brave key) |
| `date_online_content` | Internet Archive, Common Crawl, Software Heritage | When a page, document or code repository was publicly online, with links to archived copies |

## Server

| Tool | Service | What it does |
|---|---|---|
| `quota_status` | none | The OPS quota free now per throttle bucket, and the caller's own limits and usage today |
| `continue_result` | none (local cache) | The part of an earlier result that did not fit |
| `read_guide` | none | The CQL guide, the glossary and the admin's guides, for clients that do not let the model read resources |

## Results made for a model

The server reduces OPS's answers before they reach the model; see [How results are shaped](../results).

- **Results are structured**: every tool but `published_image` and `continue_result` declares an
  `outputSchema` and returns its JSON as `structuredContent`, as well as in a text block for older
  clients.
- **Arguments are checked first**: an argument the tool does not have is refused with the closest
  name it has, and the number format is read from the numbers when `format` is left out (docdb has
  dots, `EP.1000000.B1`; epodoc none, `EP1000000`), so a number copied from a result works as it is.

All tools are annotated read-only except `watch` (it saves and deletes watches) and
`portfolio_stats`: a job changes nothing outside the server, but one call can spend hundreds of
the searches every user shares, so hosts should ask before running it. `openWorldHint` is false for
the tools answered from local data.
