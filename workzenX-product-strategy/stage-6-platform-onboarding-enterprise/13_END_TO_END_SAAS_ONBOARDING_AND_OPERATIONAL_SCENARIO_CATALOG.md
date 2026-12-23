# End-to-end SaaS onboarding and operational scenario catalog

Date: 2026-12-23
Status: Functional scenarios for later demonstration and reconciliation.
Track: A5, with Track B and Track C used only where the first operation needs them.

Each scenario names actors, trigger, preconditions, inputs, steps, validation, states, permissions, dependencies, blocked conditions, recovery, and outcome.

## PX-JRN-001. Platform configuration before any customer

| Field | Record |
| --- | --- |
| Actors | Platform Superadmin |
| Trigger | The platform catalog is prepared for sale and onboarding |
| Preconditions | Canonical modules and shared services exist in the baseline |
| Inputs | Management systems, modules, submodules, feature eligibility, industry templates, workspace templates, dependency rules |
| Steps | Publish catalog entries. Publish at least one industry or workspace template. Record dependency rules. Confirm shared services |
| Validation | A draft template cannot be selected. A module without its catalog entry cannot be offered |
| States | Catalog draft to published. Template draft to published |
| Permissions | Only Platform Superadmin changes the global catalog |
| Dependencies | MOD-057, MOD-050, MOD-053 |
| Blocked | Unpublished template; missing dependency rule for a module that requires one |
| Recovery | Return the draft for correction. Do not offer the unpublished version |
| Outcome | A customer can later be entitled and onboarded |

## PX-JRN-002. New customer, tenant, and administrator

| Field | Record |
| --- | --- |
| Actors | Platform Superadmin, customer contact, tenant administrator |
| Trigger | Customer accepted for onboarding |
| Preconditions | PX-JRN-001 complete. Customer entitlement recorded |
| Inputs | Customer name, contact, entitlement, administrator identity |
| Steps | Register customer. Create tenant. Provision shared services. Invite tenant administrator. Administrator accepts and authenticates |
| Validation | Tenant cannot invite other users before the administrator is Active |
| States | Customer Pending to Enabled. Tenant Draft to Onboarding. User Invited to Active |
| Permissions | Platform Superadmin creates the tenant. Tenant administrator completes company setup |
| Dependencies | PX-DEP-001 |
| Blocked | Invitation not accepted; customer Disabled |
| Recovery | Resend or replace the invitation |
| Outcome | Active tenant administrator. No operational module yet |

## PX-JRN-003. Company profile and first business unit

| Field | Record |
| --- | --- |
| Actors | Tenant administrator |
| Trigger | Administrator enters the tenant for the first time |
| Preconditions | PX-JRN-002 complete |
| Inputs | Company profile, business unit name, business type, branch or location if used |
| Steps | Complete company profile. Create business unit. Select business type. Add branch or location if the business uses one |
| Validation | Business type required. Branch cannot be created as an independent legal entity |
| States | Company Incomplete to Complete. Business unit Draft to Configured |
| Permissions | Tenant administrator |
| Dependencies | MOD-050 |
| Blocked | Required profile fields missing; business type missing |
| Recovery | Save incomplete profile and return later. Do not activate a workspace |
| Outcome | Business unit ready for template selection |

## PX-JRN-004. Workspace configuration and activation

| Field | Record |
| --- | --- |
| Actors | Tenant administrator, business administrator |
| Trigger | Business unit is ready for workspace setup |
| Preconditions | PX-JRN-003 complete. Entitlement covers the intended modules |
| Inputs | Template or empty start, module selection, master data, roles, policies |
| Steps | Preview template. Select systems, modules, and submodules. Resolve dependencies. Enter master data. Assign roles. Run readiness checks. Activate |
| Validation | Missing dependency or master data blocks activation |
| States | Workspace Configuring, Blocked, Ready, Active |
| Permissions | Tenant administrator or assigned business administrator |
| Dependencies | PX-DEP-002 |
| Blocked | Unentitled module; missing dependency; no Active administrator |
| Recovery | Add the missing item or cancel the unactivated workspace |
| Outcome | Active workspace. First operational workflow may start |

## PX-JRN-005. Employee onboarding and role assignment

| Field | Record |
| --- | --- |
| Actors | Tenant administrator or business administrator, employee |
| Trigger | An Active workspace needs an operator |
| Preconditions | Workspace Active or Ready. Administrator Active |
| Inputs | Employee identity, invitation, business membership, role |
| Steps | Create employee or minimum person record. Invite user. User accepts. Assign business membership, workspace membership, and role |
| Validation | Invited user cannot operate. Role cannot exceed activated modules |
| States | Employee active. User Invited to Active |
| Permissions | Administrator invites and assigns. Employee accepts |
| Dependencies | PX-DEP-003, FEAT-00218 |
| Blocked | Invitation expired; role for an inactive module |
| Recovery | Reinvite. Remove the invalid role |
| Outcome | Active employee can perform the permitted first operation |

## PX-JRN-006. Attendance-only first operation

| Field | Record |
| --- | --- |
| Actors | Platform Superadmin, tenant administrator, employee |
| Trigger | Attendance-only customer reaches an Active workspace |
| Preconditions | Configuration 1. Employee Active and eligible |
| Inputs | Minimum employee record, business context |
| Steps | Employee authenticates. Clocks in. Clocks out |
| Validation | Inactive hotel or payroll modules are not required |
| States | Attendance record open to closed for the day |
| Permissions | Employee clocks own time. Approver role only if approval is configured |
| Dependencies | DEP-0001 through DEP-0004 |
| Blocked | User Suspended; Attendance not activated |
| Recovery | Restore access or activate the missing dependency |
| Outcome | First attendance cycle completed. WF-00012 |

