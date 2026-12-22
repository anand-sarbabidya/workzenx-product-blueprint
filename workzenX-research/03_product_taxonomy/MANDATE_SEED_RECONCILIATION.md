# Original mandate seed-to-taxonomy reconciliation

Date: 2026-12-22
Status: Revised provisional reconciliation. Seed names remain discovery seeds.

Every item in section 8 of the original research mandate is classified. No seed item was dropped through consolidation.

Every seed is a stakeholder-requested mandate item. Evidence status records whether competitor research currently supports the function.

The machine-readable matrix is [datasets/mandate_seed_reconciliation.csv](datasets/mandate_seed_reconciliation.csv).

| Seed | Name | Classification | Owner | Evidence status | Justification |
| --- | --- | --- | --- | --- | --- |
| FSEED-001 | Property Management System | Commercial bundle | R3B-001 | stakeholder-requested; evidence-supported function | PMS is a lodging operating suite spanning reservation, room, front desk, and folio modules. |
| FSEED-002 | Room Management | Module | R3M-002 | stakeholder-requested; evidence-supported function | Room inventory, status, allocation, and availability are a distinct functional module. |
| FSEED-003 | Reservation Management | Module | R3M-003 | stakeholder-requested; evidence-supported function | Reservation create, change, and cancel are a distinct functional module. |
| FSEED-004 | Front Desk Management | Module | R3M-004 | stakeholder-requested; evidence-supported function | Front desk operations are functionally distinct and commercially dependent on the stay record. |
| FSEED-005 | Guest Profile Management | Submodule | R3S-020 | stakeholder-requested; evidence-supported function | Customer profiles are owned by CRM, with hospitality profile extensions. |
| FSEED-006 | Check-In and Check-Out | Submodule | R3S-008 | stakeholder-requested; evidence-supported function | Arrival and departure are front-desk processes. |
| FSEED-007 | Room Allocation | Submodule | R3S-003 | stakeholder-requested; evidence-supported function | Room assignment is part of room management. |
| FSEED-008 | Room Availability Management | Submodule | R3S-004 | stakeholder-requested; evidence-supported function | Availability and restrictions are part of room management. |
| FSEED-009 | Rate and Package Management | Submodule | R3S-007 | stakeholder-requested; evidence-supported function | Rate plans are reservation configuration. |
| FSEED-010 | Group Reservation Management | Submodule | R3S-006 | stakeholder-requested; evidence-supported function | Blocks and groups are reservation functions. |
| FSEED-011 | Corporate Booking Management | Capability or feature | R3F-0001 | stakeholder-requested; partially evidenced | Corporate and company profiles are evidenced in PMS profile management. A separate corporate-booking product is not established. |
| FSEED-012 | Night Audit | Submodule | R3S-009 | stakeholder-requested; partially evidenced | Business-date close is a front-desk control, not a standalone product. |
| FSEED-013 | Guest Folio Management | Module | R3M-005 | stakeholder-requested; evidence-supported function | Folio posting and settlement are a distinct finance-facing stay function. |
| FSEED-014 | Billing and Invoicing | Submodule | R3S-011 | stakeholder-requested; evidence-supported function | Folio invoices are owned by guest folio; accounting invoices are cross-referenced. |
| FSEED-015 | Channel Management | Module | R3M-007 | stakeholder-requested; evidence-supported function | Channel inventory publication is a distinct distribution module. |
| FSEED-016 | Direct Booking Engine | Module | R3M-008 | stakeholder-requested; evidence-supported function | Direct booking is a distinct commercial candidate. |
| FSEED-017 | Central Reservation System | Module | R3M-009 | stakeholder-requested; evidence-supported function | Central reservations are distinct from property reservations. |
| FSEED-018 | Revenue and Yield Management | Module | R3M-010 | stakeholder-requested; evidence-supported function | Pricing control and upload are a distinct revenue module. |
| FSEED-019 | Housekeeping Management | Module | R3M-006 | stakeholder-requested; evidence-supported function | Housekeeping is a distinct operating module. |
| FSEED-020 | Laundry and Linen Management | Deferred or unresolved item | R3M-006 | stakeholder-requested; unevidenced or unresolved | No discovered capability specifically documents laundry or linen control. The seed is retained under housekeeping pending evidence. |
| FSEED-021 | Task Management | Module | R3M-023 | stakeholder-requested; evidence-supported function | User-facing task management is distinct from workflow runtime and from hotel service requests. |
| FSEED-022 | Work Order Management | Submodule | R3S-040 | stakeholder-requested; evidence-supported function | Work orders are owned by maintenance and CMMS. |
| FSEED-023 | Maintenance Management | Module | R3M-027 | stakeholder-requested; evidence-supported function | Maintenance and CMMS are a distinct module. |
| FSEED-024 | Asset Management | Module | R3M-028 | stakeholder-requested; partially evidenced | Asset registration is separated from work-order execution. Evidence is still limited. |
| FSEED-025 | Facility Management | Module | R3M-027 | stakeholder-requested; partially evidenced | Facility work is represented through maintenance management. A separate facility product is not established. |
| FSEED-026 | Engineering Management | Module | R3M-027 | stakeholder-requested; evidence-supported function | Hotel engineering work is represented through maintenance and CMMS. |
| FSEED-027 | Inspection and Quality Management | Submodule | R3S-013 | stakeholder-requested; evidence-supported function | Housekeeping inspection and checklists are the evidenced quality function. |
| FSEED-028 | Lost and Found Management | Capability or feature | R3F-0074 | stakeholder-requested; evidence-supported function | Track It records lost items and related requests. |
| FSEED-029 | Incident Management | Capability or feature | R3F-0071 | stakeholder-requested; evidence-supported function | Service requests track incidents, complaints, or general requests. |
| FSEED-030 | Security Management | Capability or feature | R3F-0139 | stakeholder-requested; partially evidenced | Staff safety alert is the evidenced security function. Broader security management remains limited. |
| FSEED-031 | Shift Handover | Submodule | R3S-039 | stakeholder-requested; evidence-supported function | Log It records department handover entries. |
| FSEED-032 | Internal Communication | Capability or feature | R3F-0049 | stakeholder-requested; partially evidenced | Team chat is evidenced. It is not treated as a separate product. |
| FSEED-033 | Guest Request Management | Module | R3M-026 | stakeholder-requested; evidence-supported function | Hotel guest and internal requests are distinct from general task management. |
| FSEED-034 | Complaint Management | Capability or feature | R3F-0071 | stakeholder-requested; evidence-supported function | Complaints are recorded within service requests. |
| FSEED-035 | Concierge Management | Submodule | R3S-023 | stakeholder-requested; partially evidenced | Concierge itinerary evidence is overview-only. |
| FSEED-036 | Transportation Management | Deferred or unresolved item | R3M-015 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents transportation dispatch. The seed is retained with guest services pending evidence. |
| FSEED-037 | Parking and Valet Management | Module | R3M-044 | stakeholder-requested; evidence-supported function | Parking evidence exists. Valet is named in Track It and remains only partly evidenced. |
| FSEED-038 | Human Resource Management | Module | R3M-029 | stakeholder-requested; evidence-supported function | HR and employee management are a distinct module. |
| FSEED-039 | Employee Management | Submodule | R3S-043 | stakeholder-requested; evidence-supported function | Employee records and organization membership are owned inside HR. A separate employee-management product is assessed as a dependent component. |
| FSEED-040 | Recruitment and Applicant Tracking | Module | R3M-030 | stakeholder-requested; partially evidenced | Job posting evidence exists. Full applicant tracking is not fully evidenced. |
| FSEED-041 | Employee Onboarding and Offboarding | Deferred or unresolved item | R3M-029 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents onboarding or offboarding. The seed remains under HR pending evidence. |
| FSEED-042 | Attendance Management | Module | R3M-031 | stakeholder-requested; evidence-supported function | Clock events are a distinct attendance module. |
| FSEED-043 | Time and Timesheet Management | Submodule | R3S-047 | stakeholder-requested; evidence-supported function | Time-card review and timesheet approval are attendance functions. |
| FSEED-044 | Shift and Roster Management | Module | R3M-033 | stakeholder-requested; evidence-supported function | Scheduling is separated from attendance and leave. |
| FSEED-045 | Leave Management | Module | R3M-032 | stakeholder-requested; evidence-supported function | Leave request, approval, and balances are a distinct module. |
| FSEED-046 | Overtime Management | Deferred or unresolved item | R3M-031 | stakeholder-requested; unevidenced or unresolved | No discovered capability specifically documents overtime rules. The seed remains under attendance pending evidence. |
| FSEED-047 | Payroll Management | Module | R3M-034 | stakeholder-requested; evidence-supported function | Payroll is a distinct module. |
| FSEED-048 | Compensation and Benefits | Deferred or unresolved item | R3M-034 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents benefits administration. The seed remains under payroll pending evidence. |
| FSEED-049 | Performance Management | Deferred or unresolved item | R3M-029 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents performance reviews. The seed remains under HR pending evidence. |
| FSEED-050 | Training and Learning Management | Module | R3M-035 | stakeholder-requested; partially evidenced | Training assignment evidence is overview-only. |
| FSEED-051 | Workforce Planning | Submodule | R3S-051 | stakeholder-requested; evidence-supported function | Labor forecast is the evidenced planning function. |
| FSEED-052 | Labor Cost Management | Submodule | R3S-051 | stakeholder-requested; evidence-supported function | Labor forecast includes wages and labor percentage. |
| FSEED-053 | Employee Self-Service | Submodule | R3S-044 | stakeholder-requested; partially evidenced | Employee time-off request and announcements are self-service evidence. A full self-service suite is not established. |
| FSEED-054 | Manager Self-Service | Submodule | R3S-049 | stakeholder-requested; partially evidenced | Manager approval of leave and time is evidenced. A full manager suite is not established. |
| FSEED-055 | Employee Engagement | Capability or feature | R3F-0084 | stakeholder-requested; evidence-supported function | Team announcements are the evidenced engagement function. |
| FSEED-056 | Financial Accounting | Module | R3M-036 | stakeholder-requested; partially evidenced | Accounting is a distinct module. Full ledger depth is not yet evidenced. |
| FSEED-057 | Accounts Payable | Deferred or unresolved item | R3M-036 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents accounts payable. The seed remains under accounting pending evidence. |
| FSEED-058 | Accounts Receivable | Submodule | R3S-055 | stakeholder-requested; evidence-supported function | OPERA accounts receivable evidence exists. |
| FSEED-059 | General Ledger | Submodule | R3S-056 | stakeholder-requested; partially evidenced | Accounting-actuals import is the evidenced ledger feed. Full general-ledger operation is not evidenced. |
| FSEED-060 | Cash and Bank Management | Deferred or unresolved item | R3M-036 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents cash and bank management. The seed remains under accounting. |
| FSEED-061 | Budget Management | Module | R3M-038 | stakeholder-requested; evidence-supported function | Budget and forecast evidence exists. |
| FSEED-062 | Expense Management | Module | R3M-037 | stakeholder-requested; evidence-supported function | Expense report submission is evidenced. |
| FSEED-063 | Tax Management | Deferred or unresolved item | R3M-036 | stakeholder-requested; unevidenced or unresolved | Tax engines remain regionally incomplete under open gaps. The seed is retained. |
| FSEED-064 | Payment Management | Module | R3M-039 | stakeholder-requested; evidence-supported function | Business-facing payment management is separated from payment integration services. |
| FSEED-065 | Financial Reporting | Shared platform service | R3V-009 | stakeholder-requested; evidence-supported function | Reporting is a shared service used by finance modules. |
| FSEED-066 | Financial Reconciliation | Deferred or unresolved item | R3M-036 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents reconciliation. The seed remains under accounting. |
| FSEED-067 | Audit Management | Shared platform service | R3V-006 | stakeholder-requested; partially evidenced | Audit history is a shared service. A separate audit-management product is not established. |
| FSEED-068 | Cost Center Management | Deferred or unresolved item | R3M-036 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents cost centers. The seed remains under accounting. |
| FSEED-069 | Fixed Asset Accounting | Deferred or unresolved item | R3M-028 | stakeholder-requested; unevidenced or unresolved | Asset registration is operational. Fixed-asset accounting is not evidenced. |
| FSEED-070 | Inventory Management | Module | R3M-042 | stakeholder-requested; evidence-supported function | Inventory and warehouse are a distinct module. |
| FSEED-071 | Stock and Warehouse Management | Module | R3M-042 | stakeholder-requested; evidence-supported function | Storeroom and site evidence supports the inventory module. |
| FSEED-072 | Procurement Management | Module | R3M-041 | stakeholder-requested; evidence-supported function | Procurement is separated from inventory. |
| FSEED-073 | Purchase Requisition Management | Submodule | R3S-062 | stakeholder-requested; evidence-supported function | Requisition evidence exists. |
| FSEED-074 | Purchase Order Management | Submodule | R3S-062 | stakeholder-requested; evidence-supported function | Purchase-order evidence exists. |
| FSEED-075 | Supplier and Vendor Management | Deferred or unresolved item | R3M-041 | stakeholder-requested; unevidenced or unresolved | No discovered capability specifically documents supplier master management. |
| FSEED-076 | Goods Receiving | Deferred or unresolved item | R3M-041 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents goods receipt. |
| FSEED-077 | Stock Transfer | Deferred or unresolved item | R3M-042 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents stock transfer. |
| FSEED-078 | Stock Consumption | Deferred or unresolved item | R3M-042 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents stock consumption. |
| FSEED-079 | Stock Reconciliation | Deferred or unresolved item | R3M-042 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents stock reconciliation. |
| FSEED-080 | Contract Management | Deferred or unresolved item | R3M-022 | stakeholder-requested; unevidenced or unresolved | Event evidence mentions contracts only indirectly. Contract management is not separately evidenced. |
| FSEED-081 | Demand Forecasting | Module | R3M-038 | stakeholder-requested; partially evidenced | Hotel rolling forecast evidence exists. Inventory demand forecasting is not separately evidenced. |
| FSEED-082 | Waste Management | Deferred or unresolved item | R3M-042 | stakeholder-requested; unevidenced or unresolved | Spoilage approval is mentioned in Eatec approval scope. Waste management is not separately evidenced. |
| FSEED-083 | Restaurant Management | Module | R3M-017 | stakeholder-requested; evidence-supported function | Restaurant management is retained as a module. Current evidence is stronger for POS than for full restaurant operations. |
| FSEED-084 | Point of Sale | Module | R3M-018 | stakeholder-requested; evidence-supported function | POS payment and menu evidence exists. |
| FSEED-085 | Kitchen Management | Deferred or unresolved item | R3M-017 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents kitchen display or kitchen workflow. |
| FSEED-086 | Menu Management | Submodule | R3S-026 | stakeholder-requested; evidence-supported function | Toast menu-item evidence exists. |
| FSEED-087 | Recipe Management | Deferred or unresolved item | R3M-017 | stakeholder-requested; unevidenced or unresolved | Eatec overview mentions recipe costing. No recipe procedure was examined. |
| FSEED-088 | Food Cost Management | Deferred or unresolved item | R3M-017 | stakeholder-requested; unevidenced or unresolved | Food-cost procedure evidence was not examined. |
| FSEED-089 | Table Reservation | Module | R3M-019 | stakeholder-requested; evidence-supported function | Dining reservation evidence exists and is distinct from lodging reservations. |
| FSEED-090 | Room Service | Deferred or unresolved item | R3M-017 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents room service. |
| FSEED-091 | Minibar Management | Deferred or unresolved item | R3M-002 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents minibar posting. |
| FSEED-092 | Banquet Management | Submodule | R3S-030 | stakeholder-requested; partially evidenced | Event booking is the closest evidenced function. Banquet-specific procedure is limited. |
| FSEED-093 | Event Management | Module | R3M-022 | stakeholder-requested; evidence-supported function | Event creation evidence exists. |
| FSEED-094 | Conference Management | Module | R3M-022 | stakeholder-requested; partially evidenced | Conference management is represented through sales and events. Dedicated conference evidence is limited. |
| FSEED-095 | Catering Management | Deferred or unresolved item | R3M-022 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents catering production. |
| FSEED-096 | Spa and Wellness Management | Module | R3M-020 | stakeholder-requested; partially evidenced | Spa scheduling evidence is overview-only. |
| FSEED-097 | Gym and Recreation Management | Module | R3M-021 | stakeholder-requested; partially evidenced | Golf evidence exists. Broader gym management is not separately evidenced. |
| FSEED-098 | Membership Management | Module | R3M-043 | stakeholder-requested; partially evidenced | Club membership evidence is overview-only. |
| FSEED-099 | Retail Management | Deferred or unresolved item | R3M-018 | stakeholder-requested; unevidenced or unresolved | Golf and POS overviews mention retail sales. Retail management is not separately evidenced. |
| FSEED-100 | Customer Relationship Management | Module | R3M-013 | stakeholder-requested; evidence-supported function | CRM is a common module with hospitality extensions. |
| FSEED-101 | Sales Management | Submodule | R3S-021 | stakeholder-requested; evidence-supported function | Pipelines are the evidenced sales function. |
| FSEED-102 | Marketing Automation | Submodule | R3S-021 | stakeholder-requested; partially evidenced | Campaign automation is not procedurally evidenced. The seed is retained under CRM. |
| FSEED-103 | Loyalty and Rewards | Module | R3M-014 | stakeholder-requested; partially evidenced | Loyalty evidence exists; configuration procedure was not retrieved. |
| FSEED-104 | Guest Communication | Module | R3M-015 | stakeholder-requested; evidence-supported function | Guest messaging evidence exists. |
| FSEED-105 | Guest Feedback | Module | R3M-016 | stakeholder-requested; partially evidenced | Feedback evidence is overview-only. |
| FSEED-106 | Reputation Management | Module | R3M-016 | stakeholder-requested; evidence-supported function | Reputation is owned with guest feedback. |
| FSEED-107 | Digital Concierge | Submodule | R3S-023 | stakeholder-requested; partially evidenced | Digital itinerary evidence is overview-only. |
| FSEED-108 | Guest Portal | Deferred or unresolved item | R3M-015 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents a guest portal as a distinct product. |
| FSEED-109 | Self-Service Kiosk | Deferred or unresolved item | R3M-004 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents a self-service kiosk. |
| FSEED-110 | Upselling and Cross-Selling | Capability or feature | R3F-0131 | stakeholder-requested; partially evidenced | Ancillary offer evidence is overview-only. |
| FSEED-111 | Campaign Management | Submodule | R3S-021 | stakeholder-requested; partially evidenced | Campaign management remains under CRM. Procedure evidence is limited. |
| FSEED-112 | Guest Personalization | Deferred or unresolved item | R3M-013 | stakeholder-requested; unevidenced or unresolved | Profile preferences are evidenced. Personalization rules are not separately evidenced. |
| FSEED-113 | Corporate Account Management | Submodule | R3S-020 | stakeholder-requested; evidence-supported function | Sales-account profiles are evidenced in PMS profile management. |
| FSEED-114 | Travel Agent Management | Deferred or unresolved item | R3M-013 | stakeholder-requested; unevidenced or unresolved | No discovered capability specifically documents travel-agent management. |
| FSEED-115 | Multi-Property Management | Shared platform service | R3V-003 | stakeholder-requested; evidence-supported function | Multi-property structure is an organization concern. MBD-003 remains proposed. |
| FSEED-116 | Franchise Management | Deferred or unresolved item | R3V-003 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents franchise management. |
| FSEED-117 | Organization Management | Shared platform service | R3V-003 | stakeholder-requested; evidence-supported function | Organization structure is a shared service. |
| FSEED-118 | Business Intelligence | Module | R3M-040 | stakeholder-requested; partially evidenced | Operational reporting and actuals import are evidenced. Full BI product depth is limited. |
| FSEED-119 | Reporting and Analytics | Shared platform service | R3V-009 | stakeholder-requested; evidence-supported function | Reporting is shared across modules. |
| FSEED-120 | Executive Dashboard | Capability or feature | R3F-0086 | stakeholder-requested; partially evidenced | Dashboard evidence exists in project tools. An executive hospitality dashboard is not separately evidenced. |
| FSEED-121 | Document Management | Capability or feature | R3F-0086 | stakeholder-requested; evidence-supported function | Project documents are evidenced. Enterprise document management is not. |
| FSEED-122 | Knowledge Management | Capability or feature | R3F-0086 | stakeholder-requested; evidence-supported function | Docs and wikis are evidenced in project tools. |
| FSEED-123 | Standard Operating Procedure Management | Module | R3M-025 | stakeholder-requested; evidence-supported function | Configurable workflow management is the closest evidenced home for operating procedures. |
| FSEED-124 | Workflow and Approval Management | Module | R3M-025 | stakeholder-requested; evidence-supported function | Workflow design and approval are a business module, distinct from the shared runtime. |
| FSEED-125 | Risk Management | Capability or feature | R3F-0138 | stakeholder-requested; partially evidenced | Payment fraud scoring is the evidenced risk function. Enterprise risk management is not evidenced. |
| FSEED-126 | Compliance Management | Deferred or unresolved item | R3V-006 | stakeholder-requested; unevidenced or unresolved | Compliance claims remain blocked by open specialist gaps. The seed is retained. |
| FSEED-127 | Sustainability and Energy Management | Module | R3M-046 | stakeholder-requested; partially evidenced | Energy and sustainability evidence is overview-only. |
| FSEED-128 | Project Management | Module | R3M-024 | stakeholder-requested; evidence-supported function | Project management is separated from task management and workflow services. |
| FSEED-129 | AI-Assisted Operations and Automation | Capability or feature | R3F-0028 | stakeholder-requested; partially evidenced | Draft scheduling and automation evidence exists. A general AI product is not established. |
| FSEED-130 | Authentication | Shared platform service | R3V-001 | stakeholder-requested; evidence-supported function | Authentication is a shared service. |
| FSEED-131 | Identity Management | Shared platform service | R3V-001 | stakeholder-requested; evidence-supported function | Identity is a shared service. |
| FSEED-132 | User Management | Shared platform service | R3V-001 | stakeholder-requested; evidence-supported function | User administration is a shared service. |
| FSEED-133 | Role-Based Access Control | Shared platform service | R3V-002 | stakeholder-requested; evidence-supported function | Roles are a shared service. |
| FSEED-134 | Permission Management | Shared platform service | R3V-002 | stakeholder-requested; evidence-supported function | Permissions are a shared service. |
| FSEED-135 | Tenant Management | Shared platform service | R3V-003 | stakeholder-requested; evidence-supported function | Tenant management is a shared service. MBD-001 is a proposed direction only. |
| FSEED-136 | Subscription and Licensing | Deferred or unresolved item | R3V-010 | stakeholder-requested; unevidenced or unresolved | Commercial entitlement is a later packaging decision. No subscription procedure was researched as a product function. |
| FSEED-137 | Module Entitlement Management | Shared platform service | R3V-010 | stakeholder-requested; partially evidenced | Module activation is proposed under MBD-009 and is not approved. |
| FSEED-138 | Organization and Department Management | Shared platform service | R3V-003 | stakeholder-requested; evidence-supported function | Organization and department structure is shared. |
| FSEED-139 | Configuration Management | Shared platform service | R3V-010 | stakeholder-requested; evidence-supported function | Configuration is a shared service. |
| FSEED-140 | Notification Management | Shared platform service | R3V-005 | stakeholder-requested; evidence-supported function | Notifications are a shared service. |
| FSEED-141 | Audit Logging | Shared platform service | R3V-006 | stakeholder-requested; evidence-supported function | Audit logging is a shared service. |
| FSEED-142 | Integration Management | Integration-dependent component | R3V-007 | stakeholder-requested; evidence-supported function | Integration management depends on external systems. |
| FSEED-143 | API Management | Integration-dependent component | R3V-007 | stakeholder-requested; evidence-supported function | API management is integration-dependent. |
| FSEED-144 | Data Import and Export | Shared platform service | R3V-008 | stakeholder-requested; evidence-supported function | Import and export are shared services. |
| FSEED-145 | Master Data Management | Shared platform service | R3V-010 | stakeholder-requested; evidence-supported function | Master data is shared, subject to MBD-005. |
| FSEED-146 | Localization | Shared platform service | R3V-012 | stakeholder-requested; evidence-supported function | Localization is a shared service. |
| FSEED-147 | Multi-Language Support | Shared platform service | R3V-012 | stakeholder-requested; evidence-supported function | Language support is a shared service. |
| FSEED-148 | Multi-Currency Support | Deferred or unresolved item | R3V-012 | stakeholder-requested; unevidenced or unresolved | No discovered capability specifically documents multi-currency operation. |
| FSEED-149 | Data Privacy Management | Deferred or unresolved item | R3V-010 | stakeholder-requested; unevidenced or unresolved | Privacy depth remains an open research gap. |
| FSEED-150 | Data Retention | Deferred or unresolved item | R3V-010 | stakeholder-requested; unevidenced or unresolved | Retention depth remains an open research gap. |
| FSEED-151 | Backup and Recovery | Deferred or unresolved item | R3V-010 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents backup and recovery. |
| FSEED-152 | Offline Synchronization | Deferred or unresolved item | R3V-012 | stakeholder-requested; unevidenced or unresolved | No discovered capability documents offline synchronization. |
| FSEED-153 | Mobile Access | Shared platform service | R3V-012 | stakeholder-requested; evidence-supported function | Mobile access is evidenced as a shared access pattern. |
