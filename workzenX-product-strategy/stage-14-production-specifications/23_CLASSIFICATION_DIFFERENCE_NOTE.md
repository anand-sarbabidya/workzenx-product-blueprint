# Classification difference note

Date: 2026-12-24
Status: Audit explanation. Stage 15 is not started.

## Previous Fully specified

The previous semantic coverage register used Fully specified for 151 original requirements. That classification meant the earlier Stages 8 to 12 review found the obligation specified in the documentation then under review. It was not a Stage 14 completion decision, not an implementation result, and not production approval.

## Current Functionally specified for review

Stage 14 uses Functionally specified for review. That classification means the Stage 14 package records operating behavior, refusal, permission, and acceptance, and the review did not find an open decision that blocks that behavior. It is a review classification. It is not marked complete. It is not implemented. It is not production-ready.

## Why the counts differ

The two classifications use different tests and different dates. A previous Fully specified row was reassessed for Stage 14. It was not copied forward as completion.

Of the 151 requirements previously marked Fully specified:

- 131 are now Functionally specified for review.
- 20 are now Specified with open limitation.

Of the requirements now marked Functionally specified for review, only 131 were previously Fully specified. The others were previously Referenced, Partially specified, Specified with open limitation, Proposed, Awaiting stakeholder clarification, or Conflicting and unresolved.

## Reference is not completion

A requirement is not complete merely because `02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv` names a file and section. The reference is the place a reviewer must read. Completion requires the cited section to specify the obligation, including refusal, permission, and acceptance, and requires open decisions to be closed. Records that are not Functionally specified for review are listed in `22_DEFERRAL_JUSTIFICATION_REGISTER.csv`.
