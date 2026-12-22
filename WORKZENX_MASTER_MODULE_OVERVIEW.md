# workzenX master module overview

Date: 2026-12-22
Status: Revised provisional hierarchy for sponsor approval. Not an approved taxonomy.

This overview reflects the revised draft. The first draft is preserved under `workzenX-research/03_product_taxonomy/first_draft/`.

Canonical identifiers are not finalized. Phase 4 has not started.

Parent relationships are recorded in the structured datasets. This overview presents those relationships; it does not infer them.

## Summary counts

| Item | Count |
| --- | --- |
| Business domains | 10 |
| Business modules | 47 |
| Business submodules | 71 |
| Proposed features | 195 |
| Shared platform services | 12 |
| Discovered capabilities with dispositions | 291 |
| Mandate seed items reconciled | 153 |
| Standalone and commercial candidates assessed | 36 |
| Solution bundles | 9 |
| Structured relationships | 720 |

## Distinction of review objects

- Business modules are functional owners. Their commercial classification is recorded separately.
- Standalone product candidates are commercial assessments. Not every candidate is approved as a separate product.
- Shared platform services support modules and are not sold as the business solution.
- Industry solution bundles group modules for an operator type and do not change ownership.

## Hierarchy

### R3D-01 Property stay operations

#### R3M-001 Hotel property management

Parent domain: R3D-01. Commercial classification: industry_solution_bundle.

##### R3S-001 Property operating controls

- R3F-0195 Coordinate property stay operations (competitor-supported; parent R3S-001)
  - DCAP-000176

#### R3M-002 Room management

Parent domain: R3D-01. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-002 Room inventory and status

- R3F-0008 Review and update room status (competitor-supported; parent R3S-002)
  - DCAP-000008
  - DCAP-000096
  - DCAP-000136
  - DCAP-000153
  - DCAP-000166
  - DCAP-000195
- R3F-0044 Take a room out of order or out of service (competitor-supported; parent R3S-002)
  - DCAP-000053
- R3F-0162 Take a room out of service (competitor-supported; parent R3S-002)
  - DCAP-000119

##### R3S-003 Room allocation

- R3F-0005 View the room diary and assign rooms (competitor-supported; parent R3S-003)
  - DCAP-000005
  - DCAP-000169
  - DCAP-000177
  - DCAP-000194
- R3F-0167 Place a room on hold (competitor-supported; parent R3S-003)
  - DCAP-000100
- R3F-0168 Swap or shift assigned rooms (competitor-supported; parent R3S-003)
  - DCAP-000101
- R3F-0169 Move an in-house guest to another room (competitor-supported; parent R3S-003)
  - DCAP-000105
- R3F-0170 Batch-assign rooms to arrivals (competitor-supported; parent R3S-003)
  - DCAP-000112

##### R3S-004 Room availability and restrictions

- R3F-0068 Set availability, restrictions, and sell limits (competitor-supported; parent R3S-004)
  - DCAP-000113
- R3F-0180 Review property availability (competitor-supported; parent R3S-004)
  - DCAP-000114
- R3F-0193 Maintain sell limits (competitor-supported; parent R3S-004)
  - DCAP-000115
- R3F-0194 Apply a temporary room condition (competitor-supported; parent R3S-004)
  - DCAP-000120

#### R3M-003 Reservation management

Parent domain: R3D-01. Commercial classification: viable_standalone_candidate.

##### R3S-005 Individual reservations

- R3F-0002 Search availability and create a reservation (competitor-supported; parent R3S-005)
  - DCAP-000002
  - DCAP-000043
  - DCAP-000084
  - DCAP-000089
  - DCAP-000095
  - DCAP-000161
  - DCAP-000167
  - DCAP-000171
  - DCAP-000172
  - DCAP-000178
  - DCAP-000185
  - DCAP-000190
- R3F-0003 Cancel or reinstate a reservation (competitor-supported; parent R3S-005)
  - DCAP-000003
  - DCAP-000193
- R3F-0037 Book a member rate or multi-leg stay (competitor-supported; parent R3S-005)
  - DCAP-000044
- R3F-0063 Create a walk-in reservation (competitor-supported; parent R3S-005)
  - DCAP-000099
  - DCAP-000162
- R3F-0093 Create a split-stay reservation (competitor-supported; parent R3S-005)
  - DCAP-000090
