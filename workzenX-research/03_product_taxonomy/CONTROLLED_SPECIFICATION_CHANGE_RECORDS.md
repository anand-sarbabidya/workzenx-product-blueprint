# Controlled specification change records

These records extend the approved baseline. They do not rewrite the original 195-feature approval.

- FEAT-00196 Register or import the minimum employee data required for attendance: parent SUB-0046, owner MOD-031. Attendance can operate without a purchased HRM product if minimum employee records can be maintained or imported.
- FEAT-00197 Configure attendance policies: parent SUB-0046, owner MOD-031. Priority attendance scenario requires policy configuration. Competitor evidence covers clocks and location, not a complete policy catalog.
- FEAT-00198 Record mobile attendance: parent SUB-0046, owner MOD-031. Stakeholder attendance scenarios require mobile and web attendance. Web clock-in is evidenced; mobile attendance is specified as stakeholder-requested.
- FEAT-00199 Record late arrival and early departure: parent SUB-0047, owner MOD-031. Priority attendance scenario. Not separately evidenced as a complete competitor procedure.
- FEAT-00200 Resolve missing attendance entries: parent SUB-0047, owner MOD-031. Priority attendance scenario. Specified as proposed operational control.
- FEAT-00201 Correct attendance with approval: parent SUB-0047, owner MOD-031. Priority attendance scenario. Timesheet approval is evidenced; correction workflow is specified as proposed.
- FEAT-00202 Produce attendance reports: parent SUB-0047, owner MOD-031. Priority attendance scenario. Reporting service is shared; attendance report content is specified here.
- FEAT-00203 Export approved time for optional payroll integration: parent SUB-0047, owner MOD-031. Payroll integration is optional. Attendance must operate without purchasing payroll.
- FEAT-00204 Set task priority and deadline: parent SUB-0032, owner MOD-023. Priority task scenario. Not separately evidenced as its own discovered capability.
- FEAT-00205 Approve or reject a task: parent SUB-0032, owner MOD-023. Priority task scenario. Workflow approval evidence exists; task approval is specified as stakeholder-requested.
- FEAT-00206 Reassign a task: parent SUB-0032, owner MOD-023. Priority task scenario.
- FEAT-00207 Escalate an overdue task: parent SUB-0032, owner MOD-023. Priority task scenario.
- FEAT-00208 Complete and reopen a task: parent SUB-0032, owner MOD-023. Priority task scenario. Status transitions are evidenced in project tools; reopen rules are specified as proposed.
- FEAT-00209 Assign a task across authorized businesses: parent SUB-0032, owner MOD-023. Multi-business addendum. Cross-business assignment remains subject to unresolved authorization rules.
- FEAT-00210 Define workflow stages, statuses, and transitions: parent SUB-0036, owner MOD-025. Priority workflow scenario. Jira transition evidence supports statuses; configurable publication is specified for workzenX.
- FEAT-00211 Publish a workflow definition: parent SUB-0036, owner MOD-025. Priority workflow scenario.
- FEAT-00212 Deactivate a workflow definition: parent SUB-0036, owner MOD-025. Priority workflow scenario.
- FEAT-00213 Run different workflows in the same business: parent SUB-0036, owner MOD-025. Confirmed fundamental requirement. One-workflow-per-tenant is not permitted.
- FEAT-00214 Escalate a workflow step when a deadline passes: parent SUB-0037, owner MOD-025. Priority workflow scenario.
- FEAT-00215 Restrict workflow access by role: parent SUB-0037, owner MOD-025. Priority workflow scenario.
- FEAT-00216 Onboard a tenant: parent SUB-0074, owner MOD-050. Priority tenant scenario. MBD-001 remains a proposed direction.
- FEAT-00217 Create a business inside an existing tenant: parent SUB-0074, owner MOD-050. Confirmed requirement that one tenant can operate distinct business types.
- FEAT-00218 Invite a user into a tenant and business: parent SUB-0074, owner MOD-050. Priority access scenario.
- FEAT-00219 Record customer module entitlement: parent SUB-0081, owner MOD-057. MBD-009 proposed direction. Commercial packaging is not approved.
- FEAT-00220 Activate or deactivate a module for a business: parent SUB-0081, owner MOD-057. Priority entitlement scenario. Deactivation must restrict access.
- FEAT-00221 Provision a user account for an invited person: parent SUB-0072, owner MOD-048. Priority identity scenario.
- FEAT-00222 Assign a business-specific role: parent SUB-0073, owner MOD-049. Priority role scenario. MBD-004 remains proposed.
- FEAT-00223 Enforce tenant-level and business-level authorization: parent SUB-0073, owner MOD-049. Priority authorization scenario.

