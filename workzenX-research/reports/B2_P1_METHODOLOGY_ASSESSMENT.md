# B-2.P1 pilot methodology assessment

Date: 2026-12-21
Batch: B-2.P1

## What worked

- Official help articles and the OPERA user guide supported capability records with named procedures, inputs, and limits.
- Pre-taxonomy capability IDs stayed separate from canonical workzenX feature IDs.
- One assignment per product prevented duplicate pilot research.
- VAL-B2 rejected unsupported verified capabilities in synthetic fixtures before production rows were trusted.

## Weaknesses found

### Capability extraction granularity

The OPERA guide is too large for one pilot pass. Contents headings can name a procedure without documenting its behavior. The pilot therefore re-read the guide body before keeping a verified procedure claim. Later batches need a rule that a contents heading alone is partial evidence.

Help-center products were easier to extract at article level, but one overview article can bundle several capabilities. Splitting those statements is necessary, and each split still needs its own evidence location.

No fixed capability count was used. Counts differ because the examined documentation differs.

### Evidence model

A source ID and a verified status are not enough. The claim must point to a retrieved passage that supports the stated behavior. The current claim schema stores that location in notes rather than a dedicated field. A dedicated evidence-location field would make review easier.

Product-page statements and help-center overview language can overstate implementation. The pilot kept those statements out of verified procedure claims unless the user guide or a procedural help article supported them.

### Structured schemas

`discovered_capabilities.csv` does not have columns for roles, inputs, outputs, workflow, configuration, approvals, evidence location, or outstanding questions. Those fields were preserved in the capability markdown records. Later batches will be harder to audit unless the schema gains those columns or a linked detail table.

`product_capability_mappings.csv` can store native versus integration classification. It should remain pre-taxonomy and keep `feature_id` empty.

### Validation framework

`pre_phase2` now checks evidence claims, company-product consistency, research-purpose sources, and empty feature IDs. It does not re-fetch URLs or judge whether a quoted passage actually supports the claim. Human review remains necessary.

The progress dashboard checks selected counts only. Source and capability counts can drift unless they are updated with the claim count.

### Documentation process

Salesforce and other scripted help centers may need rendered retrieval. Static fetch can return a shell. The pilot used rendered or fully retrieved official pages and did not treat search snippets as verification.

Official product URLs on discovery records often point to a company site. Profiling should add product-documentation sources without replacing the recorded official website unless identity evidence requires a correction.

## Recommendation for sponsor review

Do not authorize large-scale Phase 2 until the sponsor accepts this pilot or directs schema and extraction corrections. The four profiles are usable pilot samples. They are not complete competitor profiles.
