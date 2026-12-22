# Research progress

Last updated: 2026-12-22
Current phase: Phase 1 Complete with sponsor-accepted limitations; capability-detail correction complete; B-2.B1.2 accepted with limitations; B-2.XD complete with partial product coverage
Phase gate: Phase 0 closed. Phase 1 discovery is Complete with sponsor-accepted limitations. B-2.B1.2 is accepted with its reported limitations. The sponsor revised Phase 2 toward domain coverage and authorized B-2.XD. Remaining consecutive category batches are not authorized.
Clarification status: Amendments approved and applied; Phase 0 not reopened. The original mandate remains unchanged. The multi-business requirement is recorded as an addendum.

## Completed

| Task | Result |
| --- | --- |
| Phase 0 planning and remediation | Complete / closed |
| Preflight B-0.6 | Complete |
| Phase 1 Batch B-1.1 standards and associations | Complete with sponsor-accepted limitations (gaps remain open) |
| Phase 1 Batch B-1.2 software category discovery | Accepted by sponsor; categories remain provisional |
| Phase 1 Batch B-1.3 segments and operating models | Accepted by sponsor; 44 segments, 37 operating models, and 4,536 relevance mappings remain research entities |
| Phase 1 Batch B-1.4 regional requirement patterns | Accepted by sponsor subject to traceability correction; representative coverage only |
| Phase 1 Batch B-1.5 company and product discovery | Accepted by sponsor as provisional discovery; 125 company records are not a verified independent competitor count |
| Phase 1 Batch B-1.6 ownership and rebrand reconciliation | Accepted with documented limitations; unresolved ownership retained |
| Phase 1 Batch B-1.7 landscape consolidation and residual discovery | Complete |
| Phase 1 preflight corrections | Complete |
| Phase 1 discovery closure | Complete with sponsor-accepted limitations |
| Phase 2 Batch B-2.P1 representative product research pilot | Complete, pending sponsor review |
| Phase 2 pilot correction and deepening | Complete, partial product coverage |
| Phase 2 Batch B-2.B1.1 controlled tranche | Complete, partial product coverage |
| Capability-detail correction gate | Complete |
| Phase 2 Batch B-2.B1.2 controlled tranche | Accepted with reported limitations; partial product coverage |
| Stakeholder addendum and tiered investigation register | Recorded |
| Phase 2 Batch B-2.XD controlled cross-domain tranche | Complete, partial product coverage |

## Ongoing

B-2.XD investigation of the 24 authorized products is complete. All 24 remain partial investigations. Phase 3 has not started.

## Pending

| Task | Blocked by |
| --- | --- |
| Targeted investigation of categories listed in the B-2.XD end-of-batch report | Not authorized in this tranche |
| Remaining consecutive B-2.B1 through B-2.B4 products | Not authorized |
| B-2.XD documentation retry | Access limits recorded in GAP-0025; not authorized as a new batch |
| Taxonomy, specifications, and implementation | Later-phase authorization |

## Blocked / limited

| Item | Limitation | Effect |
| --- | --- | --- |
| Review-site retrieval | Some interactive pages gated/403 historically | Alternate sources used; GAP-0001 open |
| OpenTravel / PCI / USALI full texts | Not fully retrieved or purchase-gated | GAP-0002–0004 open |
| UN Tourism primary site | HTTP 403 on retry | Alternate official PDF used; GAP-0005 open |
| Regional category and lodging-definition depth | Representative jurisdictions only | GAP-0007 and GAP-0014 open |
| Current Bangladesh hotel VAT and India hotel GST | Current instruments not established | GAP-0015 and GAP-0016 open |
| Workforce, local tax, privacy depth, and non-English software markets | Incomplete | GAP-0018–GAP-0021 open |
| Specialist legal verification | Required before any compliance claim | GAP-0022 open; not sponsor-accepted |
| Ultimate corporate ownership | 127 company records unresolved | GAP-0023 open; unresolved ownership is not independence |
| B-2.B1.2 documentation access and identity | Help login, unresolved hosts, missing manuals, and unresolved product identity | GAP-0024 open; inaccessible documentation is not evidence of absence |
| B-2.XD documentation access, identity, and partial depth | Help shells, HTTP 403, dated payroll help, and unresolved product titles | GAP-0025 open; inaccessible documentation is not evidence of absence |
| Partial category evidence | Club/expense/IAM/iPaaS | GAP-0008 open |
| Software purchasing and some operating practices | Buyer and centralization evidence incomplete | GAP-0009–GAP-0012 open |

## Coverage dashboard

| Measure | Count |
| --- | --- |
| Discovered companies | 145 |
| Researched companies | 4 |
| Verified products | 110 |
| Software categories | 56 |
| Customer segments | 44 |
| Operating models | 37 |
| Segment and operating-model relevance rows | 4536 |
| Representative jurisdictions | 20 |
| Regional requirement patterns | 43 |
| Regional applicability rows | 46 |
| Localization requirement rows | 14 |
| Regional discovery leads | 12 |
| Identified domains | 0 |
| Identified modules | 0 |
| Identified submodules | 0 |
| Identified features | 0 |
| Discovered capabilities | 250 |
| Evidence claims | 476 |
| Documented functional requirements | 0 |
| Documented workflows | 0 |
| Documented use cases | 0 |
| Acceptance criteria | 0 |
| Documented business rules | 0 |
| Research sources | 529 |
| Tool-assessment sources | 8 |
| Total sources | 537 |
| Standards requirements rows | 6 |
| Saturation passes recorded | 16 |
| Open research gaps | 25 |
| Approved decisions | 30 |
| Mandate coverage rows | 59 |
| Final deliverables tracked | 33 |

## Validation (latest)

```bash
python3 16_validation_and_audits/validate_workspace.py --phase immediate
python3 16_validation_and_audits/validate_workspace.py --phase pre_phase2
python3 16_validation_and_audits/tests/run_fixture_tests.py
```

```text
VALIDATION PASSED (immediate)
VALIDATION PASSED (pre_phase2)
FIXTURE TESTS PASSED
```

All three commands exited 0 on 2026-12-22 after B-2.XD population and the later documentation correction. Details: [reports/B2_XD_END_OF_BATCH_REPORT.md](reports/B2_XD_END_OF_BATCH_REPORT.md).

The dashboard researched-company count remains 4 under the existing definition used for the pilot companies. Forty-one products now have partial investigations. That product count is recorded in the competitor research index and is not a completed-investigation count.

## Next task required to resume

Stop. B-2.XD is complete. Do not begin remaining consecutive category batches.
Do not start provisional Phase 3 until the domains listed in [reports/B2_XD_END_OF_BATCH_REPORT.md](reports/B2_XD_END_OF_BATCH_REPORT.md) have been addressed or the sponsor accepts that limitation.
Do not finalize the workzenX taxonomy.
Do not assign canonical workzenX feature IDs.
Do not implement software.