- R3F-0095 Issue a booking confirmation (competitor-supported; parent R3S-005)
  - DCAP-000189
- R3F-0179 Book a multi-leg stay (competitor-supported; parent R3S-005)
  - DCAP-000045

##### R3S-006 Group and block reservations

- R3F-0004 Create and manage group blocks (competitor-supported; parent R3S-006)
  - DCAP-000004

##### R3S-007 Rates and packages

- R3F-0094 Create a rate plan (competitor-supported; parent R3S-007)
  - DCAP-000197

#### R3M-004 Front desk and night audit

Parent domain: R3D-01. Commercial classification: dependent_component.

##### R3S-008 Check-in and check-out

- R3F-0006 Check a guest in (competitor-supported; parent R3S-008)
  - DCAP-000006
  - DCAP-000085
  - DCAP-000091
  - DCAP-000163
  - DCAP-000168
  - DCAP-000173
  - DCAP-000179
  - DCAP-000186
  - DCAP-000191
  - DCAP-000198
- R3F-0007 Queue an arrival (competitor-supported; parent R3S-008)
  - DCAP-000007
- R3F-0043 Check a guest out (competitor-supported; parent R3S-008)
  - DCAP-000052
  - DCAP-000088
  - DCAP-000092
  - DCAP-000106
  - DCAP-000108
  - DCAP-000164
  - DCAP-000170
  - DCAP-000175
  - DCAP-000180
  - DCAP-000187
  - DCAP-000188
  - DCAP-000192
- R3F-0089 Check out from a departure list or report (competitor-supported; parent R3S-008)
  - DCAP-000152
- R3F-0096 Add an accompanying guest (competitor-supported; parent R3S-008)
  - DCAP-000199
- R3F-0113 Complete mobile or guest self check-in (competitor-supported; parent R3S-008)
  - DCAP-000227
- R3F-0163 Flag an arrival for advance check-in (competitor-supported; parent R3S-008)
  - DCAP-000102
- R3F-0164 Check in multiple arrivals together (competitor-supported; parent R3S-008)
  - DCAP-000103
- R3F-0165 Reverse a same-day check-in (competitor-supported; parent R3S-008)
  - DCAP-000104
- R3F-0166 Reinstate a checked-out reservation (competitor-supported; parent R3S-008)
  - DCAP-000109

##### R3S-009 Night audit and cashier close

- R3F-0011 Close the business date (competitor-supported; parent R3S-009)
  - DCAP-000011
  - DCAP-000165
- R3F-0045 Close a cashier shift (competitor-supported; parent R3S-009)
  - DCAP-000054

#### R3M-005 Guest folio and billing

Parent domain: R3D-01. Commercial classification: dependent_component.

##### R3S-010 Folio charges and adjustments

- R3F-0010 Open and manage a guest folio (competitor-supported; parent R3S-010)
  - DCAP-000010
  - DCAP-000046
  - DCAP-000086
  - DCAP-000093
  - DCAP-000097
- R3F-0038 Post a reservation charge (competitor-supported; parent R3S-010)
  - DCAP-000047
  - DCAP-000156
- R3F-0039 Adjust a reservation charge (competitor-supported; parent R3S-010)
  - DCAP-000048
  - DCAP-000158
- R3F-0040 Transfer reservation charges (competitor-supported; parent R3S-010)
  - DCAP-000049
- R3F-0091 Split a bill and adjust folio lines (competitor-supported; parent R3S-010)
  - DCAP-000087

##### R3S-011 Folio settlement and invoicing

- R3F-0041 Post a folio payment (competitor-supported; parent R3S-011)
  - DCAP-000050
  - DCAP-000157
  - DCAP-000174
  - DCAP-000181
- R3F-0042 Generate a folio or invoice (competitor-supported; parent R3S-011)
  - DCAP-000051
  - DCAP-000160
  - DCAP-000196
- R3F-0066 Keep a folio open after departure (competitor-supported; parent R3S-011)
  - DCAP-000107
- R3F-0076 Export folio or fiscal supporting documents (competitor-supported; parent R3S-011)
  - DCAP-000130
- R3F-0092 Refund a folio payment (competitor-supported; parent R3S-011)
  - DCAP-000159
- R3F-0182 Maintain fiscal supporting documents (competitor-supported; parent R3S-011)
  - DCAP-000131

