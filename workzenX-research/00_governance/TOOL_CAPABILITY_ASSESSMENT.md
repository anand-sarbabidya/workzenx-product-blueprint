# Tool capability assessment

Access date: 2026-12-21
Purpose: Phase 0 inspection of research tools. This is not competitor research.

## Available capabilities

| Capability | Result on 2026-12-21 | Research use |
| --- | --- | --- |
| Web search | Available. Returned official URLs and snippets for standards, documentation, and review sites. | Discovery and source location. Snippets are not enough for a VERIFIED capability claim. |
| Page fetch | Available. Returned usable text for several official pages, and thin text for others. | Primary retrieval for documentation pages that render as text. |
| Direct HTTP from the shell | Available. Network egress is unrestricted. | Header checks, file download attempts, and access diagnosis. |
| Browser-based retrieval | A browser subagent is available for pages that need JavaScript or block simple clients. | Use only when search and page fetch cannot retrieve the source. |
| Local validation | Python 3.12 is available. A workspace validator is included. | Identifier, header, and link checks. |
| Mermaid CLI | Not installed at Phase 0. Node and npx are available. | Later diagram checks can install a renderer if needed. Until then, diagrams are reviewed against the notation rules. |

## Access checks performed

| Source ID | URL | Check | Result |
| --- | --- | --- | --- |
| SRC-000001 | https://www.ahla.com/htng-technical-specifications | Search and page fetch | Page retrieved. HTNG technical specifications are published on the AHLA site. |
| SRC-000002 | https://opentravel.org/specifications/ | Search and page fetch | Search found the official site. Page fetch returned little body text beyond the organization footer. |
| SRC-000003 | https://opentravel.org/download-specs/ | Page fetch | Download page retrieved, but the specification files themselves were not retrieved in this check. |
| SRC-000004 | https://www.pcisecuritystandards.org/document_library/ | Search, page fetch, and HTTP | Library page is reachable. Page fetch showed the library heading and current document labels, not the full standard text. |
| SRC-000005 | https://docs.oracle.com/en/industries/hospitality/opera-cloud/26.4/index.html | Search, page fetch, and HTTP | Official documentation landing page retrieved. A table of contents was also retrievable through search. No product features were extracted for the knowledge base. |
| SRC-000006 | https://hoteltechreport.com/ | Search and HTTP | Search returned category pages. Direct HTTP retrieval returned HTTP 403 with a Cloudflare challenge. |
| SRC-000007 | https://www.g2.com/categories/hotel-management | Search and HTTP | Search returned category text. Direct HTTP retrieval returned HTTP 403. |
| SRC-000008 | https://www.capterra.com/ | HTTP | Direct HTTP retrieval returned HTTP 403. |

## What these checks do not prove

- They do not verify any vendor feature, price, or limitation.
- They do not prove that every help center, PDF, webinar, or regional government site will be reachable.
- Search snippets from review sites included rankings and product counts. Those snippets are not accepted as research findings.
- A reachable landing page does not mean the underlying manual, API reference, or standard file has been read.

## Blockers and workarounds

| Blocker | Workaround | If the workaround fails |
| --- | --- | --- |
| Review sites block direct clients | Use search extracts only as discovery leads, then try browser retrieval | Record the source as inaccessible and leave dependent claims unverified |
| Thin standards pages | Locate the downloadable specification or official repository | Record the limitation and do not summarize unread standards as if they were read |
| Login-only manuals, paid reports, private demos | Use public documentation and mark the rest unverified | Ask the sponsor only if licensed access is required for a decision |
| Non-English government pages | Retrieve the official page and record the original language | Do not invent a translation of a rule that was not read |
| Pages that change after access | Record URL, access date, and a short evidence excerpt | Re-verify before a finding is marked complete |

## Research-method consequence

External research tools are available, so later phases can proceed after approval. They are not uniformly reliable. Every later batch must record inaccessible sources instead of filling gaps from memory.

Approved alternate-source procedure: [SOURCE_ALTERNATIVES.md](SOURCE_ALTERNATIVES.md). Do not bypass access restrictions.
