# Proposed alternate-source procedure

Status: Proposed. Not applied until approved.
Related findings: SRC-000006, SRC-000007, SRC-000008, GAP-0001, GAP-0002, GAP-0003

## Rule

Do not bypass access restrictions. Do not scrape blocked sites through evasion techniques. Do not invent content that was not retrieved.

When a source is blocked, thin, login-gated, or paid, use the next legitimate source class and record the limitation.

## Preferred alternate sources when a review platform is blocked

Use these in order, after the normal source priority:

1. Official product help centers and documentation portals.
2. Official product manuals and implementation guides.
3. Official training materials and academies.
4. Official video demonstrations and webinars published by the vendor.
5. Public API, webhook, and integration documentation.
6. Release notes and changelogs.
7. Official customer case studies and solution briefs.
8. Standards bodies and industry associations.
9. Hospitality industry publications with identifiable editorial standards.
10. Accessible independent reviews that can be retrieved without bypassing controls.
11. Public practitioner discussions, treated as low-confidence opinion unless corroborated.

## Application to current Phase 0 limitations

| Limitation | Alternate path | Residual impact if unresolved |
| --- | --- | --- |
| HotelTechReport HTTP 403 | Official vendor docs, association materials, industry publications, accessible category pages if later retrieved by browser without bypass | Weaker secondary discovery of niche vendors and category naming. Primary capability claims should still come from official docs. |
| G2 HTTP 403 | Official docs first. Use accessible review extracts only as opinion leads if later retrieved without bypass | Customer-sentiment coverage will be thinner. Do not use rankings as feature evidence. |
| Capterra HTTP 403 | Same as G2 | Same as G2. |
| OpenTravel thin pages | Locate downloadable specifications, repositories, or alternate official pages | Integration-pattern research remains incomplete until specification files are read. |
| PCI library index only | Retrieve the published standard documents from the official library if accessible | Payment-control requirements remain pattern-level until the standard text is read. |
| Login-only or paid manuals | Use public docs and mark the rest `Not publicly documented` or inaccessible | Enterprise feature depth may be understated. Do not infer absence. |

## Browser retrieval

A browser-based retrieval path may be used later when a page requires JavaScript and is otherwise publicly intended for reading. That is not authorization to circumvent paywalls, logins, or access controls.

## Quality impact statement

If blocked review platforms remain inaccessible:

- Vendor discovery may miss some secondary or niche products.
- Customer opinion evidence will be thinner.
- Capability verification quality can remain high if official documentation is used as the primary evidence source.
- The research must report this limitation in the coverage audit rather than compensate with unsourced claims.

## What this procedure does not change

- Official documentation remains preferred over reviews.
- Rankings and anonymous reviews remain secondary opinion.
- Inaccessible sources remain recorded as gaps.