#### R3M-006 Housekeeping management

Parent domain: R3D-01. Commercial classification: viable_standalone_candidate.

##### R3S-012 Cleaning assignment and status

- R3F-0009 Generate and assign housekeeping tasks (competitor-supported; parent R3S-012)
  - DCAP-000009
  - DCAP-000094
  - DCAP-000135
  - DCAP-000139
  - DCAP-000228
  - DCAP-000250
- R3F-0017 Assign cleaning jobs and show the housekeeping timeline (competitor-supported; parent R3S-012)
  - DCAP-000017
  - DCAP-000018
  - DCAP-000019
  - DCAP-000058
- R3F-0020 Synchronize housekeeping with the property system (competitor-supported; parent R3S-012)
  - DCAP-000022
  - DCAP-000023
- R3F-0046 Predict or record cleaning duration (competitor-supported; parent R3S-012)
  - DCAP-000055
- R3F-0047 View housekeeping work above one property (competitor-supported; parent R3S-012)
  - DCAP-000056
  - DCAP-000057
- R3F-0097 Configure housekeeping status codes and cleaning schedules (competitor-supported; parent R3S-012)
  - DCAP-000182
  - DCAP-000183
- R3F-0183 Use the housekeeping board (competitor-supported; parent R3S-012)
  - DCAP-000116
- R3F-0184 Track housekeeping attendant progress (competitor-supported; parent R3S-012)
  - DCAP-000121

##### R3S-013 Housekeeping inspection and exceptions

- R3F-0018 Use housekeeping checklists and inspections (competitor-supported; parent R3S-013)
  - DCAP-000020
- R3F-0069 Record housekeeping discrepancies and room conditions (competitor-supported; parent R3S-013)
  - DCAP-000117
- R3F-0080 Record housekeeping exceptions (competitor-supported; parent R3S-013)
  - DCAP-000140

### R3D-02 Distribution and revenue

#### R3M-007 Channel management

Parent domain: R3D-02. Commercial classification: viable_standalone_candidate.

##### R3S-014 Channel inventory publication

- R3F-0090 Publish channel rates, availability, and restrictions (competitor-supported; parent R3S-014)
  - DCAP-000154
  - DCAP-000222
- R3F-0173 Set channel sell limits (competitor-supported; parent R3S-014)
  - DCAP-000122
- R3F-0174 Bulk-update channel inventory (competitor-supported; parent R3S-014)
  - DCAP-000243
- R3F-0175 Distribute a multi-property rate plan (competitor-supported; parent R3S-014)
  - DCAP-000244

#### R3M-008 Direct booking

Parent domain: R3D-02. Commercial classification: viable_standalone_candidate.

##### R3S-015 Booking engine

- R3F-0110 Create a direct-booking widget (competitor-supported; parent R3S-015)
  - DCAP-000224
- R3F-0141 Publish a hospitality website (competitor-supported; parent R3S-015)
  - DCAP-000282

#### R3M-009 Central reservations

Parent domain: R3D-02. Commercial classification: viable_standalone_candidate.

##### R3S-016 Central reservation intake

- R3F-0109 Create a central reservation (competitor-supported; parent R3S-016)
  - DCAP-000223
- R3F-0177 Guide a call-center reservation (competitor-supported; parent R3S-016)
  - DCAP-000280

#### R3M-010 Revenue management

Parent domain: R3D-02. Commercial classification: viable_standalone_candidate.

##### R3S-017 Price controls and upload

- R3F-0111 Set a base price and upload prices (competitor-supported; parent R3S-017)
  - DCAP-000225
  - DCAP-000251
  - DCAP-000252

#### R3M-011 Hotel content management

Parent domain: R3D-02. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-018 Content and media

- R3F-0129 Manage and distribute hotel content (competitor-supported; parent R3S-018)
  - DCAP-000266
  - DCAP-000267

#### R3M-012 Market intelligence and rate parity

Parent domain: R3D-02. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-019 Market comparison and parity

- R3F-0130 Review market rates and parity violations (competitor-supported; parent R3S-019)
  - DCAP-000268
  - DCAP-000269
- R3F-0142 Bid and match metasearch prices (competitor-supported; parent R3S-019)
  - DCAP-000283

### R3D-03 Guest and customer relationships

#### R3M-013 Customer relationship management

