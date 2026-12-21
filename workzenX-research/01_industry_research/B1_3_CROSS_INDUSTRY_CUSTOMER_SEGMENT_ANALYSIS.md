# Cross-industry customer segment analysis

Date: 2026-12-21  
Scope: Bounded research for candidate standalone products only. Complete unrelated industry ERP research was not performed.

## Inclusion test applied

A non-hospitality segment was included only where the approved inclusion criteria can be met for Attendance, Task Management, HR, Payroll, Inventory, Procurement, Maintenance, CRM, or Asset Management. The seven segments named in the authorization were recorded. No additional cross-industry segment was added, because examined evidence did not justify expanding the set.

| Segment | ID | What was actually evidenced | What was not evidenced |
| --- | --- | --- | --- |
| Corporate offices | SEG-038 | Included as a bounded buyer of horizontal workforce and work products | Office-specific process study |
| Retail businesses | SEG-039 | One university-store procurement response required multi-location inventory, transfers, in-transit status, and audit history | Retail-wide software requirements |
| Manufacturing organizations | SEG-040 | US FLSA requires covered employers to keep daily and weekly hours for non-exempt workers | Manufacturing-only shift rules |
| Warehousing and logistics | SEG-041 | Included because inventory and labor processes overlap candidate products | Warehouse management system depth |
| Professional services | SEG-042 | Included for time, task, HR, payroll, and CRM overlap | Practice-management suites |
| Software development companies | SEG-043 | Included for HR, attendance, task, and project overlap | Software-vendor market research |
| Facility management | SEG-044 | Included for maintenance and asset overlap | Full FM contract operations |

## Requirement implications that are supported

- Attendance and payroll products cannot assume hotel shift patterns. For US covered employers, the supported requirement is accurate hours records. The Department of Labor does not require a particular time clock, and fixed schedules may be recorded with exceptions.
- Multi-location inventory is a documented buyer need in at least one retail procurement record. It is not proven universal.
- Manufacturing “industry-specific shift configurations” remain a discovery lead. This batch did not verify a manufacturing attendance statute beyond general FLSA recordkeeping.

## Explicit exclusions

This analysis does not define manufacturing execution systems, transportation management, retail merchandising suites, or professional-services ERP. Those would violate the inclusion test.

Canonical relevance classifications are in [segment_category_relevance.csv](../data/segment_category_relevance.csv). Most cross-industry cells are Optional, Insufficient evidence, or Not applicable for hospitality-specific categories.