## PX-JRN-007. Standalone restaurant first operation

| Field | Record |
| --- | --- |
| Actors | Restaurant manager, server |
| Trigger | Restaurant workspace activated |
| Preconditions | Configuration 2. Outlet and menu items present |
| Inputs | Check, items, settlement |
| Steps | Open check. Send items if the operating mode uses send. Settle the check |
| Validation | Hotel modules remain inactive. Hold, send, void, and refund keep the accepted restaurant rules |
| States | Check open to settled |
| Permissions | Server operates. Manager handles exception if the policy requires it |
| Dependencies | DEP-0095 |
| Blocked | Outlet missing; POS inactive |
| Recovery | Complete master data or activate the missing module |
| Outcome | First restaurant check settled |

## PX-JRN-008. Hotel first operation

| Field | Record |
| --- | --- |
| Actors | Front desk, housekeeping if readiness is required |
| Trigger | Hotel workspace activated |
| Preconditions | Configuration 3. Property, room, and guest identity present |
| Inputs | Reservation and arrival |
| Steps | Create reservation. Assign room. Check in only if the property readiness rule is satisfied or an authorized continuation is recorded |
| Validation | Room states stay distinct. Checkout is not room release. Open HRS-DEC-001 is not settled |
| States | Reservation to in-house, or blocked arrival |
| Permissions | Front desk checks in. Housekeeping changes room condition |
| Dependencies | Property and room context |
| Blocked | No room; required readiness unmet and no authorized continuation |
| Recovery | Assign another room or record the authorized continuation if the later policy allows it |
| Outcome | First stay checked in, or a named block |

## PX-JRN-009. Software company first operation

| Field | Record |
| --- | --- |
| Actors | Software company administrator, team member |
| Trigger | Software-company workspace activated |
| Preconditions | Configuration 4. At least one eligible member |
| Inputs | Task title, assignee, business context |
| Steps | Create task. Assign eligible member. Member completes the task |
| Validation | Assignee must belong to the business and be Active |
| States | Task open to complete |
| Permissions | Administrator or permitted member creates. Assignee completes |
| Dependencies | DEP-0006 through DEP-0008 |
| Blocked | Assignee outside the business; Task Management inactive |
| Recovery | Reassign to an eligible member |
| Outcome | First task completed. WF-00018 |

## PX-JRN-010. One tenant with hotel, restaurant, and software company

| Field | Record |
| --- | --- |
| Actors | Tenant administrator, three business administrators |
| Trigger | Customer operates three business types |
| Preconditions | PX-JRN-002 complete. Entitlement covers the three businesses |
| Inputs | Three business units, three workspaces, separate memberships |
| Steps | Create each business. Activate each workspace. Complete PX-JRN-008, PX-JRN-007, and PX-JRN-009 in their own workspaces |
| Validation | Switching business shows the active business and workspace. Modules of one business do not appear in another |
| States | Each workspace Active independently |
| Permissions | Business roles stay inside their business unless MBD-004 later allows a cross-business role |
| Dependencies | WF-00152, FEAT-00217 |
| Blocked | Cross-business room charge if HRS-DEC-008 remains unresolved and the businesses are separate |
| Recovery | Keep the businesses separate. Do not invent a cross-business charge |
| Outcome | Three first operations completed inside one tenant |

## PX-JRN-011. Existing customer adds a business or module

| Field | Record |
| --- | --- |
| Actors | Tenant administrator |
| Trigger | Active customer requests another business or a new module |
| Preconditions | Tenant Active. Additional entitlement recorded if required |
| Inputs | New business type or module selection |
| Steps | Create the business or select the module. Run dependency and readiness checks. Activate the new scope |
| Validation | Existing workspaces keep their template version and records |
| States | New business Draft to Operational. New module inactive to active |
| Permissions | Tenant administrator |
| Dependencies | XWF-0004, PX-DEP-005 |
| Blocked | Missing entitlement or dependency |
| Recovery | Leave the existing operation running. Correct the new scope |
| Outcome | New business or module completes its first operation without rewriting the old workspace |

## PX-JRN-012. Suspension, deactivation, and recovery

| Field | Record |
| --- | --- |
| Actors | Tenant administrator, affected user |
| Trigger | Access must stop or a credential is lost |
| Preconditions | User Active or Suspended |
| Inputs | Reason, and reassignment if the user owns unresolved work |
| Steps | Suspend or deactivate. Block new work. Retain history. Reinvite or recover when allowed |
| Validation | Deactivation blocked while unresolved ownership remains |
| States | Active to Suspended to Active, or Active to Deactivated |
| Permissions | Administrator changes status. User completes recovery |
| Dependencies | MOD-048, MOD-053 |
| Blocked | Unresolved ownership; customer Disabled |
| Recovery | Reassign ownership, then deactivate. Resend invitation after expiry |
| Outcome | Access stopped or restored. Historical records remain |

## PX-JRN-013. Purchase to stock, if those modules are active

| Field | Record |
| --- | --- |
| Actors | Buyer, receiver |
| Trigger | Business needs stock |
| Preconditions | MOD-041 and MOD-042 active |
| Inputs | Supplier, items, quantities |
| Steps | Confirm purchase order. Receive goods. Validate receipt |
| Validation | Stock does not increase on confirmation alone |
| States | Order confirmed. Receipt done. Stock updated |
| Permissions | Buyer orders. Receiver validates receipt |
| Dependencies | PX-DEP-004 |
| Blocked | Inventory inactive when stock tracking is required |
| Recovery | Record the receipt later. Do not treat the order as stock |
| Outcome | Received quantity matches the accepted receipt |