Parent domain: R3D-03. Commercial classification: viable_standalone_candidate.

##### R3S-020 Customer and account profiles

- R3F-0001 Create and maintain a customer profile (competitor-supported; parent R3S-020)
  - DCAP-000001
- R3F-0112 Unify guest profiles across outlets (competitor-supported; parent R3S-020)
  - DCAP-000226
- R3F-0128 Apply a group guest-profile hierarchy (competitor-supported; parent R3S-020)
  - DCAP-000265

##### R3S-021 Pipelines, campaigns, and sales activity

- R3F-0124 Create and customize a CRM pipeline (competitor-supported; parent R3S-021)
  - DCAP-000260

#### R3M-014 Loyalty and rewards

Parent domain: R3D-03. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-022 Tiers, awards, and claims

- R3F-0016 Manage loyalty claims, tiers, and awards (competitor-supported; parent R3S-022)
  - DCAP-000016
  - DCAP-000271

#### R3M-015 Guest communication and concierge

Parent domain: R3D-03. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-023 Guest messages and concierge

- R3F-0067 Send a guest message or set a wake-up call (competitor-supported; parent R3S-023)
  - DCAP-000110
- R3F-0131 Sell ancillary offers and guide a call-center booking (competitor-supported; parent R3S-023)
  - DCAP-000270
- R3F-0134 Build a shared guest itinerary (competitor-supported; parent R3S-023)
  - DCAP-000274
- R3F-0161 Schedule a wake-up call (competitor-supported; parent R3S-023)
  - DCAP-000111

#### R3M-016 Reputation and guest feedback

Parent domain: R3D-03. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-024 Reviews and feedback

- R3F-0132 Collect reviews and guest feedback (competitor-supported; parent R3S-024)
  - DCAP-000272

### R3D-04 Outlets, events, and leisure

#### R3M-017 Restaurant management

Parent domain: R3D-04. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-025 Restaurant operations

- R3F-0152 Represent restaurant management beyond the register (proposed; parent R3S-025)

#### R3M-018 Point of sale

Parent domain: R3D-04. Commercial classification: viable_standalone_candidate.

##### R3S-026 Outlet checks and menu

- R3F-0114 Take an outlet payment and maintain menu items (competitor-supported; parent R3S-026)
  - DCAP-000230
- R3F-0171 Add or archive a menu item (competitor-supported; parent R3S-026)
  - DCAP-000231

#### R3M-019 Dining reservations

Parent domain: R3D-04. Commercial classification: viable_standalone_candidate.

##### R3S-027 Dining booking

- R3F-0127 Book a dining reservation (competitor-supported; parent R3S-027)
  - DCAP-000264

#### R3M-020 Spa and wellness

Parent domain: R3D-04. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-028 Spa schedule

- R3F-0135 Schedule spa services (competitor-supported; parent R3S-028)
  - DCAP-000275

#### R3M-021 Golf and recreation

Parent domain: R3D-04. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-029 Tee sheet and multi-course operations

- R3F-0144 Operate a golf tee sheet and multi-course operation (competitor-supported; parent R3S-029)
  - DCAP-000285
  - DCAP-000286

#### R3M-022 Sales and event management

Parent domain: R3D-04. Commercial classification: viable_standalone_candidate.

##### R3S-030 Event booking

- R3F-0136 Create an event (competitor-supported; parent R3S-030)
  - DCAP-000276

##### R3S-031 Group opportunity intelligence

- R3F-0143 Identify group meeting opportunities (competitor-supported; parent R3S-031)
  - DCAP-000284

### R3D-05 Work, maintenance, and assets

#### R3M-023 Task management

Parent domain: R3D-05. Commercial classification: viable_standalone_candidate.

##### R3S-032 Work items and assignment

- R3F-0030 Create and update a work item (competitor-supported; parent R3S-032)
  - DCAP-000035
- R3F-0031 Break work into subtasks and checklists (competitor-supported; parent R3S-032)
  - DCAP-000036
- R3F-0034 Configure custom fields and task types (competitor-supported; parent R3S-032)
  - DCAP-000039
  - DCAP-000079
  - DCAP-000080
  - DCAP-000081
- R3F-0036 Share a work item (competitor-supported; parent R3S-032)
  - DCAP-000041