- FEAT-00224 Create and maintain an employee record: parent SUB-0043, owner MOD-029. HR specification requires an employee record. FEAT-00148 remains limited to location and workforce settings.
- FEAT-00225 Assign an employee to one or more businesses: parent SUB-0043, owner MOD-029. Multi-business membership is required.
- FEAT-00226 Onboard and offboard an employee: parent SUB-0043, owner MOD-029. Stakeholder-requested. FSEED-041 remains unresolved for competitor evidence.
- FEAT-00227 Apply shift rules to attendance without requiring workforce scheduling: parent SUB-0046, owner MOD-031. Shift-based attendance is required. MOD-033 purchase is not required.
- FEAT-00228 Record overtime against attendance: parent SUB-0047, owner MOD-031. Stakeholder-requested. FSEED-046 remains unresolved for competitor evidence.
- FEAT-00229 Manage tenant lifecycle states: parent SUB-0074, owner MOD-050. Tenant lifecycle is a required specification topic. MBD-001 remains proposed.
- FEAT-00230 Grant a user membership in more than one business: parent SUB-0074, owner MOD-050. Required for users who work across businesses.
- FEAT-00231 Manage business units and locations: parent SUB-0074, owner MOD-050. Organization hierarchy must include units and locations.
- FEAT-00232 Classify master data as tenant-shared or business-specific: parent SUB-0081, owner MOD-057. MBD-005 remains proposed.
- FEAT-00233 Create and customize a workflow template: parent SUB-0036, owner MOD-025. Priority workflow scenario.
- FEAT-00234 Record a task dependency: parent SUB-0032, owner MOD-023. Priority task scenario.
- FEAT-00235 Select an authorized business context after sign-in: parent SUB-0072, owner MOD-048. Required when a user belongs to multiple businesses.
- FEAT-00236 Record web attendance: parent SUB-0046, owner MOD-031. Priority attendance scenario.
- FEAT-00237 Produce task reports: parent SUB-0032, owner MOD-023. Priority task scenario.

These additions do not create provisional R3 predecessors. They are recorded in the crosswalk as controlled specification changes.

## Tranche 2 controlled specification changes

- FEAT-00238 Create and update a project: parent SUB-0034, owner MOD-024. Project management needs a project record. Not separately named in the approved baseline.
- FEAT-00239 Assign project members: parent SUB-0034, owner MOD-024. A project needs members from the owning business.
- FEAT-00240 Close and reopen a project: parent SUB-0035, owner MOD-024. Project lifecycle needs close and reopen.
- FEAT-00241 Record a candidate application: parent SUB-0045, owner MOD-030. Recruitment intake alone does not complete hiring. Proposed because competitor procedure depth is limited.
- FEAT-00242 Move an application through hiring statuses: parent SUB-0045, owner MOD-030. Application status handling is required for recruitment operation.
- FEAT-00243 Record an interview outcome: parent SUB-0045, owner MOD-030. Interview outcome is a proposed recruitment control.
- FEAT-00244 Record a hiring decision: parent SUB-0045, owner MOD-030. Hiring decision is proposed and does not invent statutory hiring rules.
- FEAT-00245 Cancel a leave request: parent SUB-0048, owner MOD-032. Leave operation needs cancellation before or after submission according to business policy.
- FEAT-00246 Operate leave without payroll: parent SUB-0048, owner MOD-032. Leave must not automatically require payroll.
- FEAT-00247 Configure a business-specific shift policy: parent SUB-0050, owner MOD-033. Different businesses need different shift policies.
- FEAT-00248 Assign an employee to a shift: parent SUB-0050, owner MOD-033. A published shift needs assigned employees.
- FEAT-00249 Configure payroll calculation inputs: parent SUB-0052, owner MOD-034. Calculation inputs are configurable. Statutory formulas are not invented.
- FEAT-00250 Record unresolved jurisdiction payroll obligations: parent SUB-0052, owner MOD-034. Jurisdiction obligations remain evidence and localization requirements.
- FEAT-00251 Run payroll from imported time without leave management: parent SUB-0052, owner MOD-034. Payroll may use imported time when leave is not purchased.
