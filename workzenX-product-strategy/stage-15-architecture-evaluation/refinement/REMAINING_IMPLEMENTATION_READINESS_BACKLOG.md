# Remaining implementation readiness backlog

Date: 2026-12-24
Status: Open. Proposed solutions are not implementation readiness.

## Ready for stakeholder review

- Stage 15 architecture evaluation.
- Proposed solutions for the 16 architecture-blocking features.
- Proposed backlog for unnamed permissions, API operations, field lists, lifecycle names, and field types.
- Recommended stakeholder decisions.

## Still required before implementation

| Item | Why it still blocks implementation |
| --- | --- |
| Stakeholder architecture approval | The modular monolith and related choices are recommendations. |
| Approval of proposed permissions | 280 features still have no approved permission code. |
| Approval of proposed API operations | 280 features still have no approved functional operation. |
| Approval of proposed field lists and types | 73 field lists and the unspecified types remain unapproved. |
| Approval of proposed lifecycle names | 17 features still need approved states. |
| MBD-001 through MBD-010 | Permanent multi-business policy is unapproved. |
| AR-DEC-003 | COMPANY scope enforcement is unapproved. |
| AR-DEC-004 | Technology stack is unapproved. |
| AR-DEC-006 | Audit export permission is unapproved. |
| GAP-0003 | Card-data handling is unapproved. |
| GAP-0020 and PX-DEC-007 | Retention period is undecided. |
| WFM-DEC-008 and GAP-0018 | Jurisdiction formulas are not specified. |
| HRS-DEC-001 through HRS-DEC-008 | Hospitality operating rules remain unapproved. |
| TD-007 | Supported offline actions are unconfirmed. |

## Sequence after approval

1. Approve architecture and the blocking-feature solutions.
2. Approve the proposed specification enhancements and write the approved values into a controlled specification update.
3. Approve the technology stack.
4. Implement platform foundation, then workspace configuration, then standalone modules, then integrated journeys.
5. Keep later canonical modules in scope even if they are not in the first release.

Production implementation does not start from this backlog.