- R3F-0049 Send internal team messages (competitor-supported; parent R3S-032)
  - DCAP-000060
  - DCAP-000150
- R3F-0058 Attach files and comments to a work item (competitor-supported; parent R3S-032)
  - DCAP-000074
- R3F-0059 Follow a work item (competitor-supported; parent R3S-032)
  - DCAP-000076
- R3F-0061 Import work items from a spreadsheet (competitor-supported; parent R3S-032)
  - DCAP-000078
- R3F-0081 Assign a shift task list (competitor-supported; parent R3S-032)
  - DCAP-000142
- R3F-0087 Track time against work items (competitor-supported; parent R3S-032)
  - DCAP-000149
- R3F-0158 Define custom task types (competitor-supported; parent R3S-032)
  - DCAP-000070
- R3F-0159 Use a task checklist (competitor-supported; parent R3S-032)
  - DCAP-000073
- R3F-0160 Comment on a work item (competitor-supported; parent R3S-032)
  - DCAP-000075
- R3F-0188 Assign a work item to one or more people (competitor-supported; parent R3S-032)
  - DCAP-000071

##### R3S-033 Task templates and recurring work

- R3F-0035 Create recurring work (competitor-supported; parent R3S-033)
  - DCAP-000040
- R3F-0060 Save and apply a task template (competitor-supported; parent R3S-033)
  - DCAP-000077

#### R3M-024 Project management

Parent domain: R3D-05. Commercial classification: viable_standalone_candidate.

##### R3S-034 Projects and workspaces

- R3F-0032 View work in list, board, and timeline forms (competitor-supported; parent R3S-034)
  - DCAP-000037
- R3F-0086 Create project documents and dashboards (competitor-supported; parent R3S-034)
  - DCAP-000147
- R3F-0104 Create a project workspace (competitor-supported; parent R3S-034)
  - DCAP-000207
- R3F-0178 Create a project dashboard (competitor-supported; parent R3S-034)
  - DCAP-000148

##### R3S-035 Dependencies, statuses, and delivery

- R3F-0057 Define task dependencies (competitor-supported; parent R3S-035)
  - DCAP-000072
- R3F-0103 Configure statuses and workflow transitions (competitor-supported; parent R3S-035)
  - DCAP-000205
  - DCAP-000206
- R3F-0153 Support software delivery and testing statuses (stakeholder-requested; parent R3S-035)

#### R3M-025 Configurable workflow management

Parent domain: R3D-05. Commercial classification: viable_standalone_candidate.

##### R3S-036 Workflow design and execution

- R3F-0033 Automate a workflow from a trigger (competitor-supported; parent R3S-036)
  - DCAP-000038
  - DCAP-000042
  - DCAP-000208
- R3F-0099 Run a workflow instance (competitor-supported; parent R3S-036)
  - DCAP-000201
- R3F-0101 Configure conditional workflow logic (competitor-supported; parent R3S-036)
  - DCAP-000203

##### R3S-037 Workflow versioning and approvals

- R3F-0100 Add an approval step to a workflow (competitor-supported; parent R3S-037)
  - DCAP-000202
- R3F-0126 Enable workflow version control (competitor-supported; parent R3S-037)
  - DCAP-000263

#### R3M-026 Hotel service requests

Parent domain: R3D-05. Commercial classification: dependent_component.

##### R3S-038 Guest and internal requests

- R3F-0048 Track hotel service jobs (competitor-supported; parent R3S-038)
  - DCAP-000059
  - DCAP-000061
- R3F-0071 Record a guest request, complaint, or incident (competitor-supported; parent R3S-038)
  - DCAP-000124
- R3F-0139 Raise a staff safety alert (competitor-supported; parent R3S-038)
  - DCAP-000279
- R3F-0185 Create and manage a hotel request ticket (competitor-supported; parent R3S-038)
  - DCAP-000253
- R3F-0191 Manage hotel service orders (competitor-supported; parent R3S-038)
  - DCAP-000133

##### R3S-039 Shift handover and item tracking

- R3F-0073 Record a shift handover (competitor-supported; parent R3S-039)
  - DCAP-000126
- R3F-0074 Track parcels, valet, baggage, or lost items (competitor-supported; parent R3S-039)
  - DCAP-000127

#### R3M-027 Maintenance management and CMMS

Parent domain: R3D-05. Commercial classification: viable_standalone_candidate.

