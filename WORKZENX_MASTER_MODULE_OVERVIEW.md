# workzenX master module overview

Date: 2026-12-22
Status: Provisional review overview. Not an approved taxonomy.

This document presents the existing provisional draft for sponsor review. It does not finalize canonical identifiers, change module boundaries, or start Phase 4.

Identifier rule: P3D, P3M, P3S, P3F, P3P, P3B, and P3V identifiers are provisional. They are not approved DOM, MOD, SUB, or FEAT identifiers. Canonical taxonomy tables remain empty.

## How to read this hierarchy

The source catalogs define domains, modules, submodules, and proposed features. The source traceability matrix places each discovered capability on a module or a shared service. It does not assign a submodule.

Where this overview places a capability under a submodule, that placement is a review aid derived from the capability name, category, and the submodule scope already described in the catalogs. It is not a taxonomy change.

A capability left at module level remains mapped only to the module recorded in the source traceability matrix.

The source module catalog lists domains and modules separately and does not record a parent-domain field. The domain grouping below is a review arrangement based on those domain purposes and module purposes. It is not an approved parent link.

## Summary counts

| Item | Count | Identifier status |
| --- | --- | --- |
| Business domains | 8 | Provisional P3D |
| Business modules | 16 | Provisional P3M |
| Business submodules | 44 | Provisional P3S-001 through P3S-044 |
| Shared platform services | 10 | P3S-045 through P3S-052, plus P3S-012 used as a shared dependency and P3V-001 payment service |
| Proposed features on submodules | 70 | Provisional P3F-001 through P3F-070 |
| Proposed innovations | 3 | Provisional P3F-071 through P3F-073; not approved behavior |
| Discovered capabilities in the traceability matrix | 291 | Historical DCAP identifiers; mapped_feature_ids remain empty |
| Capabilities given a review submodule placement | 250 | Review aid only |
| Capabilities retained at module level | 41 | Source placement unchanged |
| Standalone product candidates | 18 | Provisional P3P; packaging not approved |
| Industry-specific solution bundles | 8 | Provisional P3B; packaging not approved |
| Unresolved multi-business decisions | 10 | MBD-001 through MBD-010 remain open |

## Distinction of review objects

| Object | What it is | What it is not |
| --- | --- | --- |
| Business domain | A provisional functional grouping of modules | A commercial package or a deployment unit |
| Business module | A provisional functional area such as property operations or workforce | An approved workzenX product |
| Submodule | A narrower function inside a module or the shared platform | A finalized submodule identifier |
| Discovered capability | A competitor function recorded from examined evidence | A workzenX feature |
| Proposed feature | A draft workzenX action named for review | An approved FEAT identifier |
| Standalone product candidate | A commercial review option | An approved packaging decision |
| Shared platform service | A function used by more than one module | A standalone commercial product |
| Industry-specific solution bundle | A provisional grouping of modules for an operator type | A change to the functional hierarchy |

## Business hierarchy

### P3D-01 Stay and property operations

#### P3M-001 Property operations

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-001 Stay reservations

Proposed features:

- P3F-001 Create reservation
- P3F-002 Modify reservation
- P3F-003 Cancel reservation

Discovered capabilities with a review placement on this submodule:

