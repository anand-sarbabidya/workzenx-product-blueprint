# Classification risks

Date: 2026-12-21
Status: Planning controls. No taxonomy has been approved.

## Classification criteria to apply before any catalog

A candidate is a **domain** only if it names a business area that can contain more than one module or shared service.

A candidate is a **module** only if all of the following are true:

- It has a coherent business purpose.
- It can be configured and administered as one product boundary.
- It has identifiable users, records, and reports.
- It is either independently marketable, or it is explicitly classified as a dependent component with a stated reason.

A candidate is a **submodule** only if it is a distinct business process area inside one module.

A candidate is a **feature** only if a user or an integrated system can invoke or observe it.

A candidate is a **requirement** only if it is testable.

A screen, report, button, or single user action is not automatically a feature or a module.

## Known overlap risks

| Capability | Why ownership will collide | Planning rule |
| --- | --- | --- |
| Guest profile | PMS, CRM, loyalty, and guest messaging all store guest data | One canonical guest or customer record. Other modules reference it. |
| Employee profile | Attendance, HR, payroll, tasks, and scheduling all need people records | Attendance may keep a minimal worker record when HR is not purchased. HR owns the full employee record when present. |
| Task | Housekeeping, maintenance, guest requests, and generic task tools all assign work | Decide whether Task Management is a platform component or a product. Do not specify the same task engine four times. |
| Billing | Folio, POS, AR, and accounting all post money | Folio posting, accounts receivable, and general ledger need separate owners and a reconciliation path. |
| Inventory | Hotel stores, F&B, minibar, and engineering spares all move stock | One inventory ledger model, with hospitality item classes, unless research shows a necessary split. |
| Approvals | Purchasing, leave, rate changes, refunds, and payroll corrections all approve | Shared approval service, with module-owned approval policies. |
| Reporting | Every module reports, and executives want one dashboard | Module reports stay with the module. Portfolio dashboards are a separate intelligence capability. |
| Security | Hotel physical security and software security share a word | Keep physical security operations separate from platform security requirements. |
| Channel, CRS, and booking engine | Distribution products overlap | Define boundaries from evidence before assigning modules. |
| Rate management and revenue management | PMS rate setup and RMS optimization overlap | Rate setup can exist without an RMS. Optimization is a separate capability unless evidence shows otherwise. |

## Placement classes

Every discovered capability receives one primary class:

- Independently marketable module
- Dependent functional component
- Shared platform service
- Optional extension
- Commercial bundle
- External integration capability

It may also receive applicability flags:

- Hospitality-specific
- Industry-agnostic
- Cross-industry with hospitality configuration

## Provisional hypotheses only

These are PROPOSED planning hypotheses for discussion. They are not the module catalog.

| Candidate | Hypothesis | Reason to test later |
| --- | --- | --- |
| Attendance Management | Strong standalone candidate | Can operate with a minimal worker record and produce its own reports. |
| Task Management | Standalone candidate, with hospitality configurations | Useful outside hotels, but hotel operations may need a specialized layer. |
| Authentication and tenancy | Shared platform service | Required by every module and not a hospitality product. |
| Night Audit | Dependent component | Needs business date, folios, and financial close. |
| Channel Management | Hospitality-specific standalone candidate | Commonly sold beside, and sometimes inside, a PMS. |
| Payroll | Standalone candidate with high localization cost | Cross-industry demand exists, but statutory rules differ by country. |
| Hotel PMS | Candidate bundle | Seed list mixes reservation, front desk, folio, and night audit under one market name. |
| Full general ledger | Possible module or external integration | Some hotels use specialist accounting systems. Evidence must decide the workzenX boundary. |

## Duplication rule

If two modules need the same behavior, the specification lives with the canonical owner. The other module stores a cross-reference, the data it consumes, and the failure behavior when the owner is absent.