##### R3S-040 Work orders

- R3F-0019 Create a maintenance request from housekeeping (competitor-supported; parent R3S-040)
  - DCAP-000021
  - DCAP-000118
- R3F-0051 Prioritize maintenance by room occupancy (competitor-supported; parent R3S-040)
  - DCAP-000063
- R3F-0123 Create, start, and complete a work order (competitor-supported; parent R3S-040)
  - DCAP-000254
  - DCAP-000262

##### R3S-041 Preventive maintenance

- R3F-0021 Plan and schedule preventive maintenance (competitor-supported; parent R3S-041)
  - DCAP-000024
  - DCAP-000229
  - DCAP-000247
- R3F-0050 Control a preventive-maintenance cycle (competitor-supported; parent R3S-041)
  - DCAP-000062

#### R3M-028 Asset management

Parent domain: R3D-05. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-042 Asset register

- R3F-0052 Register assets for maintenance (competitor-supported; parent R3S-042)
  - DCAP-000064

### R3D-06 People and workforce

#### R3M-029 Human resource and employee management

Parent domain: R3D-06. Commercial classification: viable_standalone_candidate.

##### R3S-043 Employee records and organization membership

- R3F-0151 Configure location and workforce settings (competitor-supported; parent R3S-043)
  - DCAP-000221

##### R3S-044 HR approvals and self-service

- R3F-0084 Send a team announcement (competitor-supported; parent R3S-044)
  - DCAP-000145
- R3F-0107 Configure an HR approval process (competitor-supported; parent R3S-044)
  - DCAP-000214
- R3F-0186 Automate an HR workflow (competitor-supported; parent R3S-044)
  - DCAP-000215

#### R3M-030 Recruitment

Parent domain: R3D-06. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-045 Job posting and hiring intake

- R3F-0085 Post a job and collect hiring intake (competitor-supported; parent R3S-045)
  - DCAP-000146

#### R3M-031 Attendance and time management

Parent domain: R3D-06. Commercial classification: viable_standalone_candidate.

##### R3S-046 Clock events

- R3F-0023 Clock in and clock out (competitor-supported; parent R3S-046)
  - DCAP-000027
  - DCAP-000028
  - DCAP-000216
- R3F-0024 Apply location controls to clock events (competitor-supported; parent R3S-046)
  - DCAP-000029

##### R3S-047 Time-card and timesheet approval

- R3F-0056 Review a time card (competitor-supported; parent R3S-047)
  - DCAP-000068
- R3F-0108 Approve a timesheet (competitor-supported; parent R3S-047)
  - DCAP-000217
  - DCAP-000220

#### R3M-032 Leave management

Parent domain: R3D-06. Commercial classification: viable_standalone_candidate.

##### R3S-048 Leave requests and balances

- R3F-0026 Record time off on the schedule (competitor-supported; parent R3S-048)
  - DCAP-000031
- R3F-0053 Request time off (competitor-supported; parent R3S-048)
  - DCAP-000065
- R3F-0055 Maintain leave balances and policies (competitor-supported; parent R3S-048)
  - DCAP-000067

##### R3S-049 Leave approval

- R3F-0054 Approve or decline time off (competitor-supported; parent R3S-049)
  - DCAP-000066

#### R3M-033 Workforce scheduling

Parent domain: R3D-06. Commercial classification: viable_standalone_candidate.

##### R3S-050 Shift planning and publication

- R3F-0025 Create and publish shifts (competitor-supported; parent R3S-050)
  - DCAP-000030
  - DCAP-000219
- R3F-0028 Generate a draft or recommended schedule (competitor-supported; parent R3S-050)
  - DCAP-000033
- R3F-0192 Generate a recommended weekly schedule (competitor-supported; parent R3S-050)
  - DCAP-000069

##### R3S-051 Labor forecast

- R3F-0027 Forecast labor for a schedule (competitor-supported; parent R3S-051)
  - DCAP-000032

#### R3M-034 Payroll management

Parent domain: R3D-06. Commercial classification: viable_standalone_candidate.

##### R3S-052 Regular and multi-location payroll

- R3F-0029 Run payroll across locations (competitor-supported; parent R3S-052)
  - DCAP-000034
- R3F-0082 Run a regular payroll from time records (competitor-supported; parent R3S-052)
  - DCAP-000143
  - DCAP-000218

