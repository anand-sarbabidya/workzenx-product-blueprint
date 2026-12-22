# Business-rule register

Status: Phase 4 draft rules. Rules are distinct from functional requirements.

| Rule | Type | Owner | Evidence | Rule statement |
| --- | --- | --- | --- | --- |
| BR-00001 | configurable_policy | SUB-0081 | VERIFIED | A screen or property control applies only to the business that owns it. Changing that control does not alter another business. |
| BR-00002 | confirmed_constraint | SUB-0073 | VERIFIED | A permission takes effect only through a role assignment. An unassigned permission grants no access. |
| BR-00003 | configurable_policy | SUB-0046 | VERIFIED | A clock-out is accepted only when the same employee has an open clock-in in the same business, unless the business attendance policy allows a missing clock-out to be corrected later. |
| BR-00004 | configurable_policy | SUB-0046 | VERIFIED | When location control is enabled for a business, a clock event that fails the configured location check is refused or flagged according to that business policy. The policy value is configurable and is not a fixed approved distance. |
| BR-00005 | confirmed_constraint | SUB-0032 | VERIFIED | A work item belongs to exactly one business. An update cannot move the work item to another business. |
| BR-00006 | confirmed_constraint | SUB-0032 | VERIFIED | A subtask belongs to its parent work item and to the same business as that parent. |
| BR-00007 | configurable_policy | SUB-0036 | VERIFIED | An automated workflow starts only when its configured trigger occurs and the definition is published and not deactivated. |
| BR-00008 | confirmed_constraint | SUB-0032 | VERIFIED | Custom fields and task types configured for one business are not available in another business unless an explicit share exists. |
| BR-00009 | configurable_policy | SUB-0033 | VERIFIED | Recurring work is created only while the recurrence rule is active and the owning module is active for that business. |
| BR-00010 | confirmed_constraint | SUB-0032 | VERIFIED | A work item may be shared only with a participant who is authorized for the owning business, unless a cross-business grant exists. |
| BR-00011 | confirmed_constraint | SUB-0032 | VERIFIED | An internal team message is visible only to permitted participants in the business context of the related work. |
| BR-00012 | confirmed_constraint | SUB-0047 | VERIFIED | A reviewer may open a time card only for a business included in that reviewer's permission scope. |
| BR-00013 | configurable_policy | SUB-0032 | VERIFIED | An attachment is accepted only when its type and size meet the business configuration. Rejected attachments are not stored as task content. |
| BR-00014 | confirmed_constraint | SUB-0032 | VERIFIED | Following a work item does not grant permission to change it. |
| BR-00015 | confirmed_constraint | SUB-0033 | VERIFIED | A retired task template cannot create a new task. Applying a template copies defaults and does not change the template. |
| BR-00016 | confirmed_constraint | SUB-0032 | VERIFIED | A spreadsheet import writes work items only into the selected business. Rows that fail validation are rejected and reported. |
| BR-00017 | confirmed_constraint | SUB-0073 | VERIFIED | Custom-field configuration is refused unless the actor holds the custom-field configuration permission in that business. |
| BR-00018 | confirmed_constraint | SUB-0081 | VERIFIED | Recalculation runs only after an authorized configuration change. A failed recalculation does not silently replace the previous operational result. |
| BR-00019 | confirmed_constraint | SUB-0032 | VERIFIED | A shift task list may be assigned only to employees covered by that shift in the same business. |
| BR-00020 | confirmed_constraint | SUB-0044 | VERIFIED | A team announcement is delivered only to the configured audience inside the permitted business. |
| BR-00021 | configurable_policy | SUB-0032 | VERIFIED | Time tracked against a work item is recorded in the work item's business and does not by itself approve attendance or payroll. |
| BR-00022 | confirmed_constraint | SUB-0072 | PARTIALLY VERIFIED | Business data remains hidden until sign-in succeeds. A failed sign-in does not reveal whether a business record exists. |
| BR-00023 | confirmed_constraint | SUB-0036 | VERIFIED | A workflow instance runs against the published version that was current when the instance started, unless a recorded migration changes that version. |
| BR-00024 | configurable_policy | SUB-0037 | VERIFIED | When a definition includes an approval step, the instance cannot pass that step until an authorized approver approves or rejects it. |
| BR-00025 | configurable_policy | SUB-0036 | VERIFIED | Conditional routing uses only the conditions stored on the published definition. An unmatched condition follows the definition's configured fallback, or the instance waits if no fallback is configured. |
| BR-00026 | confirmed_constraint | SUB-0074 | VERIFIED | Switching organizational account context ends visibility of the previous account's data for that session. |
| BR-00027 | unresolved_decision | SUB-0074 | VERIFIED | A legal entity may be recorded where the customer uses one. Whether every business must be a legal entity remains unresolved under MBD-002. |
| BR-00028 | configurable_policy | SUB-0044 | VERIFIED | An HR request follows an approval process only when that process is configured for the business and the request type. |
| BR-00029 | confirmed_constraint | SUB-0047 | VERIFIED | A timesheet rejection requires a reason and returns the timesheet to a correctable state. Approval records the approver and time. |
| BR-00030 | confirmed_constraint | SUB-0072 | VERIFIED | An access realm belongs to one tenant. A user outside that tenant cannot use the realm. |
| BR-00031 | confirmed_constraint | SUB-0074 | VERIFIED | Enabling organization structure inside one account does not create a separate customer account for each unit. |
| BR-00032 | confirmed_constraint | SUB-0037 | VERIFIED | Publishing a new workflow version does not change the version already running on an open instance. |
| BR-00033 | configurable_policy | SUB-0043 | VERIFIED | Location and workforce settings apply to the business that saved them. They do not require the business to purchase a separate scheduling product. |
| BR-00034 | confirmed_constraint | SUB-0074 | PROPOSED | One tenant may contain businesses of different types. Business type does not by itself grant access to another business. |
| BR-00035 | confirmed_constraint | SUB-0075 | PROPOSED | The shared runtime may start an instance only from a published definition supplied by an active calling module. |
| BR-00036 | configurable_policy | SUB-0032 | VERIFIED | A task type is available only in the business that defined it, unless that type is explicitly shared. |
| BR-00037 | confirmed_constraint | SUB-0032 | VERIFIED | Completing a checklist item does not complete the parent task unless the business policy says checklist completion is sufficient. |
| BR-00038 | confirmed_constraint | SUB-0032 | VERIFIED | A comment is stored on the work item and remains subject to the same business visibility as the work item. |
| BR-00039 | configurable_policy | SUB-0044 | VERIFIED | An automated HR workflow runs only for the HR process the business configured. It does not run for an unconfigured request type. |
| BR-00040 | confirmed_constraint | SUB-0074 | VERIFIED | A newly added business starts without another business's operational records. |
| BR-00041 | confirmed_constraint | SUB-0032 | VERIFIED | Every assignee must be eligible in the task's business, or covered by an explicit cross-business grant. |
| BR-00042 | unresolved_decision | SUB-0074 | VERIFIED | A record remains restricted to the owning business unless an authorized administrator records a share. The default sharing model remains subject to MBD-005. |
| BR-00043 | unresolved_decision | SUB-0074 | VERIFIED | An inter-company transaction rule may be recorded, but it does not approve accounting architecture or create a financial posting design. |
| BR-00044 | confirmed_constraint | SUB-0046 | PROPOSED | Attendance may use a minimum employee record when HRM is not purchased. Purchase of HRM is not an eligibility condition for attendance. |
| BR-00045 | configurable_policy | SUB-0046 | PROPOSED | Late, early, location, and missing-entry thresholds are business configuration. No sponsor-approved numeric threshold is fixed by this draft. |
| BR-00046 | configurable_policy | SUB-0046 | PROPOSED | Mobile attendance is accepted only when mobile attendance is enabled for the business and the same business policy used for other channels is applied. |
| BR-00047 | configurable_policy | SUB-0047 | PROPOSED | Late arrival and early departure are calculated against the applicable shift when a shift exists, otherwise against the business attendance policy. |
| BR-00048 | configurable_policy | SUB-0047 | PROPOSED | A missing attendance entry remains an open exception until it is corrected, excused by an authorized reviewer, or closed by the business review rule. |
| BR-00049 | confirmed_constraint | SUB-0047 | PROPOSED | An attendance correction changes accepted time only after approval. A rejection leaves the previous time card unchanged and records the reason. |
| BR-00050 | confirmed_constraint | SUB-0047 | PROPOSED | An attendance report includes only businesses the requester is permitted to see. Consolidated attendance reporting requires a parent-level grant. |
| BR-00051 | confirmed_constraint | SUB-0047 | PROPOSED | Payroll export is refused when payroll integration is disabled. Refusal of export does not block attendance review or timesheet approval. |
| BR-00052 | configurable_policy | SUB-0032 | PROPOSED | Whether priority and deadline are mandatory is a business task policy. When a deadline is set, escalation uses that deadline. |
| BR-00053 | configurable_policy | SUB-0032 | PROPOSED | When the task type requires approval, completion is not final until an authorized approver approves it. Rejection requires a reason. |
| BR-00054 | confirmed_constraint | SUB-0032 | PROPOSED | Reassignment records the previous assignees, the new assignees, the actor, and the time. The previous assignee loses execution rights unless retained. |
| BR-00055 | configurable_policy | SUB-0032 | PROPOSED | A task escalates when its deadline passes without the completion or approval required by the business policy. The escalation recipient is configured by the business. |
| BR-00056 | configurable_policy | SUB-0032 | PROPOSED | A completed task may be reopened only by an actor whose role permits reopening. Reopening records the actor and returns the task to an open state. |
| BR-00057 | unresolved_decision | SUB-0032 | PROPOSED | Cross-business task assignment is refused unless an explicit grant exists. The grant model remains unresolved under MBD-004. |
| BR-00058 | confirmed_constraint | SUB-0036 | PROPOSED | A transition may name only statuses that exist on the same workflow definition. A transition to an unknown status is rejected. |
| BR-00059 | confirmed_constraint | SUB-0036 | PROPOSED | A draft or deactivated workflow definition cannot start a new instance. |
| BR-00060 | configurable_policy | SUB-0036 | PROPOSED | Deactivating a workflow stops new instances. Open instances continue on their starting version unless the designer records a different disposition. |
| BR-00061 | confirmed_constraint | SUB-0036 | PROPOSED | A tenant and a business may run more than one workflow at the same time. A one-workflow-per-tenant restriction is not permitted. |
| BR-00062 | configurable_policy | SUB-0037 | PROPOSED | When an approval or work step passes its configured deadline, the step is escalated and is not treated as approved. |
| BR-00063 | confirmed_constraint | SUB-0037 | PROPOSED | Workflow design, publication, execution, and approval are separate permissions. Holding one does not grant the others. |
| BR-00064 | unresolved_decision | SUB-0074 | PROPOSED | Tenant onboarding creates the customer account and its initial administrator. The legal meaning of tenant remains unresolved under MBD-001. |
| BR-00065 | confirmed_constraint | SUB-0074 | PROPOSED | A business can be created only inside an active tenant. A suspended or closed tenant cannot create a business. |
| BR-00066 | confirmed_constraint | SUB-0074 | PROPOSED | An invitation names the tenant and at least one business. Accepting it does not grant a business that was not named. |
| BR-00067 | confirmed_constraint | SUB-0081 | PROPOSED | A module cannot be activated for a business unless the customer entitlement for that module is recorded. Entitlement is not a price. |
| BR-00068 | confirmed_constraint | SUB-0081 | PROPOSED | After a module is deactivated for a business, new operations of that module are refused in that business and historical records remain available to authorized reviewers. |
| BR-00069 | confirmed_constraint | SUB-0072 | PROPOSED | An inactive account cannot sign in or open business data. Provisioning from an expired invitation is refused. |
| BR-00070 | unresolved_decision | SUB-0073 | PROPOSED | A business role applies only in the business where it was assigned. Which role governs a cross-business task remains unresolved under MBD-004. |
| BR-00071 | confirmed_constraint | SUB-0073 | PROPOSED | A protected action is allowed only when both the tenant scope and the active business scope permit it. |
| BR-00072 | configurable_policy | SUB-0043 | PROPOSED | The minimum employee fields required for workforce operations are configurable. The proposed minimum is recorded in the dependency analysis and is not an approved privacy design. |
| BR-00073 | confirmed_constraint | SUB-0043 | PROPOSED | Ending membership in one business does not end membership in another business of the same tenant. |
| BR-00074 | confirmed_constraint | SUB-0043 | PROPOSED | Offboarding ends active access for the affected membership and retains attendance, task, and audit history. FSEED-041 remains open for competitor evidence. |
| BR-00075 | confirmed_constraint | SUB-0046 | PROPOSED | When no scheduling module is purchased, attendance may evaluate a minimum shift definition held for attendance. Purchase of workforce scheduling is not required. |
| BR-00076 | configurable_policy | SUB-0047 | PROPOSED | Overtime is identified only when the business policy requires it. Identification does not calculate pay. FSEED-046 remains open. |
| BR-00077 | unresolved_decision | SUB-0074 | PROPOSED | A suspended tenant cannot perform ordinary business operations. The full lifecycle model remains a working assumption under MBD-001. |
| BR-00078 | confirmed_constraint | SUB-0074 | PROPOSED | Membership in a second business does not copy the role held in the first business. |
| BR-00079 | unresolved_decision | SUB-0074 | PROPOSED | Units and locations belong to one business. How they nest under legal entities remains unresolved under MBD-003. |
| BR-00080 | unresolved_decision | SUB-0081 | PROPOSED | Master data classified as business-specific is not visible to another business without a share. The default classification remains unresolved under MBD-005. |
| BR-00081 | unresolved_decision | SUB-0036 | PROPOSED | A customized template belongs to the business that customized it unless a tenant share is recorded. Template authority remains unresolved under MBD-007. |
| BR-00082 | configurable_policy | SUB-0032 | PROPOSED | A task with an open blocking dependency cannot be completed unless an authorized override is recorded. Whether a dependency is blocking is configured on the dependency. |
| BR-00083 | unresolved_decision | SUB-0072 | PROPOSED | A user with more than one business membership must select an authorized business before a business-scoped action is accepted. The selection method is not approved architecture. |
| BR-00084 | configurable_policy | SUB-0046 | PROPOSED | Web attendance is accepted only when web attendance is enabled for the business. Disabling web attendance does not by itself disable mobile attendance. |
| BR-00085 | confirmed_constraint | SUB-0032 | PROPOSED | A business task report excludes other businesses. A consolidated task report is produced only when the requester holds the consolidated reporting grant. |
| BR-00086 | confirmed_constraint | SUB-0073 | PROPOSED | A protected action is refused when the actor's business scope does not include the record's business, unless an explicit grant exists. |
| BR-00087 | confirmed_constraint | SUB-0046 | PROPOSED | Purchase of HRM is not required for attendance when the minimum employee record can be maintained or imported. |
| BR-00088 | confirmed_constraint | SUB-0032 | PROPOSED | Purchase of Attendance Management is not required to assign a task when a minimum assignee record exists. |
| BR-00089 | confirmed_constraint | SUB-0036 | PROPOSED | A one-workflow-per-tenant restriction is not a permitted business rule. |
| BR-00090 | unresolved_decision | SUB-0046 | PROPOSED | Privacy, retention, and regional attendance rules remain unresolved under GAP-0018 and GAP-0020 and are not fixed by this draft. |
| BR-00091 | configurable_policy | SUB-0083 | VERIFIED | Supported languages are configuration. Absence of a translation falls back to the configured default language. |
| BR-00092 | confirmed_constraint | SUB-0050 | VERIFIED | A published shift belongs to one business and uses that business shift policy. |
| BR-00093 | confirmed_constraint | SUB-0048 | VERIFIED | Approved time off appears on the schedule only for the business that owns the leave request. |
| BR-00094 | configurable_policy | SUB-0051 | VERIFIED | Labor forecast uses the inputs configured for the business. Forecast method is not an approved architecture decision. |
| BR-00095 | confirmed_constraint | SUB-0050 | VERIFIED | A recommended schedule remains a draft until an authorized user publishes it. |
| BR-00096 | confirmed_constraint | SUB-0052 | VERIFIED | A multi-location payroll run includes only locations inside the authorized payroll scope. |
| BR-00097 | configurable_policy | SUB-0034 | VERIFIED | A project view shows only work in the project business that the viewer is permitted to see. |
| BR-00098 | configurable_policy | SUB-0048 | VERIFIED | A leave request is accepted for review only when the employee has the required balance or the business policy allows a negative or unpaid request. |
| BR-00099 | confirmed_constraint | SUB-0049 | VERIFIED | A leave rejection requires a reason. Approval records the approver and time. |
| BR-00100 | configurable_policy | SUB-0048 | VERIFIED | Leave balances and accrual values are business policy. No sponsor-approved accrual number is fixed by this draft. |
| BR-00101 | configurable_policy | SUB-0035 | VERIFIED | A project task with an open blocking dependency cannot be completed unless an authorized override is recorded. |
| BR-00102 | confirmed_constraint | SUB-0077 | VERIFIED | A change-log reviewer sees only businesses included in the reviewer scope. |
| BR-00103 | confirmed_constraint | SUB-0079 | VERIFIED | An export contains only records from the permitted business scope. |
| BR-00104 | confirmed_constraint | SUB-0052 | PARTIALLY VERIFIED | A regular payroll run uses available time records and does not invent missing time. |
| BR-00105 | confirmed_constraint | SUB-0053 | VERIFIED | An off-cycle payroll is a separate run and does not rewrite a completed regular run. |
| BR-00106 | confirmed_constraint | SUB-0045 | VERIFIED | A job posting belongs to one business and may be used by a non-hospitality organization. |
| BR-00107 | confirmed_constraint | SUB-0034 | VERIFIED | A project document belongs to one project and one business. |
| BR-00108 | configurable_policy | SUB-0083 | VERIFIED | Mobile use is available only for functions the business has enabled for mobile access. Web use remains available. |
| BR-00109 | configurable_policy | SUB-0035 | VERIFIED | Project statuses and transitions are business configuration. No single status set is mandatory for every business. |
| BR-00110 | confirmed_constraint | SUB-0034 | VERIFIED | A project workspace belongs to exactly one business. Hotel PMS is not required to create it. |
| BR-00111 | configurable_policy | SUB-0035 | PROPOSED | Software delivery and testing statuses apply only when the business configures them. A hotel project is not required to use them. |
| BR-00112 | confirmed_constraint | SUB-0034 | VERIFIED | A project dashboard reads only projects the viewer is permitted to see. |
| BR-00113 | configurable_policy | SUB-0079 | VERIFIED | A scheduled export runs only while the schedule is active and the requester remains authorized. |
| BR-00114 | confirmed_constraint | SUB-0050 | VERIFIED | A recommended weekly schedule does not assign employees until it is published and assignment is confirmed. |
| BR-00115 | confirmed_constraint | SUB-0076 | PROPOSED | A notification is sent only to the intended recipient. Delivery failure does not reverse the originating business transaction unless that transaction requires delivery. |
| BR-00116 | confirmed_constraint | SUB-0080 | PROPOSED | A business report excludes other businesses. A consolidated report requires the consolidated reporting grant. |
| BR-00117 | confirmed_constraint | SUB-0034 | PROPOSED | A project cannot be moved to another business by an ordinary update. |
| BR-00118 | confirmed_constraint | SUB-0034 | PROPOSED | A project member must belong to the project business unless an explicit cross-business grant exists. |
| BR-00119 | configurable_policy | SUB-0035 | PROPOSED | A closed project accepts no new work unless an authorized user reopens it. |
| BR-00120 | confirmed_constraint | SUB-0045 | PROPOSED | An application is recorded against one job in one business. |
| BR-00121 | configurable_policy | SUB-0045 | PROPOSED | Hiring statuses are business configuration. No statutory hiring sequence is invented by this draft. |
| BR-00122 | confirmed_constraint | SUB-0045 | PROPOSED | An interview outcome is recorded against one application and does not itself hire the candidate. |
| BR-00123 | unresolved_decision | SUB-0045 | PROPOSED | A hiring decision records hire or no-hire. Jurisdiction hiring rules remain unresolved under GAP-0022. |
| BR-00124 | configurable_policy | SUB-0048 | PROPOSED | Cancellation rules, including whether approved leave can be cancelled, are business policy. |
| BR-00125 | confirmed_constraint | SUB-0048 | PROPOSED | Leave approval does not require payroll to be purchased or active. |
| BR-00126 | configurable_policy | SUB-0050 | PROPOSED | Shift length, rest, and publication rules are business configuration. One tenant may use different shift policies in different businesses. |
| BR-00127 | confirmed_constraint | SUB-0050 | PROPOSED | An employee may be assigned to a shift only in a business where that employee is eligible. |
| BR-00128 | configurable_policy | SUB-0052 | PROPOSED | Pay calculation uses configured inputs. This draft does not approve a statutory formula. |
| BR-00129 | unresolved_decision | SUB-0052 | PROPOSED | Tax, contribution, and other jurisdiction obligations remain unresolved under GAP-0018 and GAP-0022 until evidence confirms them. |
| BR-00130 | confirmed_constraint | SUB-0052 | PROPOSED | Payroll may use imported time when leave management is absent. Leave purchase is not an eligibility condition for a payroll run. |
| BR-00131 | confirmed_constraint | SUB-0005 | PARTIALLY VERIFIED | A reservation is created only when the search finds sellable availability for the requested property, dates, and room type. |
| BR-00132 | configurable_policy | SUB-0005 | VERIFIED | Cancellation releases the reservation's claim on availability. Whether a cancelled reservation may be reinstated, and until when, is property policy. |
| BR-00133 | confirmed_constraint | SUB-0006 | VERIFIED | A group block holds inventory for the group inside one property until rooms are picked up or the block is released. |
| BR-00134 | confirmed_constraint | SUB-0003 | PARTIALLY VERIFIED | A room assignment must use a room in the same property as the reservation and must not assign a room that is blocked for those dates. |
| BR-00135 | confirmed_constraint | SUB-0008 | PARTIALLY VERIFIED | Check-in requires an active reservation for the current business date, or an authorized walk-in, and an assigned room that can be occupied. |
| BR-00136 | confirmed_constraint | SUB-0008 | VERIFIED | A queued arrival remains not checked in until a room is assigned and check-in is completed. |
| BR-00137 | confirmed_constraint | SUB-0002 | PARTIALLY VERIFIED | A room-status change applies only to the physical room in the property that owns it and does not by itself change sellable availability. |
| BR-00138 | configurable_policy | SUB-0012 | PARTIALLY VERIFIED | A cleaning task is generated from the room condition and the property cleaning schedule. Generation rules are configuration. |
| BR-00139 | confirmed_constraint | SUB-0010 | PARTIALLY VERIFIED | A guest folio belongs to one stay and one property. |
| BR-00140 | confirmed_constraint | SUB-0009 | PARTIALLY VERIFIED | The business date closes only when required night-audit checks for that property are complete or an authorized exception is recorded. |
| BR-00141 | confirmed_constraint | SUB-0012 | VERIFIED | A cleaning job is assigned only to an attendant eligible for that property. |
| BR-00142 | confirmed_constraint | SUB-0013 | VERIFIED | An inspection records pass or fail against the room and the cleaning task. |
| BR-00143 | confirmed_constraint | SUB-0012 | VERIFIED | Housekeeping can operate from its own room list when the property system is not purchased. Synchronization is optional. |
| BR-00144 | confirmed_constraint | SUB-0005 | VERIFIED | A member rate applies only when the guest record carries the required membership. A multi-leg stay keeps each leg's dates and property. |
| BR-00145 | confirmed_constraint | SUB-0010 | VERIFIED | A charge posts to the folio of the reservation and cannot be posted to a settled folio unless the folio is reopened by an authorized action. |
| BR-00146 | confirmed_constraint | SUB-0010 | VERIFIED | A charge adjustment records the original charge, the adjustment, and the actor. It does not delete the original posting. |
| BR-00147 | confirmed_constraint | SUB-0010 | VERIFIED | A charge transfer moves the charge between folios in the same property and records both sides of the transfer. |
| BR-00148 | confirmed_constraint | SUB-0011 | PARTIALLY VERIFIED | A folio payment records the amount and tender on the folio. Card authorization and payment-gateway execution remain outside this module. |
| BR-00149 | confirmed_constraint | SUB-0011 | VERIFIED | A folio or invoice is generated from the stored folio lines and identifies the property and stay. |
| BR-00150 | configurable_policy | SUB-0008 | PARTIALLY VERIFIED | Check-out requires an in-house stay. Whether an unsettled folio blocks check-out is property policy and is not fixed by this draft. |
| BR-00151 | confirmed_constraint | SUB-0002 | VERIFIED | A room that is out of order or out of service is not available for assignment while that condition remains active. |
| BR-00152 | confirmed_constraint | SUB-0009 | VERIFIED | A cashier shift closes only for the cashier and property that opened it, and the close records the counted amounts. |
| BR-00153 | configurable_policy | SUB-0012 | VERIFIED | Cleaning duration may be recorded from actual work or estimated from configuration. The estimation method is not an approved architecture decision. |
| BR-00154 | unresolved_decision | SUB-0012 | VERIFIED | Above-property housekeeping visibility requires an explicit grant. Whether a parent relationship implies that grant remains unresolved under MBD-008. |
| BR-00155 | confirmed_constraint | SUB-0038 | VERIFIED | A hotel service job belongs to one property and is distinct from a generic task record. |
| BR-00156 | confirmed_constraint | SUB-0005 | PARTIALLY VERIFIED | A walk-in reservation uses the current business date as the arrival date and still requires sellable availability. |
| BR-00157 | configurable_policy | SUB-0011 | VERIFIED | A folio may remain open after check-out when property policy allows post-stay charging. |
| BR-00158 | configurable_policy | SUB-0004 | VERIFIED | Availability restrictions and sell limits are property configuration. No sponsor-approved numeric sell limit is fixed by this draft. |
| BR-00159 | confirmed_constraint | SUB-0013 | VERIFIED | A discrepancy records the expected room condition and the observed condition. |
| BR-00160 | confirmed_constraint | SUB-0038 | VERIFIED | A guest request, complaint, or incident is stored against the property and, when known, the stay. |
| BR-00161 | confirmed_constraint | SUB-0039 | VERIFIED | A shift handover records open items for the outgoing and incoming shift at one property. |
| BR-00162 | confirmed_constraint | SUB-0039 | VERIFIED | A tracked item record belongs to one property and stores its current holding state. |
| BR-00163 | unresolved_decision | SUB-0011 | VERIFIED | Fiscal document content and retention remain unresolved under GAP-0015, GAP-0016, and GAP-0022. Export returns only documents the property has stored. |
| BR-00164 | confirmed_constraint | SUB-0013 | VERIFIED | A housekeeping exception remains open until an authorized user resolves it. |
| BR-00165 | confirmed_constraint | SUB-0008 | VERIFIED | A departure-list check-out uses the same check-out rules as an individual check-out. |
| BR-00166 | confirmed_constraint | SUB-0010 | VERIFIED | A bill split allocates selected lines to another folio window or folio and leaves the unselected lines on the original folio. |
| BR-00167 | confirmed_constraint | SUB-0011 | VERIFIED | A refund cannot exceed the refundable payment amount recorded on the folio. |
| BR-00168 | confirmed_constraint | SUB-0005 | VERIFIED | A split stay stores more than one room segment for the same reservation and keeps each segment's dates contiguous or explicitly separated. |
| BR-00169 | configurable_policy | SUB-0007 | VERIFIED | A rate plan belongs to one property. Rate amounts are configuration and are not approved prices. |
| BR-00170 | confirmed_constraint | SUB-0005 | PARTIALLY VERIFIED | A confirmation is issued only for a stored reservation and identifies that reservation and property. |
| BR-00171 | confirmed_constraint | SUB-0008 | PARTIALLY VERIFIED | An accompanying guest is stored on the stay and does not create a second reservation. |
| BR-00172 | configurable_policy | SUB-0012 | PARTIALLY VERIFIED | Housekeeping status codes and cleaning schedules are property configuration. |
| BR-00173 | configurable_policy | SUB-0008 | PARTIALLY VERIFIED | Self check-in is accepted only when the property has enabled it and the same room and reservation checks used at the desk are satisfied. |
| BR-00174 | confirmed_constraint | SUB-0038 | PARTIALLY VERIFIED | A safety alert is visible to the authorized responders for the property and is audited. |
| BR-00175 | configurable_policy | SUB-0002 | VERIFIED | Out of service and out of order are distinct room conditions. Whether each condition removes the room from sellable inventory is property configuration and is not a fixed approved rule. |
| BR-00176 | confirmed_constraint | SUB-0008 | VERIFIED | An advance check-in flag does not itself make the guest in-house. |
| BR-00177 | confirmed_constraint | SUB-0008 | VERIFIED | Mass check-in completes only the arrivals that pass the individual check-in rules and reports the arrivals that fail. |
| BR-00178 | configurable_policy | SUB-0008 | VERIFIED | Same-day check-in reversal returns the stay to arrival status only when property policy allows reversal and later postings do not block it. |
| BR-00179 | configurable_policy | SUB-0008 | VERIFIED | Reinstatement of a checked-out stay is allowed only under property policy and only when the room can be occupied again. |
| BR-00180 | configurable_policy | SUB-0003 | VERIFIED | A held room is withheld from ordinary assignment until the hold is released. Hold duration is property configuration. |
| BR-00181 | confirmed_constraint | SUB-0003 | VERIFIED | A room swap exchanges assignments only when both rooms belong to the same property and both reservations can occupy the target room. |
| BR-00182 | confirmed_constraint | SUB-0003 | VERIFIED | An in-house room move releases the previous room for the remaining stay and assigns the new room only inside the same property. |
| BR-00183 | confirmed_constraint | SUB-0003 | VERIFIED | Batch assignment assigns only arrivals that still lack a room and skips an arrival that fails room eligibility. |
| BR-00184 | confirmed_constraint | SUB-0005 | VERIFIED | Each leg of a multi-leg stay has its own dates. A later leg does not overwrite an earlier leg. |
| BR-00185 | confirmed_constraint | SUB-0004 | VERIFIED | A property availability review shows sellable availability for the selected property and does not expose another property's inventory. |
| BR-00186 | unresolved_decision | SUB-0011 | VERIFIED | Which fiscal supporting documents are required remains unresolved until jurisdiction evidence is confirmed. |
| BR-00187 | confirmed_constraint | SUB-0012 | VERIFIED | The housekeeping board shows rooms and tasks for the selected property only. |
| BR-00188 | confirmed_constraint | SUB-0012 | VERIFIED | Attendant progress is recorded against the assigned task and the property that owns the task. |
| BR-00189 | confirmed_constraint | SUB-0038 | VERIFIED | A hotel request ticket keeps its own hotel request identity even when a common task or workflow service is used for assignment. |
| BR-00190 | confirmed_constraint | SUB-0038 | VERIFIED | A service order records the requested service, property, and completion state. |
| BR-00191 | configurable_policy | SUB-0004 | VERIFIED | A sell limit caps how many rooms of a type may be sold. The limit value is configuration. |
| BR-00192 | configurable_policy | SUB-0004 | VERIFIED | A temporary room condition applies for its recorded period and then expires or is cleared by an authorized user. |
| BR-00193 | configurable_policy | SUB-0001 | PARTIALLY VERIFIED | A stay coordination view may read reservation, room, front-desk, folio, and housekeeping status. It does not rewrite those records unless the owning module accepts the change. |
| BR-00194 | confirmed_constraint | SUB-0001 | PROPOSED | A property configuration belongs to one business and one property. Tenant, legal entity, location, and department remain distinct concepts. |
| BR-00195 | unresolved_decision | SUB-0001 | PROPOSED | One tenant may hold more than one hotel property. Whether each property is its own business remains unresolved under MBD-002 and MBD-003. |
| BR-00196 | configurable_policy | SUB-0001 | PROPOSED | Check-in, check-out, hold, and sell-limit policies are property settings. No numeric policy value is approved by this draft. |
| BR-00197 | confirmed_constraint | SUB-0001 | PROPOSED | Each property has its own business date. Advancing one property date does not advance another property date. |
| BR-00198 | confirmed_constraint | SUB-0001 | PROPOSED | An accommodation type belongs to one property and is distinct from a physical room. |
| BR-00199 | confirmed_constraint | SUB-0001 | PROPOSED | A property dashboard reads arrivals, departures, occupancy, and open exceptions for the selected property only. |
| BR-00200 | confirmed_constraint | SUB-0001 | PROPOSED | Coordination uses the owning module's record. An inactive module is omitted from coordination and is not simulated as purchased. |
| BR-00201 | unresolved_decision | SUB-0001 | PROPOSED | A hotel role applies in the property and business where it is assigned. Cross-business hotel access remains subject to MBD-004. |
| BR-00202 | confirmed_constraint | SUB-0001 | PROPOSED | A property report excludes other properties. A consolidated hotel report requires an explicit grant. |
| BR-00203 | confirmed_constraint | SUB-0001 | PROPOSED | A status change in the owning module is published to dependent modules. A failed synchronization is recorded and retried or left as an exception. |
| BR-00204 | confirmed_constraint | SUB-0001 | PROPOSED | A configuration or synchronization exception remains open until an authorized user resolves it. |
| BR-00205 | confirmed_constraint | SUB-0002 | PROPOSED | A room type is a sellable classification. A physical room may belong to one room type in its property. |
| BR-00206 | confirmed_constraint | SUB-0002 | PROPOSED | Physical inventory is the set of rooms that exist at the property. It is distinct from sellable availability. |
| BR-00207 | configurable_policy | SUB-0002 | PROPOSED | Amenities describe a room or room type. They do not change occupancy by themselves. |
| BR-00208 | configurable_policy | SUB-0002 | PROPOSED | A reservation or check-in that exceeds configured occupancy capacity is refused or flagged according to property policy. |
| BR-00209 | confirmed_constraint | SUB-0002 | PROPOSED | An occupancy mismatch is recorded as a discrepancy and is not silently overwritten. |
| BR-00210 | confirmed_constraint | SUB-0002 | PROPOSED | Housekeeping status and front-office occupancy are separate room states. |
| BR-00211 | confirmed_constraint | SUB-0002 | PROPOSED | A failed inspection keeps the room unavailable for release until rework and a later pass, unless an authorized override is recorded. |
| BR-00212 | confirmed_constraint | SUB-0002 | PROPOSED | An active maintenance restriction removes the room from assignment until the restriction is cleared. |
| BR-00213 | confirmed_constraint | SUB-0003 | PROPOSED | Room-type allocation and physical room assignment are distinct. Allocation does not occupy a physical room. |
| BR-00214 | confirmed_constraint | SUB-0003 | PROPOSED | A room change replaces the assigned physical room and keeps the reservation identity. |
| BR-00215 | confirmed_constraint | SUB-0004 | PROPOSED | An availability report distinguishes physical rooms, sellable rooms, assigned rooms, and restricted rooms. |
| BR-00216 | confirmed_constraint | SUB-0004 | PROPOSED | Sellable availability excludes rooms that restrictions, blocks, or sell limits remove from sale, even when those rooms physically exist. |
| BR-00217 | confirmed_constraint | SUB-0005 | PROPOSED | A corporate reservation stores the company identity and still requires availability. |
| BR-00218 | configurable_policy | SUB-0005 | PROPOSED | A modification that changes dates or room type rechecks availability. Which fields may change after confirmation is property policy. |
| BR-00219 | configurable_policy | SUB-0005 | PROPOSED | Whether a reservation requires a deposit or guarantee is property policy. Payment capture remains outside reservation management. |
| BR-00220 | configurable_policy | SUB-0005 | PROPOSED | A no-show releases the room claim. Whether a no-show charge is posted is property policy and folio behavior. |
| BR-00221 | configurable_policy | SUB-0005 | PROPOSED | A waiting-list entry is not a confirmed reservation and does not consume sellable inventory. |
| BR-00222 | confirmed_constraint | SUB-0005 | PROPOSED | Scheduled arrival and departure dates determine the stay window used by availability and front desk. |
| BR-00223 | confirmed_constraint | SUB-0005 | PROPOSED | A reservation stores the booking source and the primary guest. Guest privacy and retention rules remain unresolved under GAP-0020. |
| BR-00224 | confirmed_constraint | SUB-0005 | PROPOSED | Booking selects a room type. Physical room assignment may happen later. |
| BR-00225 | configurable_policy | SUB-0006 | PROPOSED | Overbooking and sell limits are property configuration. No overbooking percentage is approved by this draft. |
| BR-00226 | configurable_policy | SUB-0007 | PROPOSED | A package adds configured inclusions to a rate plan. Package prices are configuration, not approved commercial prices. |
| BR-00227 | confirmed_constraint | SUB-0007 | PROPOSED | A reservation report includes only reservations of the permitted property. |
| BR-00228 | confirmed_constraint | SUB-0008 | PROPOSED | Registration records the arriving guest on the reservation before or during check-in. |
| BR-00229 | unresolved_decision | SUB-0008 | PROPOSED | Which identity documents are required remains unresolved under GAP-0018 and GAP-0022. The system records verification status and does not invent a document rule. |
| BR-00230 | configurable_policy | SUB-0008 | PROPOSED | Early check-in is allowed only when the property policy permits it and the room can be occupied. |
| BR-00231 | confirmed_constraint | SUB-0008 | PROPOSED | Walk-in check-in requires a walk-in reservation, an assignable room, and the same occupancy checks as a reserved arrival. |
| BR-00232 | confirmed_constraint | SUB-0008 | PROPOSED | In-house operations, including messages and accompanying guests, apply only while the stay is in-house. |
| BR-00233 | configurable_policy | SUB-0008 | PROPOSED | Late check-out extends occupancy past the scheduled departure only under property policy. |
| BR-00234 | configurable_policy | SUB-0008 | PROPOSED | Express checkout uses the same settlement and occupancy rules as desk checkout. |
| BR-00235 | confirmed_constraint | SUB-0008 | PROPOSED | A check-out exception leaves the stay in-house until the exception is resolved. |
| BR-00236 | confirmed_constraint | SUB-0008 | PROPOSED | A stay room change uses Room Management assignment and keeps the front-desk stay identity. |
| BR-00237 | confirmed_constraint | SUB-0009 | PROPOSED | A cashier may have only one open shift at a property. |
| BR-00238 | confirmed_constraint | SUB-0009 | PROPOSED | Front-desk handover records open arrivals, departures, and cashier exceptions for the incoming shift. |
| BR-00239 | confirmed_constraint | SUB-0009 | PROPOSED | A reservation and occupancy mismatch is an audit exception and blocks date close until resolved or authorized as an exception. |
| BR-00240 | confirmed_constraint | SUB-0009 | PROPOSED | Night audit is a front-desk business-date process. This draft does not treat night audit as a standalone commercial product. |
| BR-00241 | confirmed_constraint | SUB-0009 | PROPOSED | Business-date advancement occurs only after the property close succeeds. |
| BR-00242 | confirmed_constraint | SUB-0009 | PROPOSED | An authorized night-audit exception records why a failed check did not block close. |
| BR-00243 | confirmed_constraint | SUB-0009 | PROPOSED | Front-desk reports cover arrivals, in-house stays, departures, and cashier status for the selected property. |
| BR-00244 | confirmed_constraint | SUB-0010 | PROPOSED | Each folio window keeps its own lines. The folio balance is the sum of its windows. |
| BR-00245 | configurable_policy | SUB-0010 | PROPOSED | Charge types are property configuration. A posting must use an active charge type. |
| BR-00246 | confirmed_constraint | SUB-0010 | PROPOSED | A room charge posts for an in-house stay according to the stored rate. Night audit may post the charge when front desk and folio are both active. |
| BR-00247 | confirmed_constraint | SUB-0010 | PROPOSED | An ancillary charge uses an active charge type and posts to the selected folio window. |
| BR-00248 | configurable_policy | SUB-0010 | PROPOSED | Discount eligibility and amount limits are property policy. No discount percentage is approved by this draft. |
| BR-00249 | confirmed_constraint | SUB-0010 | PROPOSED | A deposit posting reduces the amount due and remains linked to the reservation guarantee. |
| BR-00250 | configurable_policy | SUB-0010 | PROPOSED | Corporate routing applies only to charge types the reservation or company profile designates. |
| BR-00251 | configurable_policy | SUB-0011 | PROPOSED | Refund approval is separate from refund recording. Whether approval is required is property policy. |
| BR-00252 | configurable_policy | SUB-0011 | PROPOSED | Settlement closes the folio for ordinary posting. A zero balance is required unless property policy allows another settlement state. |
| BR-00253 | unresolved_decision | SUB-0011 | PROPOSED | Tax and service-charge rules remain unresolved under GAP-0015, GAP-0016, and GAP-0022. The system stores configuration and does not invent a jurisdiction rate. |
| BR-00254 | confirmed_constraint | SUB-0011 | PROPOSED | Folio reconciliation compares posted charges, payments, and refunds for the property business date. |
| BR-00255 | unresolved_decision | SUB-0011 | PROPOSED | Folio history retention period remains unresolved under GAP-0020. |
| BR-00256 | confirmed_constraint | SUB-0012 | PROPOSED | Housekeeping assignment uses a minimum person record when HRM is not purchased. |
| BR-00257 | configurable_policy | SUB-0012 | PROPOSED | Automatic assignment uses the property assignment rules. Manual assignment remains available. |
| BR-00258 | configurable_policy | SUB-0012 | PROPOSED | Cleaning priority orders work. Priority values are property configuration. |
| BR-00259 | configurable_policy | SUB-0012 | PROPOSED | Room release requires cleaning completion and, when the property requires it, a passed inspection. |
| BR-00260 | confirmed_constraint | SUB-0012 | PROPOSED | Productivity reporting uses completed tasks and recorded duration for the selected property. |
| BR-00261 | confirmed_constraint | SUB-0013 | PROPOSED | A failed inspection creates rework and keeps the room unreleased. |
| BR-00262 | confirmed_constraint | SUB-0013 | PROPOSED | A maintenance escalation does not itself complete the cleaning task. Maintenance module purchase is optional when a local restriction record can be stored. |
| BR-00263 | unresolved_decision | SUB-0013 | PROPOSED | Linen and laundry management remains unresolved under mandate seed FSEED-020. This draft does not treat missing evidence as exclusion and does not invent a linen procedure. |
| BR-00264 | confirmed_constraint | SUB-0013 | PROPOSED | A housekeeping lost-and-found record identifies the room and property. Hotel service requests may later track guest collection. |
| BR-00265 | configurable_policy | SUB-0038 | PROPOSED | Request categories are property configuration and distinguish guest requests from internal requests. |
| BR-00266 | confirmed_constraint | SUB-0038 | PROPOSED | Assignment of a hotel request may use common task assignment, but the hotel request remains owned by hotel service requests. |
| BR-00267 | configurable_policy | SUB-0038 | PROPOSED | Priority and deadline values are property configuration. SLA targets are not approved fixed times. |
| BR-00268 | configurable_policy | SUB-0038 | PROPOSED | Escalation timing follows the stored deadline. No sponsor-approved SLA duration is fixed by this draft. |
| BR-00269 | confirmed_constraint | SUB-0038 | PROPOSED | A department transfer records the previous and new department and keeps the request identity. |
| BR-00270 | confirmed_constraint | SUB-0038 | PROPOSED | Completion records the outcome on the hotel request. A linked task completion does not replace that record. |
| BR-00271 | configurable_policy | SUB-0038 | PROPOSED | Feedback may be recorded after completion. Whether feedback is required is property policy. |
| BR-00272 | confirmed_constraint | SUB-0038 | PROPOSED | A maintenance referral keeps the hotel request open until the referral outcome is recorded. Full maintenance management is optional. |
| BR-00273 | confirmed_constraint | SUB-0039 | PROPOSED | A service report includes only requests of the permitted property. |
| BR-00274 | confirmed_constraint | SUB-0078 | VERIFIED | An integration exchange records the business, the external system, and the request outcome. A failed exchange does not silently mark the business transaction complete. |
| BR-00275 | confirmed_constraint | SUB-0040 | VERIFIED | A housekeeping maintenance request creates a maintenance record. It does not by itself complete the housekeeping task. |
| BR-00276 | configurable_policy | SUB-0041 | PARTIALLY VERIFIED | Preventive schedules are business configuration. No sponsor-approved service interval is fixed by this draft. |
| BR-00277 | confirmed_constraint | SUB-0041 | VERIFIED | A preventive cycle remains open until the due work is completed or an authorized deferral is recorded. |
| BR-00278 | configurable_policy | SUB-0040 | VERIFIED | Occupied, arrival, and vacant rooms may receive different maintenance priority. The priority order is business configuration. |
| BR-00279 | confirmed_constraint | SUB-0042 | VERIFIED | An asset record belongs to one business and can be referenced by maintenance when maintenance is active. |
| BR-00280 | confirmed_constraint | SUB-0078 | VERIFIED | An asynchronous request remains visible until it succeeds, fails, or is cancelled by an authorized user. |
| BR-00281 | confirmed_constraint | SUB-0064 | VERIFIED | A storeroom belongs to one business. Stock balances are held against that storeroom. |
| BR-00282 | confirmed_constraint | SUB-0062 | PARTIALLY VERIFIED | A requisition or purchase order belongs to one business and remains draft until submitted. |
| BR-00283 | confirmed_constraint | SUB-0078 | VERIFIED | An integration process runs only for the business that owns it and only with the configured external endpoint. |
| BR-00284 | confirmed_constraint | SUB-0063 | VERIFIED | Approval is separate from document creation. The creator cannot approve the same document unless a later stakeholder decision allows self-approval. |
| BR-00285 | confirmed_constraint | SUB-0040 | VERIFIED | A work order moves from created to started to completed. Completion requires the work record and does not delete the request history. |
| BR-00286 | confirmed_constraint | SUB-0062 | VERIFIED | A posted purchase order is no longer an editable draft. Posting does not itself receive the goods. |
| BR-00287 | confirmed_constraint | SUB-0040 | PROPOSED | A technician may be assigned only in a business where that person is eligible for maintenance work. |
| BR-00288 | confirmed_constraint | SUB-0040 | PROPOSED | Parts recorded on a work order reduce inventory only when inventory management is active. Otherwise the parts remain a maintenance record. |
| BR-00289 | confirmed_constraint | SUB-0040 | PROPOSED | A room restriction from maintenance remains active until the work order releases it or an authorized user clears it. |
| BR-00290 | configurable_policy | SUB-0041 | PROPOSED | Due work is generated only while the preventive schedule is active. Generation timing follows the configured interval. |
| BR-00291 | configurable_policy | SUB-0041 | PROPOSED | A deferral records the reason and the new due point. Whether deferral is allowed is business configuration. |
| BR-00292 | confirmed_constraint | SUB-0042 | PROPOSED | Asset location and condition belong to the business that owns the asset. |
| BR-00293 | confirmed_constraint | SUB-0042 | PROPOSED | An asset link does not transfer ownership of the work order from maintenance management. |
| BR-00294 | confirmed_constraint | SUB-0042 | PROPOSED | A retired asset cannot be linked to a new work order. Accounting retirement remains outside this module. |
| BR-00295 | unresolved_decision | SUB-0062 | PROPOSED | Supplier master management remains an unresolved mandate seed. This draft specifies the intended procurement supplier record and does not close FSEED-075. |
| BR-00296 | unresolved_decision | SUB-0062 | PROPOSED | Goods receiving procedure remains an unresolved mandate seed. Received quantity cannot exceed the posted order quantity unless a later confirmed policy allows over-receipt. |
| BR-00297 | confirmed_constraint | SUB-0063 | PROPOSED | A procurement rejection requires a reason and returns the document to the requester. |
| BR-00298 | confirmed_constraint | SUB-0084 | PROPOSED | Stock on hand belongs to one item and one storeroom in one business. |
| BR-00299 | unresolved_decision | SUB-0084 | PROPOSED | Stock consumption procedure remains an unresolved mandate seed. An issue cannot exceed stock on hand. |
| BR-00300 | unresolved_decision | SUB-0084 | PROPOSED | Stock transfer procedure remains an unresolved mandate seed. A transfer reduces the source balance and increases the destination balance. |
| BR-00301 | unresolved_decision | SUB-0084 | PROPOSED | Stock reconciliation procedure remains an unresolved mandate seed. A variance does not change the balance until an authorized adjustment is recorded. |
| BR-00302 | confirmed_constraint | SUB-0078 | PROPOSED | An integration endpoint configuration belongs to one business and does not expose credentials in operational reports. |
| BR-00303 | configurable_policy | SUB-0078 | PROPOSED | A retry is allowed only for a failed request. Retry limits are configuration and are not an approved technical architecture. |
| BR-00304 | configurable_policy | SUB-0078 | PROPOSED | A field map belongs to one endpoint and one business. An unmapped required field blocks the exchange. |
| BR-00305 | confirmed_constraint | SUB-0061 | PARTIALLY VERIFIED | An operational report returns records only for businesses the actor may see. Running a report does not change the source records. |
| BR-00306 | confirmed_constraint | SUB-0055 | VERIFIED | A receivable belongs to one business and one billing account. Its outstanding balance changes only by an issued invoice, an allocated receipt, or an issued credit note. |
| BR-00307 | confirmed_constraint | SUB-0055 | PARTIALLY VERIFIED | An issued invoice is no longer an editable draft. Issue does not itself record payment. |
| BR-00308 | confirmed_constraint | SUB-0059 | PARTIALLY VERIFIED | A payment record belongs to one business. Capture is recorded only after a successful provider result when payment integration is active. |
| BR-00309 | confirmed_constraint | SUB-0057 | VERIFIED | An expense report belongs to one claimant and one business. Submission requires at least one expense line. |
| BR-00310 | configurable_policy | SUB-0060 | PARTIALLY VERIFIED | A risk result is stored on the payment. Whether that result places a hold is business configuration. No score threshold is approved by this draft. |
| BR-00311 | confirmed_constraint | SUB-0058 | PARTIALLY VERIFIED | A budget and a rolling forecast are separate records for one business. Revising the forecast does not rewrite an approved budget. |
| BR-00312 | confirmed_constraint | SUB-0056 | VERIFIED | Imported actuals belong to one business and one period. A rejected row does not overwrite a previously accepted actual. |
| BR-00313 | confirmed_constraint | SUB-0059 | PROPOSED | Payment management owns the business payment state. Payment integration owns the provider exchange. A provider failure does not delete the business payment request. |
| BR-00314 | confirmed_constraint | SUB-0082 | PROPOSED | A provider connection belongs to one business. Credential values are not shown in operational reports. |
| BR-00315 | confirmed_constraint | SUB-0055 | PROPOSED | A billing account belongs to one business and can hold invoices for that business only. |
| BR-00316 | confirmed_constraint | SUB-0055 | PROPOSED | A receipt allocation reduces only the receivable in the same business and cannot exceed the outstanding balance. |
| BR-00317 | configurable_policy | SUB-0055 | PROPOSED | A credit note reduces the receivable only after issue. Whether credit-note issue needs approval is business configuration. |
| BR-00318 | confirmed_constraint | SUB-0085 | PROPOSED | An account code belongs to one business and cannot be posted after it is inactive. |
| BR-00319 | confirmed_constraint | SUB-0085 | PROPOSED | A posted journal cannot be edited. A correcting journal is a new record. |
| BR-00320 | unresolved_decision | SUB-0085 | PROPOSED | Accounts payable procedure remains an unresolved mandate seed. Recording a payable does not pay the supplier. |
| BR-00321 | unresolved_decision | SUB-0085 | PROPOSED | Cash and bank management remains an unresolved mandate seed. A recorded movement does not itself reconcile a statement. |
| BR-00322 | unresolved_decision | SUB-0085 | PROPOSED | Financial reconciliation remains an unresolved mandate seed. A difference does not change the stored balance until an authorized adjustment is posted. |
| BR-00323 | unresolved_decision | SUB-0085 | PROPOSED | Cost center management remains an unresolved mandate seed. Cost-center use is business configuration and is not required for standalone accounting. |
| BR-00324 | confirmed_constraint | SUB-0085 | PROPOSED | A closed period refuses new posts. Reopening requires controller authority and an audit record. No statutory close calendar is defined. |
| BR-00325 | confirmed_constraint | SUB-0057 | PROPOSED | An expense line belongs to one draft report. Amount and category are required. |
| BR-00326 | configurable_policy | SUB-0057 | PROPOSED | Whether a receipt reference is required is business configuration. A missing required reference blocks submission. |
| BR-00327 | confirmed_constraint | SUB-0057 | PROPOSED | The claimant cannot approve the same report in this draft. Rejection requires a reason. |
| BR-00328 | confirmed_constraint | SUB-0057 | PROPOSED | Reimbursement readiness requires approval. It does not create a payroll result or a provider payment. |
| BR-00329 | confirmed_constraint | SUB-0058 | PROPOSED | A budget version belongs to one business. Only one version is the approved budget for a period unless a later decision allows otherwise. |
| BR-00330 | configurable_policy | SUB-0058 | PROPOSED | When approval is configured, a draft version is not the approved budget. The owner who submitted the version cannot approve it in this draft. |
| BR-00331 | confirmed_constraint | SUB-0058 | PROPOSED | Variance is shown only when actuals exist for that business and period. Missing actuals are reported as unavailable. |
| BR-00332 | confirmed_constraint | SUB-0058 | PROPOSED | A forecast revision records the new amounts and keeps the previous forecast history. |
| BR-00333 | confirmed_constraint | SUB-0059 | PROPOSED | A refund references a captured payment and cannot exceed the captured amount. |
| BR-00334 | confirmed_constraint | SUB-0059 | PROPOSED | A captured payment cannot be voided. A refund is the separate correction after capture. |
| BR-00335 | configurable_policy | SUB-0060 | PROPOSED | A held payment cannot be captured until a reviewer releases it. |
| BR-00336 | confirmed_constraint | SUB-0060 | PROPOSED | Release returns the payment to the capture path. Rejection stops the payment and records the reason. |
| BR-00337 | confirmed_constraint | SUB-0061 | PROPOSED | A report definition belongs to one business unless a later consolidated-reporting decision allows a tenant definition. |
| BR-00338 | configurable_policy | SUB-0061 | PROPOSED | Scheduled delivery uses the same business visibility as an interactive run. A failed delivery is recorded. |
| BR-00339 | unresolved_decision | SUB-0061 | PROPOSED | Consolidated reporting access remains unresolved under MBD-008. This draft refuses cross-business results unless a later decision grants that access. |
| BR-00340 | confirmed_constraint | SUB-0082 | PROPOSED | An authorization request references one business payment and one provider connection for the same business. |
| BR-00341 | confirmed_constraint | SUB-0082 | PROPOSED | A successful result may mark the business payment captured. A decline or failure does not mark it captured. |
| BR-00342 | confirmed_constraint | SUB-0082 | PROPOSED | A provider refund request references the original successful provider result. |
| BR-00343 | confirmed_constraint | SUB-0082 | PROPOSED | A provider failure leaves the business payment uncaptured and keeps the failure visible for retry. |
| BR-00344 | confirmed_constraint | SUB-0020 | VERIFIED | A customer profile belongs to the business that created it unless a later MBD-005 decision shares profiles. |
| BR-00345 | configurable_policy | SUB-0022 | PARTIALLY VERIFIED | Tier and award rules are business configuration. A claim does not issue an award until it is accepted. |
| BR-00346 | confirmed_constraint | SUB-0023 | VERIFIED | A guest message and a wake-up call are business records. A failed send is stored as failed. |
| BR-00347 | confirmed_constraint | SUB-0014 | PARTIALLY VERIFIED | A channel publication belongs to one business and one channel. A failed publication does not replace the last successful published values. |
| BR-00348 | confirmed_constraint | SUB-0016 | PARTIALLY VERIFIED | A central reservation belongs to one reservation office and records guest, dates, and product before property handoff. |
| BR-00349 | confirmed_constraint | SUB-0015 | PARTIALLY VERIFIED | A booking widget belongs to one business and offers only that business's published products. |
| BR-00350 | confirmed_constraint | SUB-0017 | PARTIALLY VERIFIED | A base price and an uploaded price set belong to one business. Upload does not release prices unless the business configuration says so. |
| BR-00351 | unresolved_decision | SUB-0020 | PARTIALLY VERIFIED | Profile unification is intended functionality. Cross-business sharing remains unresolved under MBD-005. This draft unifies profiles only inside the authorized scope. |
| BR-00352 | configurable_policy | SUB-0021 | VERIFIED | Pipeline stages are business configuration. An opportunity uses only the stages of its pipeline. |
| BR-00353 | configurable_policy | SUB-0020 | PARTIALLY VERIFIED | A group hierarchy links accounts. The nesting rule is configuration and does not decide MBD-003. |
| BR-00354 | confirmed_constraint | SUB-0018 | PARTIALLY VERIFIED | Hotel content belongs to one business. Distribution sends a published version and does not publish a draft. |
| BR-00355 | confirmed_constraint | SUB-0019 | PARTIALLY VERIFIED | A parity review compares an observed market rate with the business rate for the same product and date. A missing business rate is unavailable, not a match. |
| BR-00356 | configurable_policy | SUB-0023 | PARTIALLY VERIFIED | An ancillary offer is recorded against the guest interaction. Acceptance is separate from the offer. |
| BR-00357 | confirmed_constraint | SUB-0024 | PARTIALLY VERIFIED | A feedback item belongs to one business and retains its source. |
| BR-00358 | confirmed_constraint | SUB-0023 | PARTIALLY VERIFIED | An itinerary collects guest items for one business stay or visit and does not replace the source reservation. |
| BR-00359 | configurable_policy | SUB-0015 | PARTIALLY VERIFIED | Website content is business-specific. Publication does not by itself create a reservation. |
| BR-00360 | configurable_policy | SUB-0019 | PARTIALLY VERIFIED | A bid or match action is recorded for the business. It does not change the stored rate unless a separate revenue release does so. |
| BR-00361 | confirmed_constraint | SUB-0023 | VERIFIED | A wake-up call belongs to one guest stay or visit and remains scheduled until completed or cancelled. |
| BR-00362 | configurable_policy | SUB-0014 | VERIFIED | A sell limit caps how many units a channel may sell. The limit value is business configuration. |
| BR-00363 | confirmed_constraint | SUB-0014 | VERIFIED | A bulk update applies the same controlled change to the selected dates and products in one business. |
| BR-00364 | unresolved_decision | SUB-0014 | VERIFIED | Multi-property distribution remains subject to MBD-002 and MBD-003. This draft records the intended distribution and does not decide whether each property is a separate business. |
| BR-00365 | configurable_policy | SUB-0016 | PARTIALLY VERIFIED | Guided reservation steps follow the configured script. The script is not a fixed approved sequence. |
| BR-00366 | confirmed_constraint | SUB-0014 | PROPOSED | A failed publication is visible for retry and does not silently mark the channel as updated. |
| BR-00367 | confirmed_constraint | SUB-0014 | PROPOSED | A channel product map belongs to one business and one channel. |
| BR-00368 | confirmed_constraint | SUB-0015 | PROPOSED | Availability search returns only the business that owns the widget. |
| BR-00369 | confirmed_constraint | SUB-0015 | PROPOSED | A direct booking request is not a confirmed reservation until reservation handling accepts it. |
| BR-00370 | confirmed_constraint | SUB-0016 | PROPOSED | A modification keeps the reservation identity and records the changed dates or product. |
| BR-00371 | confirmed_constraint | SUB-0016 | PROPOSED | Cancellation retains the reservation history and does not delete the record. |
| BR-00372 | configurable_policy | SUB-0016 | PROPOSED | Handoff is used when property reservation management is active. If it is inactive, the central reservation remains at the office. |
| BR-00373 | configurable_policy | SUB-0017 | PROPOSED | When price approval is configured, an unapproved set cannot be released. |
| BR-00374 | confirmed_constraint | SUB-0017 | PROPOSED | Only a released price set is available to dependent selling modules. |
| BR-00375 | confirmed_constraint | SUB-0018 | PROPOSED | Editing published content creates a new draft version. The published version remains until a new version is published. |
| BR-00376 | confirmed_constraint | SUB-0018 | PROPOSED | A media reference belongs to the content item and business that own it. |
| BR-00377 | confirmed_constraint | SUB-0019 | PROPOSED | An observation belongs to one business, source, product, and date. |
| BR-00378 | confirmed_constraint | SUB-0019 | PROPOSED | Closing a review records the outcome and does not delete the observation. |
| BR-00379 | confirmed_constraint | SUB-0020 | PROPOSED | A suspected duplicate remains unresolved until a steward unifies or dismisses it. |
| BR-00380 | confirmed_constraint | SUB-0021 | PROPOSED | An opportunity belongs to one pipeline and one business. |
| BR-00381 | confirmed_constraint | SUB-0021 | PROPOSED | An activity retains the actor, time, and related opportunity or profile. |
| BR-00382 | confirmed_constraint | SUB-0022 | PROPOSED | A membership belongs to one program. Cross-business membership remains unresolved under MBD-005. |
| BR-00383 | configurable_policy | SUB-0022 | PROPOSED | Earned points increase the member balance. The earning formula is business configuration. |
| BR-00384 | confirmed_constraint | SUB-0022 | PROPOSED | Redemption cannot exceed the available balance and occurs only after claim acceptance. |
| BR-00385 | confirmed_constraint | SUB-0023 | PROPOSED | A message remains failed until a later successful send is recorded. |
| BR-00386 | confirmed_constraint | SUB-0023 | PROPOSED | Cancellation retains the wake-up history and stops the scheduled call. |
| BR-00387 | confirmed_constraint | SUB-0024 | PROPOSED | A response belongs to one feedback item and does not delete the original comment. |
| BR-00388 | configurable_policy | SUB-0024 | PROPOSED | Escalation creates a follow-up record. Escalation timing is business configuration. |
| BR-00389 | confirmed_constraint | SUB-0024 | PROPOSED | Closing feedback retains the response and escalation history. |
| BR-00390 | confirmed_constraint | SUB-0067 | PARTIALLY VERIFIED | A room key credential belongs to one business and one room or access point. |
| BR-00391 | confirmed_constraint | SUB-0026 | VERIFIED | An outlet payment belongs to one check and one business. Menu items used on a check retain their sale history. |
| BR-00392 | confirmed_constraint | SUB-0027 | PARTIALLY VERIFIED | A dining reservation belongs to one outlet and records date, time, party size, and contact. |
| BR-00393 | confirmed_constraint | SUB-0067 | PARTIALLY VERIFIED | Guest and staff access grants are distinct. A grant applies only to configured access points. |
| BR-00394 | confirmed_constraint | SUB-0028 | PARTIALLY VERIFIED | A spa appointment belongs to one business and reserves a service time. |
| BR-00395 | confirmed_constraint | SUB-0030 | PARTIALLY VERIFIED | An event belongs to one business and records date and location or function space. |
| BR-00396 | confirmed_constraint | SUB-0065 | PARTIALLY VERIFIED | A membership belongs to one club business and has an operational state. |
| BR-00397 | confirmed_constraint | SUB-0054 | PARTIALLY VERIFIED | A training assignment belongs to one learner and one business. |
| BR-00398 | configurable_policy | SUB-0031 | PARTIALLY VERIFIED | An identified opportunity is a sales record. It does not create a definite event by itself. |
| BR-00399 | confirmed_constraint | SUB-0029 | PARTIALLY VERIFIED | Each course has its own tee sheet. A booking belongs to one course and one tee time. |
| BR-00400 | confirmed_constraint | SUB-0066 | PARTIALLY VERIFIED | A parking ticket belongs to one location. Exit follows the configured payment rule. |
| BR-00401 | configurable_policy | SUB-0069 | PARTIALLY VERIFIED | Guestroom energy mode follows business configuration. Occupied and vacant rooms may use different modes. |
| BR-00402 | confirmed_constraint | SUB-0070 | PARTIALLY VERIFIED | A sustainability data point belongs to one business, category, and period. |
| BR-00403 | confirmed_constraint | SUB-0068 | PARTIALLY VERIFIED | Media presentation and Wi-Fi grants belong to one business. |
| BR-00404 | unresolved_decision | SUB-0025 | PROPOSED | Restaurant management covers service and kitchen coordination. The baseline feature remains proposed because competitor procedure evidence was incomplete. Missing documentation does not exclude the function. |
| BR-00405 | unresolved_decision | SUB-0071 | PROPOSED | Casino and hotel guest exchange is proposed functionality. Licensing and privacy constraints remain unresolved. The exchange does not operate gaming. |
| BR-00406 | confirmed_constraint | SUB-0026 | VERIFIED | An archived menu item cannot be added to a new check. Historical check lines remain. |
| BR-00407 | confirmed_constraint | SUB-0068 | PARTIALLY VERIFIED | A Wi-Fi grant is active only for its configured period or until ended. |
| BR-00408 | confirmed_constraint | SUB-0025 | PROPOSED | A service period belongs to one outlet and one business. Tickets are accepted only while the period is open. |
| BR-00409 | confirmed_constraint | SUB-0025 | PROPOSED | A seated table belongs to one outlet. A table already seated cannot be seated again. |
| BR-00410 | unresolved_decision | SUB-0025 | PROPOSED | Kitchen management remains an unresolved mandate seed. A sent ticket is the intended kitchen handoff and does not close FSEED-085. |
| BR-00411 | unresolved_decision | SUB-0025 | PROPOSED | Kitchen completion remains part of unresolved FSEED-085. Prepared status does not settle the check. |
| BR-00412 | unresolved_decision | SUB-0086 | PROPOSED | Recipe management remains an unresolved mandate seed. A recipe reference does not close FSEED-087. |
| BR-00413 | unresolved_decision | SUB-0086 | PROPOSED | Food cost management remains an unresolved mandate seed. The stored amount is not an approved costing method. |
| BR-00414 | unresolved_decision | SUB-0086 | PROPOSED | Waste management remains an unresolved mandate seed. A waste record does not close FSEED-082. |
| BR-00415 | unresolved_decision | SUB-0086 | PROPOSED | Room service remains an unresolved mandate seed. The order stores a room reference and does not close FSEED-090. |
| BR-00416 | unresolved_decision | SUB-0086 | PROPOSED | Minibar management remains an unresolved mandate seed. The posting does not close FSEED-091. |
| BR-00417 | confirmed_constraint | SUB-0026 | PROPOSED | A check belongs to one outlet and remains open until paid or voided. |
| BR-00418 | confirmed_constraint | SUB-0026 | PROPOSED | A check line stores the item and the price used at the time of sale. |
| BR-00419 | confirmed_constraint | SUB-0026 | PROPOSED | A void retains the check history and does not delete the lines. |
| BR-00420 | confirmed_constraint | SUB-0027 | PROPOSED | Modification keeps the reservation identity and records the new time or party size. |
| BR-00421 | confirmed_constraint | SUB-0027 | PROPOSED | Cancellation retains history and frees the held capacity. |
| BR-00422 | confirmed_constraint | SUB-0027 | PROPOSED | Seating is allowed only for a booked or modified reservation. |
| BR-00423 | confirmed_constraint | SUB-0028 | PROPOSED | A therapist may be assigned only when free and eligible for the service. |
| BR-00424 | confirmed_constraint | SUB-0028 | PROPOSED | Completion records delivery and does not itself take payment. |
| BR-00425 | confirmed_constraint | SUB-0028 | PROPOSED | Cancellation retains history and releases the reserved time. |
| BR-00426 | confirmed_constraint | SUB-0029 | PROPOSED | A booked tee time cannot be booked again for the same course and time. |
| BR-00427 | confirmed_constraint | SUB-0029 | PROPOSED | Check-in is allowed only for a booked tee time. |
| BR-00428 | confirmed_constraint | SUB-0029 | PROPOSED | Cancellation retains history and returns the tee time to open. |
| BR-00429 | confirmed_constraint | SUB-0030 | PROPOSED | A space hold belongs to one event. A conflicting hold on the same space and time is refused. |
| BR-00430 | configurable_policy | SUB-0030 | PROPOSED | Confirmation records the event as definite. Whether confirmation requires approval is business configuration. |
| BR-00431 | unresolved_decision | SUB-0030 | PROPOSED | Contract management remains an unresolved mandate seed. A reference does not close FSEED-080. |
| BR-00432 | unresolved_decision | SUB-0030 | PROPOSED | Catering management remains an unresolved mandate seed. The request does not close FSEED-095. |
| BR-00433 | confirmed_constraint | SUB-0031 | PROPOSED | Conversion creates or links an event and marks the opportunity converted. |
| BR-00434 | confirmed_constraint | SUB-0054 | PROPOSED | A course belongs to one business and can be assigned only while active. |
| BR-00435 | confirmed_constraint | SUB-0054 | PROPOSED | Completion is recorded only against an open assignment. |
| BR-00436 | configurable_policy | SUB-0054 | PROPOSED | Overdue identification uses the configured due date. No statutory deadline is defined. |
| BR-00437 | confirmed_constraint | SUB-0065 | PROPOSED | Renewal extends the membership term and keeps the membership identity. |
| BR-00438 | confirmed_constraint | SUB-0065 | PROPOSED | A suspended membership cannot pass an access check. |
| BR-00439 | confirmed_constraint | SUB-0065 | PROPOSED | Access is allowed only for an active membership in the same business. |
| BR-00440 | confirmed_constraint | SUB-0066 | PROPOSED | An entry ticket belongs to one parking location. |
| BR-00441 | confirmed_constraint | SUB-0066 | PROPOSED | Exit closes the ticket. An unpaid ticket cannot exit when payment is required. |
| BR-00442 | confirmed_constraint | SUB-0066 | PROPOSED | Payment belongs to one ticket. Recording payment does not itself open a hotel folio. |
| BR-00443 | confirmed_constraint | SUB-0067 | PROPOSED | A revoked credential is refused on later access checks. |
| BR-00444 | confirmed_constraint | SUB-0068 | PROPOSED | An ended grant refuses a new session. |
| BR-00445 | confirmed_constraint | SUB-0069 | PROPOSED | An override records the actor and remains until released. |
| BR-00446 | confirmed_constraint | SUB-0070 | PROPOSED | A correction supersedes the previous reading and does not delete it. |
| BR-00447 | confirmed_constraint | SUB-0071 | PROPOSED | A match belongs to one business. An unmatched reference cannot be exchanged. |
| BR-00448 | confirmed_constraint | SUB-0071 | PROPOSED | A failed match does not create a hospitality profile or stay. |
