---
title: Sources
weight: 2
---

Anteria answers from the sources prior-art and IP work needs, through one server. The server holds
one account or key per source for all its accounts; people never see them.

## Patents

| Source | Tools | Needs |
|---|---|---|
| **EPO Open Patent Services (OPS) v3.2** | `published_search`, `published_retrieve`, `published_fulltext`, `published_image`, `family`, `legal`, `citations`, `register_search`, `register_retrieve`, `cpc_search`, `cpc_retrieve`, `classification_map`, `number_convert`, `portfolio_stats`, `applicant_variants`, `watch` | An OPS account: a consumer key and secret from [developers.epo.org](https://developers.epo.org), entered on its card on the **Services** page |
| **USPTO Open Data Portal** | `published_fulltext` for US grants and pre-grant publications | An API key, on the **Services** page; without it, US text comes from OPS where it has any |

OPS serves worldwide patent publications, INPADOC families and legal status, the EP Register and the CPC scheme. Its limits are the tightest of all the sources, and the
server paces to them (see [Fair use](../fair-use)).

## Scholarly literature

| Source | Tools | Needs |
|---|---|---|
| **OpenAlex** | `literature_search` | Nothing; an optional key raises its limits |
| **arXiv** | `literature_search` | Nothing; or a [local copy](#a-local-copy-of-arxiv), so arXiv never sees the queries |
| **Crossref** | `literature_search`, `citations` with `resolve_npl` (DOIs and exact dates of non-patent citations) | Nothing |
| **CORE** | `literature_search`, on request (repository papers and theses) | An optional key |

### A local copy of arXiv

Under **Settings → Local arXiv copy**, the server keeps a copy of arXiv's metadata (titles, authors,
abstracts, first-version dates, DOIs) and `literature_search` searches arXiv in it: the query is not
sent to arXiv. OpenAlex, Crossref and CORE still receive it when chosen.

- The copy comes from arXiv's OAI-PMH interface, the way arXiv asks for its metadata to be fetched in
  bulk, at one request every 3 seconds. The first download takes a few hours (about 2.6 million
  papers, about 5 GB on disk); after that, the server updates the copy once a day.
- Until the first download completes, arXiv searches answer that the copy is not ready. They never
  fall back to asking arXiv.
- Each answer states that it came from the copy, and up to which day the copy is complete. Papers
  that arXiv announced after that day may be missing.
- The metadata is public domain (CC0). The papers stay on arxiv.org, and results link to them there.

- **Source and terms.** The copy comes from arXiv's OAI-PMH interface (<https://oaipmh.arxiv.org/oai>,
  `arXivRaw` format, the only one with every version's date), which arXiv names as the way to
  bulk-download its metadata. Requests follow arXiv's API terms: one at a time, one every 3 seconds,
  shared with live arXiv searches, and HTTP 503 `Retry-After` is obeyed. The metadata is CC0; the
  papers stay on arxiv.org, where results link.
- **Download.** The first one asks for every record (about 2.6 million, some 2,000 requests: a few
  hours). Then, while the copy is on, it is brought up to date once a day with the records changed
  since (deleted papers are removed); **Update now** starts one at once. An interrupted download
  resumes where it stopped (within 30 minutes, after a restart too); arXiv's resumption tokens expire
  at the end of the day (UTC), after which the run starts again (stored papers are kept).
- **Search.** SQLite FTS5 over title, abstract and authors, stemmed and without diacritics, ranked by
  BM25 (title 3x, authors 0.5x). The query is read like the live one: words, `"phrases"`, `AND`,
  `OR`, `NOT`, parentheses, `word*` for a prefix. `before` compares the first version's date. Unlike
  arXiv's API, the copy also matches author names. TeX accents in titles and names are turned into
  letters.
- **Storage.** `ANTERIA_ARXIV_INDEX` (default `arxiv.db` next to the database, about 5 GB once
  complete). Turning the copy off keeps the file and stops updating it. Switches and manual updates
  are audited. Format and harvest: [`src/arxiv_local.rs`](https://github.com/DocketLab/anteria/blob/main/src/arxiv_local.rs).

## The web

| Source | Tools | Needs |
|---|---|---|
| **Brave Search API** | `web_search`: pages, datasheets and manuals, with page dates | An API key; the tool is off without one |
| **Internet Archive**, **Common Crawl**, **Software Heritage** | `date_online_content`: when a page, document or code repository was publicly online | Nothing |

`web_search` goes through the server under its key, which keeps a confidential query off the
client's own search engine.

## Local data

| Source | Tools | Needs |
|---|---|---|
| **CPC title index** (the official CPC Title List) | `cpc_title_search`: words → CPC entries down to the deepest subgroups, which OPS cannot do | Loading the list under **Settings** |
| **Local arXiv copy** (arXiv's metadata) | `literature_search`, for its arXiv part | Turning it on under **Settings** |
| The server itself | `quota_status`, `continue_result` | Nothing |

## What each tool sends

Every tool is labelled with what leaves the server:

- **Content query**: words describing an invention go to a source (a CQL search to OPS, keywords to
  OpenAlex or Brave).
- **Number lookup**: only publication numbers or CPC symbols.
- **Nothing**: answered from local data.

The **Services** page of the admin UI lists every source with the tools that use it, what they send,
what the source keeps of requests, and its last success and failure. See
[Data and security](../data-and-security) for trusted marks and how keys are stored.

## The CPC title index

OPS cannot search the CPC scheme by title: `cpc_search` only reports the main groups most assigned to
documents matching some keywords. `cpc_title_search` searches every CPC entry (~254,000, down to the
deepest subgroups) by the words in its title and its parents' titles, in a local SQLite full-text
index. It uses no OPS quota.

**Loading the index**
1. Get the official **CPC Title List** (`CPCTitleList{YYYYMM}.zip`, ~5 MB) from
   <https://www.cooperativepatentclassification.org/cpcSchemeAndDefinitions/bulk>.
2. Under **Settings → CPC title index**, enter a version (e.g. `2026.08`; the server downloads it) or
   upload the ZIP (for servers without internet access).
3. Load the version OPS serves, and again when a new CPC version is published.

- The archive is checked (file names, sizes, every line, at least 200,000 entries); the new index
  replaces the old one only once fully built. Loads are audited.
- Stored in `ANTERIA_CPC_TITLES` (default `cpc-titles.db` next to the database, ~85 MB; loading takes
  one to two minutes). Until loaded, the tool answers with an error asking for it.
- Like every tool, it must be in each account's ceiling. Format and ranking:
  [`src/cpc_titles.rs`](https://github.com/DocketLab/anteria/blob/main/src/cpc_titles.rs).