##### R3S-053 Off-cycle payroll

- R3F-0083 Run an off-cycle payroll (competitor-supported; parent R3S-053)
  - DCAP-000144

#### R3M-035 Learning management

Parent domain: R3D-06. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-054 Training assignment

- R3F-0140 Assign hospitality training (competitor-supported; parent R3S-054)
  - DCAP-000281

### R3D-07 Finance and performance

#### R3M-036 Accounting management

Parent domain: R3D-07. Commercial classification: viable_standalone_candidate.

##### R3S-055 Invoices and receivables

- R3F-0078 Manage accounts receivable (competitor-supported; parent R3S-055)
  - DCAP-000134
- R3F-0115 Create and send an accounting invoice (competitor-supported; parent R3S-055)
  - DCAP-000232

##### R3S-056 Accounting actuals

- R3F-0150 Import accounting actuals (competitor-supported; parent R3S-056)
  - DCAP-000258

#### R3M-037 Expense management

Parent domain: R3D-07. Commercial classification: viable_standalone_candidate.

##### R3S-057 Expense reports

- R3F-0125 Create and submit an expense report (competitor-supported; parent R3S-057)
  - DCAP-000261

#### R3M-038 Budgeting and forecasting

Parent domain: R3D-07. Commercial classification: viable_standalone_candidate.

##### R3S-058 Budgets and forecasts

- R3F-0149 Create a budget and rolling forecast (competitor-supported; parent R3S-058)
  - DCAP-000256
  - DCAP-000257

#### R3M-039 Payment management

Parent domain: R3D-07. Commercial classification: dependent_component.

##### R3S-059 Payment capture and refund

- R3F-0119 Take a hospitality payment (competitor-supported; parent R3S-059)
  - DCAP-000237
  - DCAP-000255
- R3F-0157 Separate business payment management from payment integration (proposed; parent R3S-059)

##### R3S-060 Payment fraud review

- R3F-0138 Score card-authorization fraud risk (competitor-supported; parent R3S-060)
  - DCAP-000278

#### R3M-040 Business intelligence

Parent domain: R3D-07. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-061 Operational performance reporting

- R3F-0015 Run operational reports (competitor-supported; parent R3S-061)
  - DCAP-000015
  - DCAP-000025
  - DCAP-000098
  - DCAP-000141

### R3D-08 Procurement and inventory

#### R3M-041 Procurement management

Parent domain: R3D-08. Commercial classification: viable_standalone_candidate.

##### R3S-062 Requisitions and purchase orders

- R3F-0117 Create a requisition or purchase order (competitor-supported; parent R3S-062)
  - DCAP-000234
  - DCAP-000235
  - DCAP-000239
- R3F-0176 Create and post a purchase order (competitor-supported; parent R3S-062)
  - DCAP-000240

##### R3S-063 Procurement approval

- R3F-0121 Approve a procurement document (competitor-supported; parent R3S-063)
  - DCAP-000242

#### R3M-042 Inventory and warehouse management

Parent domain: R3D-08. Commercial classification: viable_standalone_candidate.

##### R3S-064 Storerooms and sites

- R3F-0116 Create a storeroom or inventory site (competitor-supported; parent R3S-064)
  - DCAP-000233
  - DCAP-000241

### R3D-09 Specialist operations

#### R3M-043 Membership and club management

Parent domain: R3D-09. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-065 Membership operations

- R3F-0137 Manage club membership operations (competitor-supported; parent R3S-065)
  - DCAP-000277

#### R3M-044 Parking and valet

Parent domain: R3D-09. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-066 Parking access

- R3F-0145 Control parking access and payment (competitor-supported; parent R3S-066)
  - DCAP-000287

#### R3M-045 Guest technology and access

Parent domain: R3D-09. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-067 Digital keys and access

- R3F-0070 Encode or issue a room key (competitor-supported; parent R3S-067)
  - DCAP-000123
  - DCAP-000200
- R3F-0133 Manage guest and staff access (competitor-supported; parent R3S-067)
  - DCAP-000273

##### R3S-068 Guest Wi-Fi and in-room media

- R3F-0148 Present in-room media and manage guest Wi-Fi (competitor-supported; parent R3S-068)
  - DCAP-000290
- R3F-0172 Manage guest Wi-Fi access (competitor-supported; parent R3S-068)
  - DCAP-000291