- DCAP-000002 Look to Book (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000003 Cancel and reinstate reservations (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000004 Blocks (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000043 Look to Book availability and pricing search (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000044 Guaranteed member rate booking (PR-0001, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000045 Trip Composer multi-leg booking (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000084 Create reservation (PR-0011, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000089 Create reservation (PR-0013, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000090 Split-stay reservation (PR-0013, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000095 Reservation management (PR-0014, CAT-001, PARTIALLY VERIFIED, overview_only; source placement P3M-001; review placement P3S-001)
- DCAP-000099 Walk-in reservation (PR-0001, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000109 Reinstate checked-out reservation (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000114 Property availability (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000115 Sell limits (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000122 Channel sell limits (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000154 Channel rate and availability distribution (PR-0013, CAT-001, VERIFIED, overview_only; source placement P3M-001; review placement P3S-001)
- DCAP-000161 Create a reservation or walk-in (PR-0019, CAT-001, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000162 Quick Reservation walk-in (PR-0019, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000167 Create a reservation (PR-0020, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000171 Create or edit a reservation (PR-0022, CAT-001, PARTIALLY VERIFIED, overview_only; source placement P3M-001; review placement P3S-001)
- DCAP-000172 Create a single reservation (PR-0027, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000178 Create a bedroom reservation (PR-0051, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000185 Create a reservation (PR-0054, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000189 Create a booking confirmation (PR-0061, CAT-001, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000190 Create a reservation (PR-0062, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000193 Cancel a reservation (PR-0062, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000197 Create a rate plan (PR-0062, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)
- DCAP-000199 Add an accompanying guest (PR-0065, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-001)

##### P3S-002 Room inventory and status

Proposed features:

- P3F-004 Update room status
- P3F-005 Assign room

Discovered capabilities with a review placement on this submodule:

- DCAP-000005 Room Diary (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000008 Room Status (PR-0001, CAT-001, VERIFIED, overview_only; source placement P3M-001; review placement P3S-002)
- DCAP-000053 Out of order rooms (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000096 Room status management (PR-0014, CAT-001, PARTIALLY VERIFIED, overview_only; source placement P3M-001; review placement P3S-002)
- DCAP-000100 Rooms on hold (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000101 Swap or shift assigned rooms (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000105 In-house room move (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000112 Batch room assignment (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000117 Room discrepancies (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000119 Out of service rooms (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000120 Room conditions (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000123 Room key encoding (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000136 Mobile room status update (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000153 Change space status (PR-0011, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000166 Update housekeeping room status (PR-0019, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000169 Use the room plan (PR-0020, CAT-001, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000177 FortuneNext room rack (PR-0028, CAT-001, PARTIALLY VERIFIED, overview_only; source placement P3M-001; review placement P3S-002)
- DCAP-000194 Assign a room on the Room Rack (PR-0062, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000195 Review housekeeping unit conditions (PR-0062, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-002)
- DCAP-000200 Make a room key (PR-0065, CAT-001, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-002)

##### P3S-003 Arrival and departure

Proposed features:

- P3F-006 Check in
- P3F-007 Check out

Discovered capabilities with a review placement on this submodule:

- DCAP-000006 Arrivals and Check In (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000007 Queue Reservations (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000052 Check out reservation (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000085 Check in reservation (PR-0011, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000091 Check in guest (PR-0013, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000092 Check out guest (PR-0013, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000102 Advance check-in (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000103 Mass check-in (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000104 Reverse check-in (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000106 Quick check-out (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000108 Scheduled check-out (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000152 Check-out report (PR-0011, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000163 Check in an existing reservation (PR-0019, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000164 Check out a room (PR-0019, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000168 Check in from the arrivals report (PR-0020, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000170 Check out from the departure report (PR-0020, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000173 Check in a reservation (PR-0027, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000175 Check out a reservation (PR-0027, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000179 Check in a reservation (PR-0051, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000180 Check out a reservation (PR-0051, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000186 Check in a guest (PR-0054, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000187 Check out a guest (PR-0054, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000188 Check out with an open balance (PR-0054, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000191 Check in a guest (PR-0062, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000192 Check out a guest (PR-0062, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)
- DCAP-000198 Check in a reservation (PR-0065, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-003)

##### P3S-004 Guest folio

Proposed features:

- P3F-008 Post charge
- P3F-009 Settle folio

Discovered capabilities with a review placement on this submodule:

- DCAP-000010 Billing and folios (PR-0001, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000046 Billing windows (PR-0001, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000047 Post reservation charges (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000048 Adjust reservation charges (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000049 Transfer reservation charges (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000050 Post reservation payments (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000051 Generate billing-window folio (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000054 Cashier closure (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000086 Manage customer bills (PR-0011, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000087 Split an open bill (PR-0011, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000088 Check out when closing a bill (PR-0011, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000093 Reservation folio (PR-0013, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000097 Billing and folio management (PR-0014, CAT-001, PARTIALLY VERIFIED, overview_only; source placement P3M-001; review placement P3S-004)
- DCAP-000107 Post-stay charging and open folio (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000130 eFolio export (PR-0001, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000131 Fiscal supporting documents (PR-0001, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000134 Accounts receivable (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000156 Add folio charges (PR-0013, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000157 Post folio payment (PR-0013, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000158 Adjust folio charges (PR-0013, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000159 Refund folio payment (PR-0013, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000160 Create folio invoice (PR-0013, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000174 Take a reservation payment (PR-0027, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000181 Post a room-billing payment (PR-0051, CAT-001, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)
- DCAP-000196 Review a folio and create an invoice (PR-0062, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement P3S-004)

Capabilities retained at P3M-001 because the source taxonomy does not assign a submodule:

- DCAP-000001 Profiles (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000009 Housekeeping task sheets (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000011 End of Day (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000012 Page Composer and flex fields (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000013 Roles and tasks (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000094 Housekeeping room management (PR-0013, CAT-001, VERIFIED, partial_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000098 Operational performance reporting (PR-0014, CAT-001, PARTIALLY VERIFIED, overview_only; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000110 Guest messages (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000111 Wake-up calls (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000113 Inventory restrictions (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000116 Housekeeping board (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000118 Room maintenance requests (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000121 Attendant console (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000124 Service requests (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000125 Changes log (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000126 Log It shift handover (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000127 Track It item requests (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000133 Service order management (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000135 Mobile task companion (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000137 Enterprise administration configuration (PR-0001, CAT-001, VERIFIED, overview_only; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000138 Data synchronization utilities (PR-0001, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000155 Role and permission configuration (PR-0013, CAT-001, VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000165 Night audit or day close (PR-0019, CAT-001, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000176 FortuneNext front office guest journey (PR-0028, CAT-001, PARTIALLY VERIFIED, overview_only; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000182 Configure housekeeping status codes (PR-0051, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000183 Create a cleaning schedule (PR-0051, CAT-001, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000184 Use Access Evo alongside Rezlynx (PR-0051, CAT-001, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-001; review placement module level; submodule not assigned in the source taxonomy)

#### P3M-005 Service operations and tasks

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-016 Service tickets

Proposed features:

- P3F-027 Create ticket
- P3F-028 Assign ticket

Discovered capabilities with a review placement on this submodule:

- DCAP-000253 Create and manage tickets (PR-0088, CAT-017, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-016)

##### P3S-017 Work orders

Proposed features:

- P3F-029 Create work order
- P3F-030 Complete work order

Discovered capabilities with a review placement on this submodule:

- DCAP-000021 Service request integration (PR-0226, CAT-016, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-017)
- DCAP-000024 Preventive maintenance projects (PR-0226, CAT-016, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-017)
- DCAP-000229 Plan preventive maintenance and CapEx (PR-0089, CAT-016, PARTIALLY VERIFIED, overview_only; source placement P3M-005; review placement P3S-017)
- DCAP-000247 Schedule preventive maintenance (PR-0089, CAT-016, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-017)
- DCAP-000254 Create start and complete a work order (PR-0095, CAT-017, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-017)
- DCAP-000262 Create a work order (PR-0097, CAT-046, VERIFIED, operational_sequence_documented; source placement P3M-014; review placement P3S-017)

##### P3S-018 Housekeeping

Proposed features:

- P3F-031 Assign rooms
- P3F-032 Update cleaning status

Discovered capabilities with a review placement on this submodule:

- DCAP-000017 Intelligent Job Assignment (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000018 Timeline View (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000019 Room attendant mobile jobs (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000020 Customizable checklists (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000022 Two-way PMS integration (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000023 Guest reservation details (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000025 Housekeeping reporting (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000026 Multi-language support (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000055 Cleaning duration prediction (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000056 Above-property job status view (PR-0226, CAT-015, VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000057 Above Property Job Items (PR-0226, CAT-015, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000058 Timeline navigation and roster (PR-0226, CAT-015, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000059 Service job board (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000060 Team chat (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000061 Optional staff schedule for job assignment (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000062 Preventive maintenance cycle control (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000063 Vacant-room-first maintenance assignment (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000064 Asset register for maintenance projects (PR-0226, CAT-015, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000139 Housekeeping room assignment (PR-0226, CAT-015, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000140 Housekeeping room exception actions (PR-0226, CAT-015, VERIFIED, operational_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000141 Housekeeping history report (PR-0226, CAT-015, VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)
- DCAP-000228 Schedule and assign housekeeping (PR-0094, CAT-015, PARTIALLY VERIFIED, overview_only; source placement P3M-005; review placement P3S-018)
- DCAP-000250 Schedule and assign housekeeping rooms (PR-0094, CAT-015, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-005; review placement P3S-018)

##### P3S-019 Concierge

Proposed features:

- P3F-033 Update guest itinerary

Discovered capabilities with a review placement on this submodule:

- DCAP-000274 Build a shared guest itinerary (PR-0233, CAT-018, PARTIALLY VERIFIED, overview_only; source placement P3M-005; review placement P3S-019)

Capabilities retained at P3M-005 because the source taxonomy does not assign a submodule:

- DCAP-000279 Raise a staff safety alert (PR-0239, CAT-027, PARTIALLY VERIFIED, overview_only; source placement P3M-005; review placement module level; submodule not assigned in the source taxonomy)

#### P3M-013 Guest technology and access

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-034 Digital access

Proposed features:

- P3F-050 Issue guest access

Discovered capabilities with a review placement on this submodule:

- DCAP-000273 Manage guest and staff access (PR-0215, CAT-014, PARTIALLY VERIFIED, overview_only; source placement P3M-013; review placement P3S-034)

##### P3S-035 Guest Wi-Fi

Proposed features:

- P3F-051 Grant guest Wi-Fi access

Discovered capabilities with a review placement on this submodule:

- DCAP-000291 Manage guest Wi-Fi access (PR-0218, CAT-054, PARTIALLY VERIFIED, overview_only; source placement P3M-013; review placement P3S-035)

##### P3S-036 In-room media

Proposed features:

- P3F-052 Present in-room offers

Discovered capabilities with a review placement on this submodule:

- DCAP-000290 Present interactive guest-room television (PR-0219, CAT-053, PARTIALLY VERIFIED, overview_only; source placement P3M-013; review placement P3S-036)

Capabilities retained at P3M-013 because the source taxonomy does not assign a submodule:

- None.

### P3D-02 Commercial management

#### P3M-002 Distribution and booking

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-005 Channel inventory

Proposed features:

- P3F-010 Publish availability
- P3F-011 Update restrictions

Discovered capabilities with a review placement on this submodule:

- DCAP-000222 Review channel rate restrictions (PR-0052, CAT-003, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-002; review placement P3S-005)
- DCAP-000243 Bulk update inventory (PR-0052, CAT-003, VERIFIED, operational_sequence_documented; source placement P3M-002; review placement P3S-005)
- DCAP-000244 Create a multi-property rate plan (PR-0052, CAT-003, VERIFIED, operational_sequence_documented; source placement P3M-002; review placement P3S-005)

##### P3S-006 Direct booking

Proposed features:

- P3F-012 Complete a direct booking

Discovered capabilities with a review placement on this submodule:

- DCAP-000224 Create a booking engine widget (PR-0113, CAT-005, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-002; review placement P3S-006)

##### P3S-007 Central reservations

Proposed features:

- P3F-013 Create a central reservation

Discovered capabilities with a review placement on this submodule:

- DCAP-000223 Create a reservation (PR-0208, CAT-002, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-002; review placement P3S-007)

##### P3S-008 Hotel content

Proposed features:

- P3F-014 Maintain property content
- P3F-015 Distribute content

Discovered capabilities with a review placement on this submodule:

- DCAP-000266 Manage and distribute hotel content (PR-0068, CAT-004, PARTIALLY VERIFIED, overview_only; source placement P3M-002; review placement P3S-008)
- DCAP-000267 Centralize hotel media content (PR-0230, CAT-004, PARTIALLY VERIFIED, overview_only; source placement P3M-002; review placement P3S-008)

Capabilities retained at P3M-002 because the source taxonomy does not assign a submodule:

- None.

#### P3M-003 Revenue and market intelligence

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-009 Pricing controls

Proposed features:

- P3F-016 Set base price
- P3F-017 Upload prices

Discovered capabilities with a review placement on this submodule:

- DCAP-000225 Optimize pricing and inventory controls (PR-0092, CAT-006, PARTIALLY VERIFIED, overview_only; source placement P3M-003; review placement P3S-009)
- DCAP-000251 Set base price (PR-0109, CAT-006, VERIFIED, operational_sequence_documented; source placement P3M-003; review placement P3S-009)
- DCAP-000252 Upload prices (PR-0109, CAT-006, VERIFIED, operational_sequence_documented; source placement P3M-003; review placement P3S-009)

##### P3S-010 Market intelligence

Proposed features:

- P3F-018 Review competitor rates

Discovered capabilities with a review placement on this submodule:

- DCAP-000268 Review market demand and competitor rates (PR-0050, CAT-007, PARTIALLY VERIFIED, overview_only; source placement P3M-003; review placement P3S-010)

##### P3S-011 Rate parity

Proposed features:

- P3F-019 Review parity violations

Discovered capabilities with a review placement on this submodule:

- DCAP-000269 Monitor rate parity violations (PR-0234, CAT-008, PARTIALLY VERIFIED, overview_only; source placement P3M-003; review placement P3S-011)

Capabilities retained at P3M-003 because the source taxonomy does not assign a submodule:

- None.

#### P3M-015 Demand generation

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-040 Website publishing

Proposed features:

- P3F-056 Publish website content

Discovered capabilities with a review placement on this submodule:

- DCAP-000282 Publish a hospitality website (PR-0244, CAT-051, PARTIALLY VERIFIED, overview_only; source placement P3M-015; review placement P3S-040)

##### P3S-041 Metasearch

Proposed features:

- P3F-057 Manage metasearch bids

Discovered capabilities with a review placement on this submodule:

- DCAP-000283 Bid and match metasearch prices (PR-0245, CAT-052, PARTIALLY VERIFIED, overview_only; source placement P3M-015; review placement P3S-041)

##### P3S-042 Ancillary offers

Proposed features:

- P3F-058 Sell an ancillary offer

Discovered capabilities with a review placement on this submodule:

- DCAP-000270 Sell ancillary offers (PR-0210, CAT-009, PARTIALLY VERIFIED, overview_only; source placement P3M-015; review placement P3S-042)

Capabilities retained at P3M-015 because the source taxonomy does not assign a submodule:

- DCAP-000280 Guide a call-center reservation (PR-0214, CAT-035, PARTIALLY VERIFIED, overview_only; source placement P3M-015; review placement module level; submodule not assigned in the source taxonomy)

### P3D-03 Guest and customer relationships

#### P3M-004 Guest relationship and loyalty

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-012 Customer profiles

Proposed features:

- P3F-020 Create profile
- P3F-021 Merge duplicate profiles

Discovered capabilities with a review placement on this submodule:

- DCAP-000226 Unify guest profiles (PR-0115, CAT-010, PARTIALLY VERIFIED, overview_only; source placement P3M-004; review placement P3S-012)
- DCAP-000265 Group guest-profile hierarchy (PR-0115, CAT-010, PARTIALLY VERIFIED, overview_only; source placement P3M-004; review placement P3S-012)

##### P3S-013 Campaigns and segmentation

Proposed features:

- P3F-022 Create a segment
- P3F-023 Create a pipeline

Discovered capabilities with a review placement on this submodule:

- DCAP-000260 Create and customize pipelines (PR-0159, CAT-038, VERIFIED, operational_sequence_documented; source placement P3M-004; review placement P3S-013)

##### P3S-014 Loyalty

Proposed features:

- P3F-024 Maintain membership tier
- P3F-025 Redeem an award

Discovered capabilities with a review placement on this submodule:

- DCAP-000016 Membership claims and loyalty awards (PR-0001, CAT-011, VERIFIED, operational_sequence_documented; source placement P3M-004; review placement P3S-014)
- DCAP-000271 Configure loyalty tiers and awards (PR-0006, CAT-011, PARTIALLY VERIFIED, procedure_not_retrieved; source placement P3M-004; review placement P3S-014)

##### P3S-015 Reputation

Proposed features:

- P3F-026 Review guest feedback

Discovered capabilities with a review placement on this submodule:

- DCAP-000272 Collect reviews and guest feedback (PR-0132, CAT-012, PARTIALLY VERIFIED, overview_only; source placement P3M-004; review placement P3S-015)

Capabilities retained at P3M-004 because the source taxonomy does not assign a submodule:

- DCAP-000227 Complete mobile check-in (PR-0117, CAT-013, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-004; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000264 Book a dining reservation (PR-0121, CAT-010, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-004; review placement module level; submodule not assigned in the source taxonomy)

### P3D-04 Outlets and leisure

#### P3M-006 Outlet operations

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-020 Restaurant POS

Proposed features:

- P3F-034 Take an outlet payment
- P3F-035 Maintain menu items

Discovered capabilities with a review placement on this submodule:

- DCAP-000230 Take a cash payment (PR-0118, CAT-020, VERIFIED, operational_sequence_documented; source placement P3M-006; review placement P3S-020)
- DCAP-000231 Add a menu item (PR-0118, CAT-020, VERIFIED, operational_sequence_documented; source placement P3M-006; review placement P3S-020)

##### P3S-021 Spa schedule

Proposed features:

- P3F-036 Book a treatment

Discovered capabilities with a review placement on this submodule:

- DCAP-000275 Schedule spa services (PR-0017, CAT-019, PARTIALLY VERIFIED, overview_only; source placement P3M-006; review placement P3S-021)

##### P3S-022 Golf tee sheet

Proposed features:

- P3F-037 Book a tee time

Discovered capabilities with a review placement on this submodule:

- DCAP-000285 Operate a golf tee sheet (PR-0250, CAT-022, PARTIALLY VERIFIED, overview_only; source placement P3M-006; review placement P3S-022)
- DCAP-000286 Run multi-course golf operations (PR-0251, CAT-022, PARTIALLY VERIFIED, overview_only; source placement P3M-006; review placement P3S-022)

##### P3S-023 Outlet inventory

Proposed features:

- P3F-038 Record outlet stock

Discovered capabilities with a review placement on this submodule:

- None. No discovered capability was placed here in this review overview.

Capabilities retained at P3M-006 because the source taxonomy does not assign a submodule:

- None.

#### P3M-007 Sales, events, and groups

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-024 Event booking

Proposed features:

- P3F-039 Create an event

Discovered capabilities with a review placement on this submodule:

- DCAP-000276 Create an event (PR-0123, CAT-021, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-007; review placement P3S-024)

##### P3S-025 Group intelligence

Proposed features:

- P3F-040 Review group opportunities

Discovered capabilities with a review placement on this submodule:

- DCAP-000284 Identify group meeting opportunities (PR-0247, CAT-055, PARTIALLY VERIFIED, overview_only; source placement P3M-007; review placement P3S-025)

Capabilities retained at P3M-007 because the source taxonomy does not assign a submodule:

- None.

#### P3M-016 Membership and specialist operations

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-043 Membership

Proposed features:

- P3F-059 Manage membership billing

Discovered capabilities with a review placement on this submodule:

- DCAP-000277 Manage club membership operations (PR-0216, CAT-023, PARTIALLY VERIFIED, overview_only; source placement P3M-016; review placement P3S-043)

##### P3S-044 Casino integration

Proposed features:

- P3F-060 Exchange casino and hotel guest data

Discovered capabilities with a review placement on this submodule:

- None. No discovered capability was placed here in this review overview.

Capabilities retained at P3M-016 because the source taxonomy does not assign a submodule:

- None.

### P3D-05 Finance and supply

#### P3M-008 Payments and settlement

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-026 Payment capture

Proposed features:

- P3F-041 Take a folio payment

Discovered capabilities with a review placement on this submodule:

- DCAP-000237 Process hospitality payments (PR-0018, CAT-028, PARTIALLY VERIFIED, overview_only; source placement P3M-008; review placement P3S-026)
- DCAP-000255 Take a folio payment (PR-0063, CAT-028, VERIFIED, partial_sequence_documented; source placement P3M-008; review placement P3S-026)

##### P3S-027 Fraud review

Proposed features:

- P3F-042 Review a fraud score

Discovered capabilities with a review placement on this submodule:

- DCAP-000278 Score card authorization fraud risk (PR-0224, CAT-034, PARTIALLY VERIFIED, overview_only; source placement P3M-008; review placement P3S-027)

Capabilities retained at P3M-008 because the source taxonomy does not assign a submodule:

- None.

#### P3M-009 Finance, planning, and expense

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-028 Accounting records

Proposed features:

- P3F-043 Create an invoice

Discovered capabilities with a review placement on this submodule:

- DCAP-000232 Create and send an invoice (PR-0129, CAT-029, PARTIALLY VERIFIED, partial_sequence_documented; source placement P3M-009; review placement P3S-028)

##### P3S-029 Budget and forecast

Proposed features:

- P3F-044 Create a budget

Discovered capabilities with a review placement on this submodule:

- DCAP-000256 Create a budget with the Planning Wizard (PR-0157, CAT-030, VERIFIED, operational_sequence_documented; source placement P3M-009; review placement P3S-029)
- DCAP-000257 Hotel budget and rolling forecast (PR-0240, CAT-030, PARTIALLY VERIFIED, overview_only; source placement P3M-009; review placement P3S-029)

##### P3S-030 Expense reports

Proposed features:

- P3F-045 Submit an expense report

Discovered capabilities with a review placement on this submodule:

- DCAP-000261 Create and submit an expense report (PR-0158, CAT-045, VERIFIED, operational_sequence_documented; source placement P3M-009; review placement P3S-030)

Capabilities retained at P3M-009 because the source taxonomy does not assign a submodule:

- DCAP-000015 Operational reports (PR-0001, CAT-033, VERIFIED, operational_sequence_documented; source placement P3M-009; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000209 Create a legal entity (PR-0152, CAT-037, VERIFIED, operational_sequence_documented; source placement P3M-009; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000210 Define organization types and hierarchies (PR-0152, CAT-037, VERIFIED, overview_only; source placement P3M-009; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000211 Create or edit a company (PR-0139, CAT-037, VERIFIED, operational_sequence_documented; source placement P3M-009; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000212 Share or restrict a record by company (PR-0139, CAT-037, VERIFIED, partial_sequence_documented; source placement P3M-009; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000213 Configure inter-company transactions (PR-0139, CAT-037, VERIFIED, partial_sequence_documented; source placement P3M-009; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000258 Import accounting actuals (PR-0086, CAT-033, VERIFIED, operational_sequence_documented; source placement P3M-009; review placement module level; submodule not assigned in the source taxonomy)

#### P3M-010 Procurement and inventory

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-031 Purchasing and stock

Proposed features:

- P3F-046 Create a requisition

Discovered capabilities with a review placement on this submodule:

- DCAP-000233 Create a storeroom location (PR-0229, CAT-031, VERIFIED, operational_sequence_documented; source placement P3M-010; review placement P3S-031)
- DCAP-000234 Create and submit a storeroom requisition (PR-0229, CAT-031, VERIFIED, operational_sequence_documented; source placement P3M-010; review placement P3S-031)
- DCAP-000235 Manage inventory and procurement (PR-0016, CAT-047, PARTIALLY VERIFIED, overview_only; source placement P3M-010; review placement P3S-031)
- DCAP-000239 Create a requisition (PR-0016, CAT-047, VERIFIED, operational_sequence_documented; source placement P3M-010; review placement P3S-031)
- DCAP-000240 Create and post a purchase order (PR-0016, CAT-047, VERIFIED, operational_sequence_documented; source placement P3M-010; review placement P3S-031)
- DCAP-000241 Create a site (PR-0016, CAT-047, VERIFIED, operational_sequence_documented; source placement P3M-010; review placement P3S-031)
- DCAP-000242 Approve a procurement document (PR-0016, CAT-047, VERIFIED, operational_sequence_documented; source placement P3M-010; review placement P3S-031)

Capabilities retained at P3M-010 because the source taxonomy does not assign a submodule:

- None.

### P3D-06 People

#### P3M-011 Workforce

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-032 Time and schedule

Proposed features:

- P3F-047 Publish a schedule
- P3F-048 Approve time

Discovered capabilities with a review placement on this submodule:

- DCAP-000027 Time clocks (PR-0227, CAT-042, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000028 POS time clock integration (PR-0227, CAT-042, VERIFIED, procedure_not_retrieved; source placement P3M-011; review placement P3S-032)
- DCAP-000029 GPS snapshots and geofencing (PR-0227, CAT-042, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000030 Schedule shifts (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000031 Time off on the schedule (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000032 Labor forecast bar (PR-0227, CAT-041, VERIFIED, partial_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000033 Schedule Builder draft (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000034 Multi-location payroll (PR-0227, CAT-040, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000065 Employee time-off request (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000066 Time-off approval (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000067 Time-off balances and policies (PR-0227, CAT-041, VERIFIED, partial_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000068 Time card review (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000069 Recommended weekly schedule (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000142 Shift task lists (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000143 Run payroll from timecards (PR-0227, CAT-040, VERIFIED, partial_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000144 Off-cycle payroll (PR-0227, CAT-040, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000145 Team announcements (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000146 Job posting and hiring intake (PR-0227, CAT-041, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000214 Configure an approval process (PR-0136, CAT-039, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000215 Create a workflow automation (PR-0136, CAT-039, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000216 Clock in on the web app (PR-0138, CAT-042, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000217 Approve a pay period timesheet (PR-0138, CAT-042, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000218 Start a regular payroll (PR-0128, CAT-040, PARTIALLY VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000219 Schedule and publish shifts (PR-0090, CAT-032, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000220 Approve a timesheet (PR-0090, CAT-032, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement P3S-032)
- DCAP-000221 Customize location settings (PR-0090, CAT-032, VERIFIED, partial_sequence_documented; source placement P3M-011; review placement P3S-032)

Capabilities retained at P3M-011 because the source taxonomy does not assign a submodule:

- DCAP-000245 Enable organization structure (PR-0136, CAT-039, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000246 Add a separate organization (PR-0136, CAT-039, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement module level; submodule not assigned in the source taxonomy)
- DCAP-000248 Add another business (PR-0090, CAT-032, VERIFIED, operational_sequence_documented; source placement P3M-011; review placement module level; submodule not assigned in the source taxonomy)

#### P3M-012 Learning and standards

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-033 Training assignment

Proposed features:

- P3F-049 Assign training

Discovered capabilities with a review placement on this submodule:

- DCAP-000281 Assign hospitality training (PR-0243, CAT-050, PARTIALLY VERIFIED, overview_only; source placement P3M-012; review placement P3S-033)

Capabilities retained at P3M-012 because the source taxonomy does not assign a submodule:

- None.

### P3D-07 Assets and responsible operations

#### P3M-014 Facilities, energy, and sustainability

Business module. Standalone commercial potential is assessed separately in the standalone candidate catalog.

##### P3S-037 Energy control

Proposed features:

- P3F-053 Set occupancy energy rules

Discovered capabilities with a review placement on this submodule:

- DCAP-000288 Control guestroom energy use (PR-0223, CAT-025, PARTIALLY VERIFIED, overview_only; source placement P3M-014; review placement P3S-037)

##### P3S-038 Sustainability records

Proposed features:

- P3F-054 Record sustainability data

Discovered capabilities with a review placement on this submodule:

- DCAP-000289 Collect hotel sustainability data (PR-0238, CAT-026, PARTIALLY VERIFIED, overview_only; source placement P3M-014; review placement P3S-038)

##### P3S-039 Parking access

Proposed features:

- P3F-055 Control parking access

Discovered capabilities with a review placement on this submodule:

- DCAP-000287 Control parking access and payment (PR-0217, CAT-024, PARTIALLY VERIFIED, overview_only; source placement P3M-014; review placement P3S-039)

Capabilities retained at P3M-014 because the source taxonomy does not assign a submodule:

- None.

### P3D-08 Shared platform

Shared platform services are listed in the shared-service section. They are not business modules.

## Shared platform services

These services support more than one business module. They are not listed as standalone products.

### P3S-045 Organization structure

Proposed features:

- P3F-061 Define a business unit

Discovered capabilities placed on this shared service in the source traceability matrix:

- None in the source traceability matrix. Related evidence is described in the shared-service catalog.

### P3S-046 Workflow definition

Proposed features:

- P3F-062 Create a workflow
- P3F-063 Run a workflow

Discovered capabilities placed on this shared service in the source traceability matrix:

- DCAP-000035 Tasks (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000036 Subtasks (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000037 Task views (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000038 Automations (PR-0228, CAT-043, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000039 Custom Fields (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000040 Recurring tasks (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000041 Task sharing (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000042 Integration automations (PR-0228, CAT-043, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000070 Custom task types (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000071 Multiple assignees (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000072 Task dependencies (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000073 Task checklists (PR-0228, CAT-044, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000074 Task attachments (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000075 Assigned comments (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000076 Task followers (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000077 Task templates (PR-0228, CAT-044, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000078 Spreadsheet task import (PR-0228, CAT-044, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000079 Custom field location scope (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000080 Custom fields by task type (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000081 Custom field types (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000082 Custom field permissions (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000083 Custom field plan limits (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000147 Docs and wikis (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000148 Dashboards (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000149 Time tracking (PR-0228, CAT-044, VERIFIED, overview_only; source placement P3S-046; review placement P3S-046)
- DCAP-000150 Chat channels and direct messages (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000151 Mobile task and communication access (PR-0228, CAT-044, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000201 Run a workflow (PR-0149, CAT-043, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000202 Create an approval task (PR-0149, CAT-043, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000203 Configure conditional logic (PR-0149, CAT-043, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000204 Switch organizations (PR-0149, CAT-043, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000205 Create a workflow transition (PR-0143, CAT-044, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000206 Configure a workflow scheme (PR-0143, CAT-044, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000207 Create a workspace (PR-0126, CAT-044, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000208 Create a custom automation (PR-0126, CAT-044, VERIFIED, operational_sequence_documented; source placement P3S-046; review placement P3S-046)
- DCAP-000263 Enable workflow version control (PR-0149, CAT-043, VERIFIED, partial_sequence_documented; source placement P3S-046; review placement P3S-046)

### P3S-047 Approvals and escalation

Proposed features:

- P3F-064 Submit for approval
- P3F-065 Escalate overdue work

Discovered capabilities placed on this shared service in the source traceability matrix:

- None in the source traceability matrix. Related evidence is described in the shared-service catalog.

### P3S-048 Roles and permissions

Proposed features:

- P3F-066 Assign a scoped role

Discovered capabilities placed on this shared service in the source traceability matrix:

- DCAP-000236 Assign an application to a user (PR-0220, CAT-048, VERIFIED, operational_sequence_documented; source placement P3S-048; review placement P3S-048)
- DCAP-000249 Create a realm (PR-0220, CAT-048, VERIFIED, operational_sequence_documented; source placement P3S-048; review placement P3S-048)

### P3S-049 Notifications

Proposed features:

- P3F-067 Send a task notification

Discovered capabilities placed on this shared service in the source traceability matrix:

- None in the source traceability matrix. Related evidence is described in the shared-service catalog.

### P3S-050 Audit and version history

Proposed features:

- P3F-068 Review version history

Discovered capabilities placed on this shared service in the source traceability matrix:

- None in the source traceability matrix. Related evidence is described in the shared-service catalog.

### P3S-051 Integration gateway

Proposed features:

- P3F-069 Call a connected system

Discovered capabilities placed on this shared service in the source traceability matrix:

- DCAP-000014 OPERA Cloud Exchange interfaces (PR-0001, CAT-036, VERIFIED, partial_sequence_documented; source placement P3S-051; review placement P3S-051)
- DCAP-000128 Data exports (PR-0001, CAT-036, VERIFIED, operational_sequence_documented; source placement P3S-051; review placement P3S-051)
- DCAP-000129 Scheduled exports (PR-0001, CAT-036, VERIFIED, operational_sequence_documented; source placement P3S-051; review placement P3S-051)
- DCAP-000132 Async API queue monitoring (PR-0001, CAT-036, VERIFIED, operational_sequence_documented; source placement P3S-051; review placement P3S-051)
- DCAP-000238 Create an integration process (PR-0242, CAT-049, VERIFIED, operational_sequence_documented; source placement P3S-051; review placement P3S-051)
- DCAP-000259 Call hospitality APIs (PR-0008, CAT-036, VERIFIED, partial_sequence_documented; source placement P3S-051; review placement P3S-051)

### P3S-052 Reporting

Proposed features:

- P3F-070 Produce a consolidated report

Discovered capabilities placed on this shared service in the source traceability matrix:

- None in the source traceability matrix. Related evidence is described in the shared-service catalog.

### P3S-012 Customer profiles

Customer profiles remain a guest-relationship submodule. The shared-service catalog also lists P3S-012 because other modules depend on shared or isolated customer master data. MBD-005 remains open.

### P3V-001 Payment service

The shared-service catalog records payment authorization and recording as a provisional service dependency. P3V-001 is not a module or feature identifier. Whether payment is only a shared service remains P3Q-003.

## Proposed innovations

These proposed features are stakeholder-requested. They are not approved workzenX behavior.

- P3F-071 Allow one employee to hold different roles in different businesses inside one tenant. MBD-004.
- P3F-072 Activate modules per business without creating a separate tenant. MBD-009.
- P3F-073 Keep business data isolated while permitting authorized consolidated reporting. MBD-005 and MBD-008.

## Standalone product candidates

These candidates are commercial review options. They are not approved products. Shared platform services are excluded.

| Candidate | Functional basis | Assessment recorded in the source catalog |
| --- | --- | --- |
| P3P-001 Property operations | P3M-001 | Candidate complete solution for lodging. Packaging not approved. |
| P3P-002 Channel management | P3S-005 | Candidate standalone or add-on. Depends on an inventory source. |
| P3P-003 Direct booking | P3S-006 | Candidate add-on to property operations. Website boundary unresolved. |
| P3P-004 Revenue management | P3M-003 | Candidate standalone for lodging revenue teams. |
| P3P-005 Hospitality CRM | P3M-004 | Candidate standalone. Overlaps horizontal CRM. |
| P3P-006 Service operations | P3M-005 | Candidate standalone for hotel operations. |
| P3P-007 Maintenance CMMS | P3S-017 | Candidate standalone for facilities. Overlaps hotel work orders. |
| P3P-008 Restaurant POS | P3S-020 | Candidate standalone for outlets. |
| P3P-009 Spa operations | P3S-021 | Candidate specialist product. Procedure evidence missing. |
| P3P-010 Golf operations | P3S-022 | Candidate specialist product. Procedure evidence missing. |
| P3P-011 Sales and events | P3M-007 | Candidate standalone. Dated procedure evidence. |
| P3P-012 Expense management | P3S-030 | Candidate horizontal product. |
| P3P-013 Workforce scheduling | P3M-011 | Candidate horizontal product. Payroll may remain separate. |
| P3P-014 Learning | P3M-012 | Candidate, low confidence. Overview evidence only. |
| P3P-015 Payments | P3M-008 | Independent commercialization is not supported by current evidence. |
| P3P-016 Casino integration | P3S-044 | Not supported as a workzenX standalone candidate on current evidence. |
| P3P-017 Guest technology | P3M-013 | Candidate specialist set, not one approved product. |
| P3P-018 Sustainability | P3S-038 | Candidate specialist product, low confidence. |

## Industry-specific solution bundles

A bundle groups functions for an operator type. It does not change the hierarchy above.

| Bundle | Intended operator | Included functional areas |
| --- | --- | --- |
| P3B-001 Hotel operations | Hotel or hotel group | Property operations, distribution, revenue, housekeeping, guest folio, payments |
| P3B-002 Hotel commercial | Hotel commercial team | Revenue, market intelligence, parity, content, website, metasearch, ancillary offers |
| P3B-003 Hotel guest experience | Front office and guest services | Profiles, loyalty, reputation, concierge, messaging, digital access |
| P3B-004 Resort outlets | Resort with restaurants, spa, and golf | POS, spa, golf, events, payments, inventory |
| P3B-005 Hotel finance and supply | Hotel finance and purchasing | Accounting, budget, expenses, procurement, BI |
| P3B-006 Multi-business operator | Tenant operating more than one business type | Shared platform plus business-specific modules |
| P3B-007 Horizontal operations | Non-hospitality business in the same tenant | CRM, workflow, workforce, expenses, CMMS, reporting |
| P3B-008 Specialist hospitality | Club, casino hotel, or parking operation | Membership, golf, casino integration, parking |

## Evidence limits carried into this overview

- Phase 2 competitor research is not complete.
- Overview-only capabilities remain overview-only.
- CAT-056 has no discovered capability because the OASIS page returned HTTP 403. P3S-044 remains an evidence gap.
- MBD-001 through MBD-010 remain open.
- Capability existence and workflow completeness remain separate fields.

## Stop

This overview is part of the sponsor review package. Canonical identifiers are not finalized. The taxonomy is unchanged. Phase 4 has not started.