#### R3M-046 Sustainability and energy

Parent domain: R3D-09. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-069 Energy control

- R3F-0146 Control guestroom energy use (competitor-supported; parent R3S-069)
  - DCAP-000288

##### R3S-070 Sustainability records

- R3F-0147 Collect hotel sustainability data (competitor-supported; parent R3S-070)
  - DCAP-000289

#### R3M-047 Casino hospitality integration

Parent domain: R3D-09. Commercial classification: candidate_requiring_additional_evidence.

##### R3S-071 Casino and hotel data exchange

- R3F-0154 Exchange casino and hotel guest data (proposed; parent R3S-071)

### R3D-10 Shared platform

#### R3V-001 Identity and access

- R3F-0098 Sign in through the shared access service (competitor-supported; parent R3V-001)
  - DCAP-000184
- R3F-0118 Assign an application and create an access realm (competitor-supported; parent R3V-001)
  - DCAP-000236
  - DCAP-000249

#### R3V-002 Roles and permissions

- R3F-0013 Configure roles and permissions (competitor-supported; parent R3V-002)
  - DCAP-000013
  - DCAP-000155
- R3F-0062 Restrict who can configure custom fields (competitor-supported; parent R3V-002)
  - DCAP-000082
  - DCAP-000083

#### R3V-003 Tenant and organization structure

- R3F-0102 Switch or separate organizational accounts (competitor-supported; parent R3V-003)
  - DCAP-000204
  - DCAP-000246
- R3F-0105 Create a legal entity and organization hierarchy (competitor-supported; parent R3V-003)
  - DCAP-000209
  - DCAP-000210
  - DCAP-000211
- R3F-0122 Enable organization structure inside one account (competitor-supported; parent R3V-003)
  - DCAP-000245
- R3F-0155 Operate multiple businesses inside one tenant (stakeholder-requested; parent R3V-003)
- R3F-0187 Add another business to an account (competitor-supported; parent R3V-003)
  - DCAP-000248
- R3F-0189 Share or restrict a record by company (competitor-supported; parent R3V-003)
  - DCAP-000212
- R3F-0190 Configure inter-company transactions (competitor-supported; parent R3V-003)
  - DCAP-000213

#### R3V-004 Shared workflow execution service

- R3F-0156 Use a shared workflow runtime inside business modules (stakeholder-requested; parent R3V-004)

#### R3V-005 Notifications

- R3F-0196 Deliver operational notifications (stakeholder-requested; parent R3V-005)

#### R3V-006 Audit and change history

- R3F-0072 Review an operational change log (competitor-supported; parent R3V-006)
  - DCAP-000125

#### R3V-007 Integration and API gateway

- R3F-0014 Exchange data with external systems (competitor-supported; parent R3V-007)
  - DCAP-000014
- R3F-0077 Monitor asynchronous integration requests (competitor-supported; parent R3V-007)
  - DCAP-000132
- R3F-0120 Create an integration process and call hospitality APIs (competitor-supported; parent R3V-007)
  - DCAP-000238
  - DCAP-000259

#### R3V-008 Data import and export

- R3F-0075 Create and schedule a data export (competitor-supported; parent R3V-008)
  - DCAP-000128
- R3F-0181 Schedule a data export (competitor-supported; parent R3V-008)
  - DCAP-000129

#### R3V-009 Reporting services

- R3F-0197 Produce operational and consolidated reports (stakeholder-requested; parent R3V-009)

#### R3V-010 Master data and configuration

- R3F-0012 Configure screens and property controls (competitor-supported; parent R3V-010)
  - DCAP-000012
  - DCAP-000137
- R3F-0079 Recalculate synchronized operational data (competitor-supported; parent R3V-010)
  - DCAP-000138

#### R3V-011 Payment integration service

- R3F-0198 Connect a payment provider (proposed; parent R3V-011)

#### R3V-012 Localization and mobile access

- R3F-0022 Use the product in more than one language (competitor-supported; parent R3V-012)
  - DCAP-000026
- R3F-0088 Use task management on a mobile device (competitor-supported; parent R3V-012)
  - DCAP-000151

## Stop

The revised taxonomy is ready for sponsor approval. Canonical identifiers are not finalized. Phase 4, workflows, pricing, architecture, and implementation have not started.
