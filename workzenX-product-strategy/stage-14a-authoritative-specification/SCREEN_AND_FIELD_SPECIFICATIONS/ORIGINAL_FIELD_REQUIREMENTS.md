# Original field requirements

Date: 2026-12-24
Each row restates the original stakeholder field obligation. Server validation repeats the client rule.
Original permission codes are preserved. Proposed codes are not used here.

## ORG-0011

- Original obligation: text: Short free text. Web Ant Design Input. Mobile TextFormField.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0012

- Original obligation: textarea: Descriptions, notes, and reasons. Web TextArea. Mobile multiline field.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0013

- Original obligation: number/decimal: Quantity, score, or reading. Decimal rules are server-side.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0014

- Original obligation: select: Controlled enumeration or reference.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0015

- Original obligation: remote select: Server-filtered site, employee, asset, or reference data.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0016

- Original obligation: multi-select: Assignees, roles, scopes, or participants.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0017

- Original obligation: date/datetime: Store UTC. Display the user or site timezone.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0018

- Original obligation: switch: Boolean configuration.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0019

- Original obligation: upload: Evidence or document. File policy applies. Mobile camera, gallery, or file picker.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0020

- Original obligation: scanner: Resolve public asset or location identifiers. Mobile QR or barcode scanner.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0021

- Original obligation: workflow action: Never an editable arbitrary status dropdown. Web button or modal. Mobile bottom action sheet.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0022

- Original obligation: dynamic checklist: Required responses are enforced before the transition.
- Functional rule: the field uses this type. The server repeats the type and range check. A workflow action is a command, not a free status edit.
- Architecture note: named widget libraries in the original text are not approved. AR-DEC-004.

## ORG-0068 email

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: email
- Type: email
- Required rule: Yes
- Original obligation: email: Normalize. Unique according to the identity model.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0069 display_name

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: display_name
- Type: text
- Required rule: Yes
- Original obligation: display_name: Name shown in the interface.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0070 employee_id

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: employee_id
- Type: remote select
- Required rule: No
- Original obligation: employee_id: Optional employee link. Must belong to the tenant.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0071 roles

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: roles
- Type: multi-select
- Required rule: Yes
- Original obligation: roles: Only roles the administrator can grant.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0072 scope_type

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: scope_type
- Type: select
- Required rule: Yes
- Original obligation: scope_type: OWN, TEAM, DEPARTMENT, SITE, or COMPANY. SYSTEM is platform only.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0073 scope_ids

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: scope_ids
- Type: multi-select
- Required rule: Conditional
- Original obligation: scope_ids: Required for a non-company scoped assignment.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0074 status

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: status
- Type: workflow
- Required rule: Yes
- Original obligation: status: ACTIVE, INVITED, SUSPENDED, and related account states.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0075 send_invite

- PDF page: 5-6
- Actor: Company Admin
- Module: MOD-048
- Permission: core.user.create
- Field: send_invite
- Type: switch
- Required rule: No
- Original obligation: send_invite: Send the onboarding email.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0078 site_code

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: site_code
- Type: text
- Required rule: Yes
- Original obligation: site_code: Tenant-unique site or property code.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0079 name

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: name
- Type: text
- Required rule: Yes
- Original obligation: name: Property or site display name.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0080 timezone

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: timezone
- Type: select
- Required rule: Yes
- Original obligation: timezone: IANA timezone used for operations.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0081 currency

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: currency
- Type: select
- Required rule: No
- Original obligation: currency: Default operational currency.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0082 address

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: address
- Type: textarea
- Required rule: No
- Original obligation: address: Site address.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0083 location_parent_id

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: location_parent_id
- Type: tree select
- Required rule: Conditional
- Original obligation: location_parent_id: Building, floor, or zone parent. No cycles.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0084 location_type

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: location_type
- Type: select
- Required rule: Conditional
- Original obligation: location_type: BUILDING, FLOOR, ZONE, ROOM, SPACE, and similar.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0085 is_active

- PDF page: 7
- Actor: Company Admin
- Module: MOD-050
- Permission: core.tenant.configure
- Field: is_active
- Type: switch
- Required rule: Yes
- Original obligation: is_active: Availability for new transactions.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0137 employee_no

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: employee_no
- Type: text
- Required rule: Yes
- Original obligation: employee_no: Tenant-unique workforce identifier. Uppercase or normalize if policy requires.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0138 first_name

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: first_name
- Type: text
- Required rule: Yes
- Original obligation: first_name: Maximum 100.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0139 last_name

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: last_name
- Type: text
- Required rule: No
- Original obligation: last_name: Maximum 100.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0140 work_email

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: work_email
- Type: email
- Required rule: No
- Original obligation: work_email: Valid email. Uniqueness follows policy.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0141 work_phone

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: work_phone
- Type: phone
- Required rule: No
- Original obligation: work_phone: Normalize.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0142 employment_type

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: employment_type
- Type: select
- Required rule: Yes
- Original obligation: employment_type: FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0143 employment_status

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: employment_status
- Type: select/workflow
- Required rule: Yes
- Original obligation: employment_status: PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED. Status changes may require an action.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0144 job_title

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: job_title
- Type: text
- Required rule: No
- Original obligation: job_title: Current role or title.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0145 primary_site_id

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: primary_site_id
- Type: remote select
- Required rule: No
- Original obligation: primary_site_id: Scoped primary work site.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0146 department_id

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: department_id
- Type: remote select
- Required rule: No
- Original obligation: department_id: Must belong to the tenant or site.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0147 team_id

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: team_id
- Type: remote select
- Required rule: No
- Original obligation: team_id: Must belong to the department if configured.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0148 manager_employee_id

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: manager_employee_id
- Type: remote select
- Required rule: No
- Original obligation: manager_employee_id: No self-reference or cycle.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0149 hire_date

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: hire_date
- Type: date
- Required rule: No
- Original obligation: hire_date: Employment start date.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0150 termination_date

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: termination_date
- Type: date
- Required rule: Conditional
- Original obligation: termination_date: Cannot precede hire date.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0151 attendance_required

- PDF page: 10-11
- Actor: HR / Workforce Admin
- Module: MOD-029
- Permission: workforce.employee.update
- Field: attendance_required
- Type: switch
- Required rule: No
- Original obligation: attendance_required: Default true. Whether attendance rules apply.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0154 correction_id

- PDF page: 12
- Actor: HR / Workforce Admin
- Module: MOD-031
- Permission: attendance.correction.approve
- Field: correction_id
- Type: reference
- Required rule: Yes
- Original obligation: correction_id: Employee-submitted correction request.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0155 decision

- PDF page: 12
- Actor: HR / Workforce Admin
- Module: MOD-031
- Permission: attendance.correction.approve
- Field: decision
- Type: segmented
- Required rule: Yes
- Original obligation: decision: APPROVE or REJECT.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0156 comment

- PDF page: 12
- Actor: HR / Workforce Admin
- Module: MOD-031
- Permission: attendance.correction.approve
- Field: comment
- Type: textarea
- Required rule: Conditional
- Original obligation: comment: Required on rejection.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0157 approved_value

- PDF page: 12
- Actor: HR / Workforce Admin
- Module: MOD-031
- Permission: attendance.correction.approve
- Field: approved_value
- Type: datetime/action
- Required rule: Conditional
- Original obligation: approved_value: Final corrected timestamp or event where policy permits. Audit before and after.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0174 event_type

- PDF page: 14-15
- Actor: Employee
- Module: MOD-031
- Permission: attendance.clock.execute
- Field: event_type
- Type: enum
- Required rule: Yes
- Original obligation: event_type: CLOCK_IN, CLOCK_OUT, BREAK_START, BREAK_END. The action button determines the event. Do not expose an arbitrary final sequence.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0175 occurred_at

- PDF page: 14-15
- Actor: Employee
- Module: MOD-031
- Permission: attendance.clock.execute
- Field: occurred_at
- Type: datetime
- Required rule: Yes
- Original obligation: occurred_at: Prefer server time. Offline may send device time plus sync metadata. Server validates policy and drift.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0176 source

- PDF page: 14-15
- Actor: Employee
- Module: MOD-031
- Permission: attendance.clock.execute
- Field: source
- Type: enum
- Required rule: Yes
- Original obligation: source: MOBILE, QR, BIOMETRIC, NFC, KIOSK, MANUAL, API. Set by a trusted client or integration.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0177 site_id

- PDF page: 14-15
- Actor: Employee
- Module: MOD-031
- Permission: attendance.clock.execute
- Field: site_id
- Type: select
- Required rule: Conditional
- Original obligation: site_id: Must be a permitted site.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0178 latitude

- PDF page: 14-15
- Actor: Employee
- Module: MOD-031
- Permission: attendance.clock.execute
- Field: latitude
- Type: decimal
- Required rule: Conditional
- Original obligation: latitude: Captured only where geofence or location policy is enabled. Range -90 to 90.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0179 longitude

- PDF page: 14-15
- Actor: Employee
- Module: MOD-031
- Permission: attendance.clock.execute
- Field: longitude
- Type: decimal
- Required rule: Conditional
- Original obligation: longitude: Captured only where geofence or location policy is enabled. Range -180 to 180.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0180 device_id

- PDF page: 14-15
- Actor: Employee
- Module: MOD-031
- Permission: attendance.clock.execute
- Field: device_id
- Type: string
- Required rule: Conditional
- Original obligation: device_id: Registered mobile, kiosk, or device reference. Never trust as sole identity.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0183 title

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: title
- Type: text
- Required rule: Yes
- Original obligation: title: Maximum 220.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0184 description

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: description
- Type: textarea
- Required rule: No
- Original obligation: description: Sanitize rich or plain text.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0185 site_id

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: site_id
- Type: remote select
- Required rule: Conditional
- Original obligation: site_id: Scoped operational site.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0186 department_id

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: department_id
- Type: remote select
- Required rule: No
- Original obligation: department_id: Must belong to the selected site or tenant.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0187 priority

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: priority
- Type: select
- Required rule: Yes
- Original obligation: priority: LOW, MEDIUM, HIGH, CRITICAL. Default MEDIUM.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0188 assignee_employee_ids

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: assignee_employee_ids
- Type: multi-select
- Required rule: Conditional
- Original obligation: assignee_employee_ids: Active and in scope.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0189 starts_at

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: starts_at
- Type: datetime
- Required rule: No
- Original obligation: starts_at: UTC storage.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0190 due_at

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: due_at
- Type: datetime
- Required rule: No
- Original obligation: due_at: Must be greater than or equal to starts_at.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0191 requires_verification

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: requires_verification
- Type: switch
- Required rule: No
- Original obligation: requires_verification: Default false.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0192 checklist

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: checklist
- Type: dynamic checklist
- Required rule: Conditional
- Original obligation: checklist: Required items must pass before completion.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0193 attachments

- PDF page: 16
- Actor: Employee
- Module: MOD-023
- Permission: tasks.task.execute
- Field: attachments
- Type: upload
- Required rule: Conditional
- Original obligation: attachments: File policy applies.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0196 category_id

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: category_id
- Type: remote select
- Required rule: Yes
- Original obligation: category_id: Active category such as electrical, plumbing, HVAC, cleaning, or general.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0197 title

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: title
- Type: text
- Required rule: Yes
- Original obligation: title: Maximum 220.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0198 description

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: description
- Type: textarea
- Required rule: Yes
- Original obligation: description: Observed issue and useful context.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0199 site_id

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: site_id
- Type: remote select
- Required rule: Yes
- Original obligation: site_id: Scoped affected site.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0200 location_id

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: location_id
- Type: tree select
- Required rule: Yes
- Original obligation: location_id: Must belong to the site.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0201 asset_id

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: asset_id
- Type: remote select
- Required rule: No
- Original obligation: asset_id: Must be at a compatible site or location.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0202 priority

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: priority
- Type: select
- Required rule: Yes
- Original obligation: priority: Requested urgency. Triage may recalculate it.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0203 attachments

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: attachments
- Type: upload
- Required rule: No
- Original obligation: attachments: Photos or documents.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0204 preferred_contact

- PDF page: 17
- Actor: Employee
- Module: MOD-027
- Permission: facility.request.create
- Field: preferred_contact
- Type: text
- Required rule: No
- Original obligation: preferred_contact: Avoid unnecessary personal information.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0229 assignment_id

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: assignment_id
- Type: hidden/reference
- Required rule: Yes
- Original obligation: assignment_id: Must be assigned to the user or team.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0230 action

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: action
- Type: action
- Required rule: Yes
- Original obligation: action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0231 checklist_responses

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: checklist_responses
- Type: dynamic checklist
- Required rule: Yes
- Original obligation: checklist_responses: Required items are mandatory.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0232 linen_usage

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: linen_usage
- Type: repeatable rows
- Required rule: No
- Original obligation: linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0233 amenity_usage

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: amenity_usage
- Type: repeatable rows
- Required rule: No
- Original obligation: amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0234 minibar_notes

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: minibar_notes
- Type: textarea/repeatable
- Required rule: No
- Original obligation: minibar_notes: Depends on hotel setup.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0235 issue_found

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: issue_found
- Type: switch
- Required rule: No
- Original obligation: issue_found: If true, issue details are required.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0236 issue_category

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: issue_category
- Type: select
- Required rule: Conditional
- Original obligation: issue_category: Required when issue_found.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0237 issue_description

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: issue_description
- Type: textarea
- Required rule: Conditional
- Original obligation: issue_description: Required when issue_found.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0238 evidence

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: evidence
- Type: camera/upload
- Required rule: Conditional
- Original obligation: evidence: Configured by checklist or policy.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0239 notes

- PDF page: 20-21
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.cleaning.execute
- Field: notes
- Type: textarea
- Required rule: No
- Original obligation: notes: Operational notes for the supervisor.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0241 room_id

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: room_id
- Type: select
- Required rule: Yes
- Original obligation: room_id: Site scoped.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0242 found_at

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: found_at
- Type: datetime
- Required rule: Yes
- Original obligation: found_at: Date and time the item was found.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0243 item_category

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: item_category
- Type: select
- Required rule: Yes
- Original obligation: item_category: Item category.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0244 description

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: description
- Type: textarea
- Required rule: Yes
- Original obligation: description: Identifying description without unnecessary sensitive details.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0245 found_by

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: found_by
- Type: readonly
- Required rule: Yes
- Original obligation: found_by: Server derives the employee when possible.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0246 storage_location

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: storage_location
- Type: select/text
- Required rule: Yes
- Original obligation: storage_location: Secure handover or storage point.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0247 photo

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: photo
- Type: camera/upload
- Required rule: No
- Original obligation: photo: Optional item photo.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0248 status

- PDF page: 22
- Actor: Housekeeping Staff
- Module: MOD-006
- Permission: housekeeping.lost_found.create
- Field: status
- Type: workflow
- Required rule: System
- Original obligation: status: FOUND, STORED, CLAIMED, RETURNED, DISPOSED. Changed by actions.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0270 service_date

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: service_date
- Type: date
- Required rule: Yes
- Original obligation: service_date: Operational cleaning date.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0271 room_ids

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: room_ids
- Type: multi-select
- Required rule: Yes
- Original obligation: room_ids: Only eligible rooms from the current queue.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0272 service_type

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: service_type
- Type: select
- Required rule: Yes
- Original obligation: service_type: CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN, and similar.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0273 employee_id

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: employee_id
- Type: remote select
- Required rule: Conditional
- Original obligation: employee_id: Active, available, and in scope.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0274 team_id

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: team_id
- Type: remote select
- Required rule: Conditional
- Original obligation: team_id: Employee or team required.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0275 priority

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: priority
- Type: select
- Required rule: Yes
- Original obligation: priority: LOW, MEDIUM, HIGH, CRITICAL.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0276 expected_start_at

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: expected_start_at
- Type: datetime
- Required rule: No
- Original obligation: expected_start_at: Planning time.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0277 notes

- PDF page: 24-25
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.assignment.assign
- Field: notes
- Type: textarea
- Required rule: No
- Original obligation: notes: Special operational notes.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0279 assignment_id

- PDF page: 26
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.inspection.verify
- Field: assignment_id
- Type: reference
- Required rule: Yes
- Original obligation: assignment_id: Must be pending inspection.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0280 result

- PDF page: 26
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.inspection.verify
- Field: result
- Type: segmented/select
- Required rule: Yes
- Original obligation: result: PASS, FAIL, or REWORK.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0281 score

- PDF page: 26
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.inspection.verify
- Field: score
- Type: number
- Required rule: No
- Original obligation: score: 0 to 100.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0282 checklist_results

- PDF page: 26
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.inspection.verify
- Field: checklist_results
- Type: dynamic checklist
- Required rule: Conditional
- Original obligation: checklist_results: Configured required items.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0283 notes

- PDF page: 26
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.inspection.verify
- Field: notes
- Type: textarea
- Required rule: Conditional
- Original obligation: notes: Required for fail or rework.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0284 evidence

- PDF page: 26
- Actor: Housekeeping Supervisor
- Module: MOD-006
- Permission: housekeeping.inspection.verify
- Field: evidence
- Type: camera/upload
- Required rule: No
- Original obligation: evidence: Inspection photos.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0301 work_order_id

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: work_order_id
- Type: reference
- Required rule: Yes
- Original obligation: work_order_id: Assigned work order.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0302 action

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: action
- Type: action
- Required rule: Yes
- Original obligation: action: ACCEPT, ARRIVE, START, HOLD, RESUME, SUBMIT_COMPLETE. State validated.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0303 checklist_responses

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: checklist_responses
- Type: dynamic checklist
- Required rule: Conditional
- Original obligation: checklist_responses: Required items enforced.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0304 time_log

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: time_log
- Type: timer/action
- Required rule: Conditional
- Original obligation: time_log: Work, break, or travel time where configured. No overlapping invalid logs.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0305 parts

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: parts
- Type: repeatable rows
- Required rule: No
- Original obligation: parts: Item, quantity, unit, optional cost reference. Quantity greater than zero.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0306 resolution

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: resolution
- Type: textarea
- Required rule: Conditional
- Original obligation: resolution: Required on completion.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0307 hold_reason

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: hold_reason
- Type: select/textarea
- Required rule: Conditional
- Original obligation: hold_reason: Required for HOLD.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0308 photos

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-027
- Permission: facility.work_order.execute
- Field: photos
- Type: camera/upload
- Required rule: Conditional
- Original obligation: photos: Policy dependent.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0309 meter_reading

- PDF page: 27-28
- Actor: Facility Technician
- Module: MOD-028
- Permission: facility.work_order.execute
- Field: meter_reading
- Type: number
- Required rule: No
- Original obligation: meter_reading: Optional asset meter reading. Monotonic rules if applicable.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0311 scan_value

- PDF page: 29
- Actor: Facility Technician
- Module: MOD-028
- Permission: assets.asset.view
- Field: scan_value
- Type: scanner
- Required rule: Yes
- Original obligation: scan_value: Resolve the public asset code on the server.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0312 site_context

- PDF page: 29
- Actor: Facility Technician
- Module: MOD-028
- Permission: assets.asset.view
- Field: site_context
- Type: hidden
- Required rule: Yes
- Original obligation: site_context: Current site narrows and validates the scan.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0313 manual_code

- PDF page: 29
- Actor: Facility Technician
- Module: MOD-028
- Permission: assets.asset.view
- Field: manual_code
- Type: text
- Required rule: No
- Original obligation: manual_code: Fallback if the scanner is unavailable.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0332 request_id

- PDF page: 30-31
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.request.manage
- Field: request_id
- Type: reference
- Required rule: Yes
- Original obligation: request_id: Incoming service request.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0333 category_id

- PDF page: 30-31
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.request.manage
- Field: category_id
- Type: select
- Required rule: Yes
- Original obligation: category_id: Final service classification.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0334 priority

- PDF page: 30-31
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.request.manage
- Field: priority
- Type: select
- Required rule: Yes
- Original obligation: priority: Operational priority.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0335 sla_policy_id

- PDF page: 30-31
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.request.manage
- Field: sla_policy_id
- Type: select
- Required rule: Conditional
- Original obligation: sla_policy_id: Derived if configured. Applicable response and resolution policy.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0336 team_id

- PDF page: 30-31
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.request.manage
- Field: team_id
- Type: select
- Required rule: No
- Original obligation: team_id: Responsible facility team.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0337 decision

- PDF page: 30-31
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.request.manage
- Field: decision
- Type: action
- Required rule: Yes
- Original obligation: decision: APPROVE, REJECT, or CONVERT.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0338 reason

- PDF page: 30-31
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.request.manage
- Field: reason
- Type: textarea
- Required rule: Conditional
- Original obligation: reason: Required for rejection.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0340 employee_id

- PDF page: 32
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.work_order.verify
- Field: employee_id
- Type: select
- Required rule: Conditional
- Original obligation: employee_id: Active and available technician.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0341 team_id

- PDF page: 32
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.work_order.verify
- Field: team_id
- Type: select
- Required rule: Conditional
- Original obligation: team_id: Employee or team.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0342 planned_start_at

- PDF page: 32
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.work_order.verify
- Field: planned_start_at
- Type: datetime
- Required rule: No
- Original obligation: planned_start_at: Scheduled work start.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0343 planned_end_at

- PDF page: 32
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.work_order.verify
- Field: planned_end_at
- Type: datetime
- Required rule: No
- Original obligation: planned_end_at: Must be greater than or equal to start.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0344 verification_result

- PDF page: 32
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.work_order.verify
- Field: verification_result
- Type: segmented
- Required rule: Conditional
- Original obligation: verification_result: PASS or REWORK. Only after completion submission.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0345 verification_notes

- PDF page: 32
- Actor: Facility Supervisor / Manager
- Module: MOD-027
- Permission: facility.work_order.verify
- Field: verification_notes
- Type: textarea
- Required rule: Conditional
- Original obligation: verification_notes: Required for rework.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0355 title

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: title
- Type: text
- Required rule: Yes
- Original obligation: title: Purpose or name.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0356 description

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: description
- Type: textarea
- Required rule: No
- Original obligation: description: Context or agenda summary.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0357 starts_at

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: starts_at
- Type: datetime
- Required rule: Yes
- Original obligation: starts_at: Meeting start.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0358 ends_at

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: ends_at
- Type: datetime
- Required rule: Yes
- Original obligation: ends_at: Must be after start.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0359 timezone

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: timezone
- Type: select/text
- Required rule: Yes
- Original obligation: timezone: Display and interpretation timezone.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0360 participants

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: participants
- Type: multi-select
- Required rule: Yes
- Original obligation: participants: Employees, users, or approved external participants.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0361 location_id

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: location_id
- Type: select
- Required rule: No
- Original obligation: location_id: Physical resource. Conflict checked.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0362 virtual_meeting_url

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: virtual_meeting_url
- Type: url
- Required rule: No
- Original obligation: virtual_meeting_url: Online meeting link.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0363 agenda_items

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: agenda_items
- Type: repeatable
- Required rule: No
- Original obligation: agenda_items: Ordered agenda entries.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0364 attachments

- PDF page: 33-34
- Actor: Meeting Organizer / Manager
- Module: No canonical module. See AR-DEC-005 where the obligation is meetings.
- Permission: meetings.meeting.create
- Field: attachments
- Type: upload
- Required rule: No
- Original obligation: attachments: Meeting files.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0368 request_id

- PDF page: 35
- Actor: Approver / Verifier
- Module: MOD-051
- Permission: *.approve
- Field: request_id
- Type: reference
- Required rule: Yes
- Original obligation: request_id: Workflow request.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0369 decision

- PDF page: 35
- Actor: Approver / Verifier
- Module: MOD-051
- Permission: *.approve
- Field: decision
- Type: segmented
- Required rule: Yes
- Original obligation: decision: APPROVE or REJECT.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0370 comment

- PDF page: 35
- Actor: Approver / Verifier
- Module: MOD-051
- Permission: *.approve
- Field: comment
- Type: textarea
- Required rule: Conditional
- Original obligation: comment: Required for rejection or configured approvals.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0371 attachments

- PDF page: 35
- Actor: Approver / Verifier
- Module: MOD-051
- Permission: *.approve
- Field: attachments
- Type: upload
- Required rule: No
- Original obligation: attachments: Optional decision evidence.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0390 name

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: name
- Type: text
- Required rule: Yes
- Original obligation: name: Friendly tenant-specific name.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0391 integration_type

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: integration_type
- Type: select
- Required rule: Yes
- Original obligation: integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0392 connection_method

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: connection_method
- Type: select
- Required rule: Yes
- Original obligation: connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0393 base_url

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: base_url
- Type: url
- Required rule: Conditional
- Original obligation: base_url: Allowlist and SSRF protection on the server.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0394 auth_type

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: auth_type
- Type: select
- Required rule: Yes
- Original obligation: auth_type: OAuth2, API key, basic, or custom supported type.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0395 credentials

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: credentials
- Type: sensitive fields
- Required rule: Conditional
- Original obligation: credentials: Encrypt and store on the server. Never return plaintext.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0396 scopes

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: scopes
- Type: multi-select
- Required rule: Yes
- Original obligation: scopes: Least-privilege workzenX API scopes.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0397 enabled

- PDF page: 37-38
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.integration.configure
- Field: enabled
- Type: switch
- Required rule: Yes
- Original obligation: enabled: Only after test success.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0399 url

- PDF page: 39
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.webhook.manage
- Field: url
- Type: url
- Required rule: Yes
- Original obligation: url: HTTPS callback. SSRF and domain validation.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0400 events

- PDF page: 39
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.webhook.manage
- Field: events
- Type: multi-select
- Required rule: Yes
- Original obligation: events: Allowed outbound event names.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0401 signing_secret

- PDF page: 39
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.webhook.manage
- Field: signing_secret
- Type: secret
- Required rule: System
- Original obligation: signing_secret: Generated and rotatable. Show once. Hash or encrypt on the server.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0402 is_active

- PDF page: 39
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.webhook.manage
- Field: is_active
- Type: switch
- Required rule: Yes
- Original obligation: is_active: Delivery enabled.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0403 retry_policy

- PDF page: 39
- Actor: Integration Admin / Developer
- Module: MOD-054
- Permission: connect.webhook.manage
- Field: retry_policy
- Type: select
- Required rule: No
- Original obligation: retry_policy: Configured retry and backoff policy.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0420 date_range

- PDF page: 41-42
- Actor: Security / Audit Admin
- Module: MOD-053
- Permission: audit.view
- Field: date_range
- Type: date range
- Required rule: No
- Original obligation: date_range: Audit time window.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0421 actor

- PDF page: 41-42
- Actor: Security / Audit Admin
- Module: MOD-053
- Permission: audit.view
- Field: actor
- Type: search/select
- Required rule: No
- Original obligation: actor: User, API client, or integration.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0422 action

- PDF page: 41-42
- Actor: Security / Audit Admin
- Module: MOD-053
- Permission: audit.view
- Field: action
- Type: select
- Required rule: No
- Original obligation: action: Audited action type.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0423 module

- PDF page: 41-42
- Actor: Security / Audit Admin
- Module: MOD-053
- Permission: audit.view
- Field: module
- Type: select
- Required rule: No
- Original obligation: module: Source module.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0424 target

- PDF page: 41-42
- Actor: Security / Audit Admin
- Module: MOD-053
- Permission: audit.view
- Field: target
- Type: text
- Required rule: No
- Original obligation: target: Entity type, identifier, or reference.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0425 site_id

- PDF page: 41-42
- Actor: Security / Audit Admin
- Module: MOD-053
- Permission: audit.view
- Field: site_id
- Type: select
- Required rule: No
- Original obligation: site_id: Scoped site.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

## ORG-0426 request_id

- PDF page: 41-42
- Actor: Security / Audit Admin
- Module: MOD-053
- Permission: audit.view
- Field: request_id
- Type: text
- Required rule: No
- Original obligation: request_id: Trace identifier from the API request.
- Screen behavior: The create or edit form shows this field. The list and detail view show the stored value when the caller is in scope. An invalid value is refused and the prior record is unchanged. Empty and error states explain the missing or invalid field.
- Web and mobile: The same field rule applies on web and on mobile where the original activity names a mobile channel.

# Feature input specifications where the original guide has no field table

## MOD-013 Customer relationship management

- FEAT-00001 Create and maintain a customer profile. 8. Input fields and data types: Inputs for FEAT-00001 are the values required to perform this requirement: The system shall create and maintain a customer profile.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00109 Unify guest profiles across outlets. 8. Input fields and data types: Inputs for FEAT-00109 are the values required to perform this requirement: The system shall unify guest profiles across outlets.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00121 Create and customize a CRM pipeline. 8. Input fields and data types: Inputs for FEAT-00121 are the values required to perform this requirement: The system shall allow an authorized user to create and customize a CRM pipeline.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00125 Apply a group guest-profile hierarchy. 8. Input fields and data types: Inputs for FEAT-00125 are the values required to perform this requirement: The system shall apply a group guest-profile hierarchy.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00392 Record a suspected duplicate profile. 8. Input fields and data types: Inputs for FEAT-00392 are the values required to perform this requirement: The system shall record a suspected duplicate customer profile.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00393 Create a sales opportunity. 8. Input fields and data types: Inputs for FEAT-00393 are the values required to perform this requirement: The system shall allow an authorized user to create a sales opportunity in a pipeline.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00394 Record a sales activity. 8. Input fields and data types: Inputs for FEAT-00394 are the values required to perform this requirement: The system shall record a sales activity against an opportunity or profile.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-003 Reservation management

- FEAT-00002 Search availability and create a reservation. 8. Input fields and data types: property, guest name, arrival, departure, room type, adult count, booking source.
- FEAT-00003 Cancel or reinstate a reservation. 8. Input fields and data types: reservation, cancellation reason.
- FEAT-00004 Create and manage group blocks. 8. Input fields and data types: Inputs for FEAT-00004 are the values required to perform this requirement: The system shall allow an authorized user to create and manage a group block.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00037 Book a member rate or multi-leg stay. 8. Input fields and data types: Inputs for FEAT-00037 are the values required to perform this requirement: The system shall allow an authorized user to book a member rate or a multi-leg stay.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00063 Create a walk-in reservation. 8. Input fields and data types: guest, room type, departure date, property.
- FEAT-00091 Create a split-stay reservation. 8. Input fields and data types: Inputs for FEAT-00091 are the values required to perform this requirement: The system shall allow an authorized user to create a split-stay reservation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00092 Create a rate plan. 8. Input fields and data types: Inputs for FEAT-00092 are the values required to perform this requirement: The system shall allow an authorized user to create a rate plan.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00093 Issue a booking confirmation. 8. Input fields and data types: reservation identifier.
- FEAT-00176 Book a multi-leg stay. 8. Input fields and data types: Inputs for FEAT-00176 are the values required to perform this requirement: The system shall allow an authorized user to book a multi-leg stay.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00275 Create a corporate reservation. 8. Input fields and data types: Inputs for FEAT-00275 are the values required to perform this requirement: The system shall allow an authorized user to create a corporate reservation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00276 Modify a reservation. 8. Input fields and data types: changed fields, reservation version.
- FEAT-00277 Record a reservation deposit or guarantee. 8. Input fields and data types: guarantee type, amount, currency, reference.
- FEAT-00278 Process a no-show. 8. Input fields and data types: reservation, reason.
- FEAT-00279 Place a reservation on a waiting list. 8. Input fields and data types: Inputs for FEAT-00279 are the values required to perform this requirement: The system shall allow an authorized user to place a request on a waiting list when availability is absent.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00280 Schedule arrival and departure. 8. Input fields and data types: expected arrival time, expected departure time.
- FEAT-00281 Record booking source and guest details. 8. Input fields and data types: guest name, contact needed for the stay, booking source.
- FEAT-00282 Select a room type during booking. 8. Input fields and data types: room type identifier.
- FEAT-00283 Apply group overbooking and sell-limit policy. 8. Input fields and data types: Inputs for FEAT-00283 are the values required to perform this requirement: The system shall apply overbooking and sell-limit policy to group inventory.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00284 Attach a package to a rate plan. 8. Input fields and data types: Inputs for FEAT-00284 are the values required to perform this requirement: The system shall allow an authorized user to attach a package to a rate plan.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00285 Produce reservation reports. 8. Input fields and data types: Inputs for FEAT-00285 are the values required to perform this requirement: The system shall produce reservation reports for the selected property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-002 Room management

- FEAT-00005 View the room diary and assign rooms. 8. Input fields and data types: reservation, room identifier.
- FEAT-00008 Review and update room status. 8. Input fields and data types: room, requested condition when updating.
- FEAT-00044 Take a room out of order or out of service. 8. Input fields and data types: room, restriction type out of order or out of service, reason, start, expected return.
- FEAT-00066 Set availability, restrictions, and sell limits. 8. Input fields and data types: Inputs for FEAT-00066 are the values required to perform this requirement: The system shall allow an authorized user to set availability, restrictions, and sell limits for a property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00159 Take a room out of service. 8. Input fields and data types: room, reason, expected return.
- FEAT-00164 Place a room on hold. 8. Input fields and data types: Inputs for FEAT-00164 are the values required to perform this requirement: The system shall allow an authorized user to place a room on hold.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00165 Swap or shift assigned rooms. 8. Input fields and data types: Inputs for FEAT-00165 are the values required to perform this requirement: The system shall allow an authorized user to swap or shift assigned rooms.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00166 Move an in-house guest to another room. 8. Input fields and data types: Inputs for FEAT-00166 are the values required to perform this requirement: The system shall allow an authorized user to move an in-house guest to another room.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00167 Batch-assign rooms to arrivals. 8. Input fields and data types: Inputs for FEAT-00167 are the values required to perform this requirement: The system shall allow an authorized user to batch-assign rooms to arrivals.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00177 Review property availability. 8. Input fields and data types: Inputs for FEAT-00177 are the values required to perform this requirement: The system shall allow an authorized user to review property availability.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00190 Maintain sell limits. 8. Input fields and data types: Inputs for FEAT-00190 are the values required to perform this requirement: The system shall allow an authorized user to maintain sell limits.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00191 Apply a temporary room condition. 8. Input fields and data types: Inputs for FEAT-00191 are the values required to perform this requirement: The system shall allow an authorized user to apply a temporary room condition.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00263 Define room types and categories. 8. Input fields and data types: room type code, name, property, occupancy capacity reference.
- FEAT-00264 Maintain physical room inventory. 8. Input fields and data types: room number, room type, property, active flag.
- FEAT-00265 Configure room amenities. 8. Input fields and data types: Inputs for FEAT-00265 are the values required to perform this requirement: The system shall allow an authorized user to configure room amenities.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00266 Set room occupancy capacity. 8. Input fields and data types: Inputs for FEAT-00266 are the values required to perform this requirement: The system shall store occupancy capacity for a room or room type.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00267 Reconcile room occupancy. 8. Input fields and data types: Inputs for FEAT-00267 are the values required to perform this requirement: The system shall reconcile physical occupancy with front-office occupancy.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00268 Record housekeeping status on a room. 8. Input fields and data types: room, condition dirty, clean, inspected, or pickup.
- FEAT-00269 Record a room inspection result. 8. Input fields and data types: room, inspection result, notes.
- FEAT-00270 Apply a maintenance restriction to a room. 8. Input fields and data types: room, work order, reason.
- FEAT-00271 Allocate a room type to a reservation. 8. Input fields and data types: reservation, room type.
- FEAT-00272 Change an assigned room. 8. Input fields and data types: Inputs for FEAT-00272 are the values required to perform this requirement: The system shall allow an authorized user to change an assigned room.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00273 Report room availability. 8. Input fields and data types: Inputs for FEAT-00273 are the values required to perform this requirement: The system shall report room availability for a property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00274 Distinguish sellable availability from physical inventory. 8. Input fields and data types: property, stay dates, room type.

## MOD-004 Front desk and night audit

- FEAT-00006 Check a guest in. 8. Input fields and data types: reservation, assigned room, identity verification status.
- FEAT-00007 Queue an arrival. 8. Input fields and data types: property, arrival date.
- FEAT-00011 Close the business date. 8. Input fields and data types: Inputs for FEAT-00011 are the values required to perform this requirement: The system shall allow an authorized user to close the business date.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00043 Check a guest out. 8. Input fields and data types: stay identifier.
- FEAT-00045 Close a cashier shift. 8. Input fields and data types: Inputs for FEAT-00045 are the values required to perform this requirement: The system shall allow an authorized user to close a cashier shift.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00087 Check out from a departure list or report. 8. Input fields and data types: Inputs for FEAT-00087 are the values required to perform this requirement: The system shall allow an authorized user to check a guest out from a departure list.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00094 Add an accompanying guest. 8. Input fields and data types: Inputs for FEAT-00094 are the values required to perform this requirement: The system shall allow an authorized user to add an accompanying guest to a stay.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00110 Complete mobile or guest self check-in. 8. Input fields and data types: Inputs for FEAT-00110 are the values required to perform this requirement: The system shall allow a guest to complete mobile or self check-in when that channel is enabled.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00160 Flag an arrival for advance check-in. 8. Input fields and data types: Inputs for FEAT-00160 are the values required to perform this requirement: The system shall allow an authorized user to flag an arrival for advance check-in.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00161 Check in multiple arrivals together. 8. Input fields and data types: Inputs for FEAT-00161 are the values required to perform this requirement: The system shall allow an authorized user to check in multiple arrivals together.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00162 Reverse a same-day check-in. 8. Input fields and data types: stay, reason.
- FEAT-00163 Reinstate a checked-out reservation. 8. Input fields and data types: Inputs for FEAT-00163 are the values required to perform this requirement: The system shall allow an authorized user to reinstate a checked-out reservation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00286 Register a guest at arrival. 8. Input fields and data types: reservation, registered guest name, required registration fields configured by the property.
- FEAT-00287 Record identity verification status. 8. Input fields and data types: verification status, method label, time.
- FEAT-00288 Perform early check-in. 8. Input fields and data types: Inputs for FEAT-00288 are the values required to perform this requirement: The system shall allow early check-in when property policy allows it.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00289 Check in a walk-in guest. 8. Input fields and data types: walk-in reservation, assigned room, registration, identity status.
- FEAT-00290 Operate an in-house stay. 8. Input fields and data types: Inputs for FEAT-00290 are the values required to perform this requirement: The system shall allow an authorized user to operate an in-house stay.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00291 Perform late check-out. 8. Input fields and data types: Inputs for FEAT-00291 are the values required to perform this requirement: The system shall allow late check-out when property policy allows it.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00292 Perform express checkout. 8. Input fields and data types: Inputs for FEAT-00292 are the values required to perform this requirement: The system shall allow express checkout when the folio and stay meet the property checkout rules.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00293 Handle a check-out exception. 8. Input fields and data types: stay, exception reason, blocking item.
- FEAT-00294 Change a room during the stay. 8. Input fields and data types: Inputs for FEAT-00294 are the values required to perform this requirement: The system shall allow an authorized user to change the room of an in-house stay.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00295 Open a cashier shift. 8. Input fields and data types: Inputs for FEAT-00295 are the values required to perform this requirement: The system shall allow an authorized cashier to open a cashier shift.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00296 Hand over a front-desk shift. 8. Input fields and data types: Inputs for FEAT-00296 are the values required to perform this requirement: The system shall allow an authorized user to hand over a front-desk shift.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00297 Reconcile reservations and occupancy. 8. Input fields and data types: Inputs for FEAT-00297 are the values required to perform this requirement: The system shall reconcile reservation status with room occupancy before business-date close.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00298 Run night audit checks. 8. Input fields and data types: Inputs for FEAT-00298 are the values required to perform this requirement: The system shall run night audit checks for the property business date.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00299 Advance the business date. 8. Input fields and data types: Inputs for FEAT-00299 are the values required to perform this requirement: The system shall advance the property business date after a successful close.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00300 Record a night-audit exception. 8. Input fields and data types: Inputs for FEAT-00300 are the values required to perform this requirement: The system shall record a night-audit exception.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00301 Produce front-desk operational reports. 8. Input fields and data types: Inputs for FEAT-00301 are the values required to perform this requirement: The system shall produce front-desk operational reports for the property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-006 Housekeeping management

- FEAT-00009 Generate and assign housekeeping tasks. 8. Input fields and data types: room, service date, service type, employee or team, priority.
- FEAT-00017 Assign cleaning jobs and show the housekeeping timeline. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor. service_date (date; required Yes): service_date: Operational cleaning date. room_ids (multi-select; required Yes): room_ids: Only eligible rooms from the current queue. service_type (select; required Yes): service_type: CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN, and similar. employee_id (remote select; required Conditional): employee_id: Active, available, and in scope. team_id (remote select; required Conditional): team_id: Employee or team required. expected_start_at (datetime; required No): expected_start_at: Planning time. notes (textarea; required No): notes: Special operational notes.
- FEAT-00018 Use housekeeping checklists and inspections. 8. Input fields and data types: checklist responses, linen and amenity quantities, issue details when an issue is found, inspection result PASS, FAIL, or REWORK, notes.
- FEAT-00020 Synchronize housekeeping with the property system. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor.
- FEAT-00046 Predict or record cleaning duration. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor.
- FEAT-00047 View housekeeping work above one property. 8. Input fields and data types: service_date (date; required Yes): service_date: Operational cleaning date. room_ids (multi-select; required Yes): room_ids: Only eligible rooms from the current queue. service_type (select; required Yes): service_type: CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN, and similar. employee_id (remote select; required Conditional): employee_id: Active, available, and in scope. team_id (remote select; required Conditional): team_id: Employee or team required. priority (select; required Yes): priority: LOW, MEDIUM, HIGH, CRITICAL. expected_start_at (datetime; required No): expected_start_at: Planning time. notes (textarea; required No): notes: Special operational notes.
- FEAT-00067 Record housekeeping discrepancies and room conditions. 8. Input fields and data types: room, expected condition, found condition, note.
- FEAT-00078 Record housekeeping exceptions. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor.
- FEAT-00095 Configure housekeeping status codes and cleaning schedules. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor.
- FEAT-00180 Use the housekeeping board. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor.
- FEAT-00181 Track housekeeping attendant progress. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor.
- FEAT-00314 Maintain housekeeping personnel assignments. 8. Input fields and data types: Inputs for FEAT-00314 are the values required to perform this requirement: The system shall maintain housekeeping personnel eligible for assignment at a property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00315 Assign cleaning manually or automatically. 8. Input fields and data types: room, assignee, assignment mode manual or automatic.
- FEAT-00316 Set cleaning priority. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor. priority (select; required Yes): priority: LOW, MEDIUM, HIGH, CRITICAL.
- FEAT-00317 Release a room after cleaning. 8. Input fields and data types: room, release reason.
- FEAT-00318 Report housekeeping productivity. 8. Input fields and data types: service_date (date; required Yes): service_date: Operational cleaning date. room_ids (multi-select; required Yes): room_ids: Only eligible rooms from the current queue. service_type (select; required Yes): service_type: CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN, and similar. employee_id (remote select; required Conditional): employee_id: Active, available, and in scope. team_id (remote select; required Conditional): team_id: Employee or team required. priority (select; required Yes): priority: LOW, MEDIUM, HIGH, CRITICAL. expected_start_at (datetime; required No): expected_start_at: Planning time. notes (textarea; required No): notes: Special operational notes.
- FEAT-00319 Return a failed inspection to cleaning rework. 8. Input fields and data types: inspection, notes.
- FEAT-00320 Escalate a housekeeping finding to maintenance. 8. Input fields and data types: room, issue category, description.
- FEAT-00321 Record linen and laundry as unresolved scope. 8. Input fields and data types: assignment_id (hidden/reference; required Yes): assignment_id: Must be assigned to the user or team. action (action; required Yes): action: ACCEPT, START, SUBMIT_INSPECTION. Backend validates the transition. checklist_responses (dynamic checklist; required Yes): checklist_responses: Required items are mandatory. linen_usage (repeatable rows; required No): linen_usage: Linen item and quantity used or changed. Quantity greater than or equal to zero. amenity_usage (repeatable rows; required No): amenity_usage: Amenity or consumable item and quantity. Quantity greater than or equal to zero. minibar_notes (textarea/repeatable; required No): minibar_notes: Depends on hotel setup. issue_found (switch; required No): issue_found: If true, issue details are required. issue_category (select; required Conditional): issue_category: Required when issue_found. issue_description (textarea; required Conditional): issue_description: Required when issue_found. evidence (camera/upload; required Conditional): evidence: Configured by checklist or policy. notes (textarea; required No): notes: Operational notes for the supervisor.
- FEAT-00322 Record a housekeeping lost-and-found item. 8. Input fields and data types: room_id (select; required Yes): room_id: Site scoped. found_at (datetime; required Yes): found_at: Date and time the item was found. item_category (select; required Yes): item_category: Item category. description (textarea; required Yes): description: Identifying description without unnecessary sensitive details. found_by (readonly; required Yes): found_by: Server derives the employee when possible. storage_location (select/text; required Yes): storage_location: Secure handover or storage point. photo (camera/upload; required No): photo: Optional item photo. status (workflow; required System): status: FOUND, STORED, CLAIMED, RETURNED, DISPOSED. Changed by actions.

## MOD-005 Guest folio and billing

- FEAT-00010 Open and manage a guest folio. 8. Input fields and data types: stay identifier.
- FEAT-00038 Post a reservation charge. 8. Input fields and data types: Inputs for FEAT-00038 are the values required to perform this requirement: The system shall allow an authorized user to post a reservation charge.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00039 Adjust a reservation charge. 8. Input fields and data types: Inputs for FEAT-00039 are the values required to perform this requirement: The system shall allow an authorized user to adjust a reservation charge.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00040 Transfer reservation charges. 8. Input fields and data types: Inputs for FEAT-00040 are the values required to perform this requirement: The system shall allow an authorized user to transfer reservation charges.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00041 Post a folio payment. 8. Input fields and data types: Inputs for FEAT-00041 are the values required to perform this requirement: The system shall allow an authorized user to post a folio payment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00042 Generate a folio or invoice. 8. Input fields and data types: Inputs for FEAT-00042 are the values required to perform this requirement: The system shall allow an authorized user to generate a folio or invoice.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00064 Keep a folio open after departure. 8. Input fields and data types: Inputs for FEAT-00064 are the values required to perform this requirement: The system shall allow an authorized user to keep a folio open after departure.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00074 Export folio or fiscal supporting documents. 8. Input fields and data types: Inputs for FEAT-00074 are the values required to perform this requirement: The system shall allow an authorized user to export folio or fiscal supporting documents.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00089 Split a bill and adjust folio lines. 8. Input fields and data types: Inputs for FEAT-00089 are the values required to perform this requirement: The system shall allow an authorized user to split a bill and adjust folio lines.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00090 Refund a folio payment. 8. Input fields and data types: Inputs for FEAT-00090 are the values required to perform this requirement: The system shall allow an authorized user to refund a folio payment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00179 Maintain fiscal supporting documents. 8. Input fields and data types: Inputs for FEAT-00179 are the values required to perform this requirement: The system shall allow an authorized user to maintain fiscal supporting documents.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00302 Create multiple folio windows. 8. Input fields and data types: Inputs for FEAT-00302 are the values required to perform this requirement: The system shall allow a folio to hold more than one window.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00303 Configure charge types. 8. Input fields and data types: Inputs for FEAT-00303 are the values required to perform this requirement: The system shall allow an authorized user to configure charge types.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00304 Post a room charge. 8. Input fields and data types: Inputs for FEAT-00304 are the values required to perform this requirement: The system shall post a room charge to the guest folio.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00305 Post an ancillary charge. 8. Input fields and data types: Inputs for FEAT-00305 are the values required to perform this requirement: The system shall post an ancillary charge to the guest folio.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00306 Apply a folio discount. 8. Input fields and data types: Inputs for FEAT-00306 are the values required to perform this requirement: The system shall allow an authorized user to apply a folio discount.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00307 Post a deposit to a folio. 8. Input fields and data types: Inputs for FEAT-00307 are the values required to perform this requirement: The system shall post a recorded deposit to the guest folio.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00308 Route charges to corporate billing. 8. Input fields and data types: Inputs for FEAT-00308 are the values required to perform this requirement: The system shall route designated charges to a corporate billing folio.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00309 Request and approve a refund. 8. Input fields and data types: Inputs for FEAT-00309 are the values required to perform this requirement: The system shall require approval before a refund is completed when refund approval is configured.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00310 Settle a folio. 8. Input fields and data types: folio, settlement reference.
- FEAT-00311 Configure tax and service charge display. 8. Input fields and data types: Inputs for FEAT-00311 are the values required to perform this requirement: The system shall allow a property to configure tax and service charge display from stored configuration.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00312 Reconcile folio postings. 8. Input fields and data types: Inputs for FEAT-00312 are the values required to perform this requirement: The system shall reconcile folio postings for the business date.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00313 Retain folio history. 8. Input fields and data types: Inputs for FEAT-00313 are the values required to perform this requirement: The system shall retain folio history for authorized review.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-057 Master data and configuration

- FEAT-00012 Configure screens and property controls. 8. Input fields and data types: control key, value, business.
- FEAT-00077 Recalculate synchronized operational data. 8. Input fields and data types: business, recalculation type, source record reference.
- FEAT-00219 Record customer module entitlement. 8. Input fields and data types: tenant, catalog module identifier, entitled or withdrawn, effective time.
- FEAT-00220 Activate or deactivate a module for a business. 8. Input fields and data types: business, module identifier, action ACTIVATE or DEACTIVATE.
- FEAT-00232 Classify master data as tenant-shared or business-specific. 8. Input fields and data types: master-data type, requested classification.

## MOD-049 Roles and permissions

- FEAT-00013 Configure roles and permissions. 8. Input fields and data types: role name, permission codes, business applicability.
- FEAT-00062 Restrict who can configure custom fields. 8. Input fields and data types: field key, label, type, required rule, owning record type.
- FEAT-00222 Assign a business-specific role. 8. Input fields and data types: user, role, scope, scope identifiers when the scope is not business-wide, grant version.
- FEAT-00223 Enforce tenant-level and business-level authorization. 8. Input fields and data types: Authenticated caller, server-derived tenant and business, target record, required permission.

## MOD-054 Integration and API gateway

- FEAT-00014 Exchange data with external systems. 8. Input fields and data types: name (text; required Yes): name: Friendly tenant-specific name. integration_type (select; required Yes): integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. connection_method (select; required Yes): connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. base_url (url; required Conditional): base_url: Allowlist and SSRF protection on the server. auth_type (select; required Yes): auth_type: OAuth2, API key, basic, or custom supported type. credentials (sensitive fields; required Conditional): credentials: Encrypt and store on the server. Never return plaintext. scopes (multi-select; required Yes): scopes: Least-privilege workzenX API scopes. enabled (switch; required Yes): enabled: Only after test success.
- FEAT-00075 Monitor asynchronous integration requests. 8. Input fields and data types: name (text; required Yes): name: Friendly tenant-specific name. integration_type (select; required Yes): integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. connection_method (select; required Yes): connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. base_url (url; required Conditional): base_url: Allowlist and SSRF protection on the server. auth_type (select; required Yes): auth_type: OAuth2, API key, basic, or custom supported type. credentials (sensitive fields; required Conditional): credentials: Encrypt and store on the server. Never return plaintext. scopes (multi-select; required Yes): scopes: Least-privilege workzenX API scopes. enabled (switch; required Yes): enabled: Only after test success.
- FEAT-00117 Create an integration process and call hospitality APIs. 8. Input fields and data types: name (text; required Yes): name: Friendly tenant-specific name. integration_type (select; required Yes): integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. connection_method (select; required Yes): connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. base_url (url; required Conditional): base_url: Allowlist and SSRF protection on the server. auth_type (select; required Yes): auth_type: OAuth2, API key, basic, or custom supported type. credentials (sensitive fields; required Conditional): credentials: Encrypt and store on the server. Never return plaintext. scopes (multi-select; required Yes): scopes: Least-privilege workzenX API scopes. enabled (switch; required Yes): enabled: Only after test success.
- FEAT-00347 Configure an integration endpoint. 8. Input fields and data types: name (text; required Yes): name: Friendly tenant-specific name. integration_type (select; required Yes): integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. connection_method (select; required Yes): connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. base_url (url; required Conditional): base_url: Allowlist and SSRF protection on the server. auth_type (select; required Yes): auth_type: OAuth2, API key, basic, or custom supported type. credentials (sensitive fields; required Conditional): credentials: Encrypt and store on the server. Never return plaintext. scopes (multi-select; required Yes): scopes: Least-privilege workzenX API scopes. enabled (switch; required Yes): enabled: Only after test success.
- FEAT-00348 Retry a failed integration request. 8. Input fields and data types: name (text; required Yes): name: Friendly tenant-specific name. integration_type (select; required Yes): integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. connection_method (select; required Yes): connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. base_url (url; required Conditional): base_url: Allowlist and SSRF protection on the server. auth_type (select; required Yes): auth_type: OAuth2, API key, basic, or custom supported type. credentials (sensitive fields; required Conditional): credentials: Encrypt and store on the server. Never return plaintext. scopes (multi-select; required Yes): scopes: Least-privilege workzenX API scopes. enabled (switch; required Yes): enabled: Only after test success.
- FEAT-00349 Map integration fields. 8. Input fields and data types: name (text; required Yes): name: Friendly tenant-specific name. integration_type (select; required Yes): integration_type: PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. connection_method (select; required Yes): connection_method: PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. base_url (url; required Conditional): base_url: Allowlist and SSRF protection on the server. auth_type (select; required Yes): auth_type: OAuth2, API key, basic, or custom supported type. credentials (sensitive fields; required Conditional): credentials: Encrypt and store on the server. Never return plaintext. scopes (multi-select; required Yes): scopes: Least-privilege workzenX API scopes. enabled (switch; required Yes): enabled: Only after test success.

## MOD-040 Business intelligence

- FEAT-00015 Run operational reports. 8. Input fields and data types: Inputs for FEAT-00015 are the values required to perform this requirement: The system shall run an operational report for an authorized business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00372 Define a business-scoped report. 8. Input fields and data types: Inputs for FEAT-00372 are the values required to perform this requirement: The system shall allow an authorized user to define a report for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00373 Schedule report delivery. 8. Input fields and data types: Inputs for FEAT-00373 are the values required to perform this requirement: The system shall schedule delivery of an active report to permitted recipients.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00374 Restrict report visibility. 8. Input fields and data types: Inputs for FEAT-00374 are the values required to perform this requirement: The system shall restrict report results to businesses the actor is authorized to see.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-014 Loyalty and rewards

- FEAT-00016 Manage loyalty claims, tiers, and awards. 8. Input fields and data types: Inputs for FEAT-00016 are the values required to perform this requirement: The system shall manage loyalty claims, tiers, and awards.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00395 Enroll a loyalty member. 8. Input fields and data types: Inputs for FEAT-00395 are the values required to perform this requirement: The system shall enroll a loyalty member in a business program.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00396 Record loyalty points earned. 8. Input fields and data types: Inputs for FEAT-00396 are the values required to perform this requirement: The system shall record loyalty points earned by a member.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00397 Redeem an accepted award. 8. Input fields and data types: Inputs for FEAT-00397 are the values required to perform this requirement: The system shall redeem an accepted loyalty award and reduce the point balance.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-027 Maintenance management and CMMS

- FEAT-00019 Create a maintenance request from housekeeping. 8. Input fields and data types: room, description, source assignment.
- FEAT-00021 Plan and schedule preventive maintenance. 8. Input fields and data types: Inputs for FEAT-00021 are the values required to perform this requirement: The system shall allow an authorized user to plan and schedule preventive maintenance.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00050 Control a preventive-maintenance cycle. 8. Input fields and data types: Inputs for FEAT-00050 are the values required to perform this requirement: The system shall control a preventive-maintenance cycle from due work to recorded completion.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00051 Prioritize maintenance by room occupancy. 8. Input fields and data types: request, room occupancy, arrival due flag.
- FEAT-00120 Create, start, and complete a work order. 8. Input fields and data types: source request, planned start, planned end, completion resolution.
- FEAT-00332 Assign a work order to a technician. 8. Input fields and data types: work order, employee or team, planned start, planned end.
- FEAT-00333 Record work-order labor and parts. 8. Input fields and data types: work order, labor duration, part, quantity.
- FEAT-00334 Restrict a room from a maintenance work order. 8. Input fields and data types: work order, room, reason.
- FEAT-00335 Generate due preventive work. 8. Input fields and data types: Inputs for FEAT-00335 are the values required to perform this requirement: The system shall generate due preventive-maintenance work from an active schedule.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00336 Defer preventive maintenance. 8. Input fields and data types: Inputs for FEAT-00336 are the values required to perform this requirement: The system shall allow an authorized user to defer due preventive maintenance.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-059 Localization and mobile access

- FEAT-00022 Use the product in more than one language. 8. Input fields and data types: Inputs for FEAT-00022 are the values required to perform this requirement: The system shall allow a user to use the product in a supported language.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00086 Use task management on a mobile device. 8. Input fields and data types: Inputs for FEAT-00086 are the values required to perform this requirement: The system shall allow an authorized user to use enabled task functions on a mobile device.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-031 Attendance and time management

- FEAT-00023 Clock in and clock out. 8. Input fields and data types: event intent clock-in or clock-out, idempotency key, location fields only when policy requires them.
- FEAT-00024 Apply location controls to clock events. 8. Input fields and data types: latitude, longitude, or site evidence, only when policy requires location.
- FEAT-00056 Review a time card. 8. Input fields and data types: time card identifier, date range.
- FEAT-00105 Approve a timesheet. 8. Input fields and data types: timesheet identifier, decision, comment on rejection.
- FEAT-00196 Register or import the minimum employee data required for attendance. 8. Input fields and data types: employee identifier, display name, business membership, active state.
- FEAT-00197 Configure attendance policies. 8. Input fields and data types: require location, allow correction, expected sequence rules, timezone of the site.
- FEAT-00198 Record mobile attendance. 8. Input fields and data types: Clock fields, source MOBILE, idempotency key, device capture time as evidence only.
- FEAT-00199 Record late arrival and early departure. 8. Input fields and data types: accepted clock time, applicable shift start or end.
- FEAT-00200 Resolve missing attendance entries. 8. Input fields and data types: attendance record, missing event type, proposed value.
- FEAT-00201 Correct attendance with approval. 8. Input fields and data types: correction identifier, original event, requested value, decision APPROVE or REJECT, comment required on rejection, approved value when policy permits.
- FEAT-00202 Produce attendance reports. 8. Input fields and data types: date range, site, employee filters inside scope.
- FEAT-00203 Export approved time for optional payroll integration. 8. Input fields and data types: approved timesheet period, business.
- FEAT-00227 Apply shift rules to attendance without requiring workforce scheduling. 8. Input fields and data types: shift start, shift end, site, applicable employee group.
- FEAT-00228 Record overtime against attendance. 8. Input fields and data types: attendance duration and the applicable overtime rule, when one exists.
- FEAT-00236 Record web attendance. 8. Input fields and data types: Same as FEAT-00023, plus source WEB.

## MOD-033 Workforce scheduling

- FEAT-00025 Create and publish shifts. 8. Input fields and data types: shift date, start, end, site, employee when assigned.
- FEAT-00027 Forecast labor for a schedule. 8. Input fields and data types: Inputs for FEAT-00027 are the values required to perform this requirement: The system shall forecast labor for a schedule.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00028 Generate a draft or recommended schedule. 8. Input fields and data types: Inputs for FEAT-00028 are the values required to perform this requirement: The system shall allow an authorized user to generate a draft or recommended schedule.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00189 Generate a recommended weekly schedule. 8. Input fields and data types: Inputs for FEAT-00189 are the values required to perform this requirement: The system shall allow an authorized user to generate a recommended weekly schedule.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00247 Configure a business-specific shift policy. 8. Input fields and data types: shift templates, overlap rule, publish requirement.
- FEAT-00248 Assign an employee to a shift. 8. Input fields and data types: shift, employee.

## MOD-032 Leave management

- FEAT-00026 Record time off on the schedule. 8. Input fields and data types: approved leave reference.
- FEAT-00053 Request time off. 8. Input fields and data types: leave type, start, end, reason.
- FEAT-00054 Approve or decline time off. 8. Input fields and data types: decision APPROVE or DECLINE, comment required on decline.
- FEAT-00055 Maintain leave balances and policies. 8. Input fields and data types: leave type name, whether approval is required, whether a balance is tracked.
- FEAT-00245 Cancel a leave request. 8. Input fields and data types: leave request, reason.
- FEAT-00246 Operate leave without payroll. 8. Input fields and data types: Same as the leave commands.

## MOD-034 Payroll management

- FEAT-00029 Run payroll across locations. 8. Input fields and data types: Inputs for FEAT-00029 are the values required to perform this requirement: The system shall run payroll across the locations included in the payroll scope.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00080 Run a regular payroll from time records. 8. Input fields and data types: Inputs for FEAT-00080 are the values required to perform this requirement: The system shall run a regular payroll from available time records.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00081 Run an off-cycle payroll. 8. Input fields and data types: Inputs for FEAT-00081 are the values required to perform this requirement: The system shall allow an authorized user to run an off-cycle payroll.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00249 Configure payroll calculation inputs. 8. Input fields and data types: Inputs for FEAT-00249 are the values required to perform this requirement: The system shall calculate payroll from configured inputs. Statutory formulas are not fixed by this draft.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00250 Record unresolved jurisdiction payroll obligations. 8. Input fields and data types: Inputs for FEAT-00250 are the values required to perform this requirement: The system shall record jurisdiction payroll obligations as unresolved localization requirements until evidence confirms them.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00251 Run payroll from imported time without leave management. 8. Input fields and data types: Inputs for FEAT-00251 are the values required to perform this requirement: The system shall allow payroll to use imported time when leave management is not purchased.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-023 Task management

- FEAT-00030 Create and update a work item. 8. Input fields and data types: title maximum 220, description, priority, site when used, start, due, task type.
- FEAT-00031 Break work into subtasks and checklists. 8. Input fields and data types: parent task, subtask title.
- FEAT-00034 Configure custom fields and task types. 8. Input fields and data types: task type, field key, label, type, required rule.
- FEAT-00035 Create recurring work. 8. Input fields and data types: Inputs for FEAT-00035 are the values required to perform this requirement: The system shall create recurring work from a configured recurrence rule.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00036 Share a work item. 8. Input fields and data types: task, participant.
- FEAT-00049 Send internal team messages. 8. Input fields and data types: business, recipients, message text, optional task reference.
- FEAT-00058 Attach files and comments to a work item. 8. Input fields and data types: task, file, file name.
- FEAT-00059 Follow a work item. 8. Input fields and data types: task.
- FEAT-00060 Save and apply a task template. 8. Input fields and data types: title (text; required Yes): title: Maximum 220. description (textarea; required No): description: Sanitize rich or plain text. site_id (remote select; required Conditional): site_id: Scoped operational site. department_id (remote select; required No): department_id: Must belong to the selected site or tenant. priority (select; required Yes): priority: LOW, MEDIUM, HIGH, CRITICAL. Default MEDIUM. assignee_employee_ids (multi-select; required Conditional): assignee_employee_ids: Active and in scope. starts_at (datetime; required No): starts_at: UTC storage. due_at (datetime; required No): due_at: Must be greater than or equal to starts_at. requires_verification (switch; required No): requires_verification: Default false. checklist (dynamic checklist; required Conditional): checklist: Required items must pass before completion. attachments (upload; required Conditional): attachments: File policy applies.
- FEAT-00061 Import work items from a spreadsheet. 8. Input fields and data types: spreadsheet file, business.
- FEAT-00079 Assign a shift task list. 8. Input fields and data types: shift or local shift reference, task identifiers, employees.
- FEAT-00085 Track time against work items. 8. Input fields and data types: task, start, end or duration, note.
- FEAT-00155 Define custom task types. 8. Input fields and data types: type name, approval required flag, default priority.
- FEAT-00156 Use a task checklist. 8. Input fields and data types: task, checklist item text, required flag, completion flag.
- FEAT-00157 Comment on a work item. 8. Input fields and data types: task, comment text.
- FEAT-00185 Assign a work item to one or more people. 8. Input fields and data types: task, assignee identifiers.
- FEAT-00204 Set task priority and deadline. 8. Input fields and data types: priority LOW, MEDIUM, HIGH, or CRITICAL; due time.
- FEAT-00205 Approve or reject a task. 8. Input fields and data types: decision APPROVE or REJECT, comment required on rejection.
- FEAT-00206 Reassign a task. 8. Input fields and data types: task, new assignees, reason.
- FEAT-00207 Escalate an overdue task. 8. Input fields and data types: task deadline, current state.
- FEAT-00208 Complete and reopen a task. 8. Input fields and data types: task, reopen reason when reopening.
- FEAT-00209 Assign a task across authorized businesses. 8. Input fields and data types: task, assignee in another business.
- FEAT-00234 Record a task dependency. 8. Input fields and data types: successor task, predecessor task.
- FEAT-00237 Produce task reports. 8. Input fields and data types: status, assignee, overdue filters inside scope.

## MOD-024 Project management

- FEAT-00032 View work in list, board, and timeline forms. 8. Input fields and data types: Inputs for FEAT-00032 are the values required to perform this requirement: The system shall show project work in list, board, and timeline forms.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00057 Define task dependencies. 8. Input fields and data types: Inputs for FEAT-00057 are the values required to perform this requirement: The system shall allow an authorized user to define a dependency between project tasks.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00084 Create project documents and dashboards. 8. Input fields and data types: Inputs for FEAT-00084 are the values required to perform this requirement: The system shall allow an authorized user to create project documents and dashboards.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00101 Configure statuses and workflow transitions. 8. Input fields and data types: Inputs for FEAT-00101 are the values required to perform this requirement: The system shall allow an authorized administrator to configure project statuses and transitions.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00102 Create a project workspace. 8. Input fields and data types: project identifier.
- FEAT-00150 Support software delivery and testing statuses. 8. Input fields and data types: Inputs for FEAT-00150 are the values required to perform this requirement: The system shall support software delivery and testing statuses where the business configures them.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00175 Create a project dashboard. 8. Input fields and data types: Inputs for FEAT-00175 are the values required to perform this requirement: The system shall allow an authorized user to create a project dashboard.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00238 Create and update a project. 8. Input fields and data types: project name, business, start, end.
- FEAT-00239 Assign project members. 8. Input fields and data types: project, member, project role.
- FEAT-00240 Close and reopen a project. 8. Input fields and data types: project, reason.

## MOD-025 Configurable workflow management

- FEAT-00033 Automate a workflow from a trigger. 8. Input fields and data types: event name, workflow, condition.
- FEAT-00097 Run a workflow instance. 8. Input fields and data types: workflow identifier, subject record, idempotency key.
- FEAT-00098 Add an approval step to a workflow. 8. Input fields and data types: step name, approver role, rejection target status, whether comment is required on rejection.
- FEAT-00099 Configure conditional workflow logic. 8. Input fields and data types: transition, condition field, operator, comparison value.
- FEAT-00123 Enable workflow version control. 8. Input fields and data types: workflow identifier, source published version.
- FEAT-00210 Define workflow stages, statuses, and transitions. 8. Input fields and data types: stages, statuses, transitions, initial status, terminal statuses.
- FEAT-00211 Publish a workflow definition. 8. Input fields and data types: definition identifier, draft version.
- FEAT-00212 Deactivate a workflow definition. 8. Input fields and data types: workflow identifier, reason.
- FEAT-00213 Run different workflows in the same business. 8. Input fields and data types: workflow identifier selected for the subject.
- FEAT-00214 Escalate a workflow step when a deadline passes. 8. Input fields and data types: instance, step, deadline.
- FEAT-00215 Restrict workflow access by role. 8. Input fields and data types: start roles, step roles.
- FEAT-00233 Create and customize a workflow template. 8. Input fields and data types: template name, source definition or blank template, business.

## MOD-026 Hotel service requests

- FEAT-00048 Track hotel service jobs. 8. Input fields and data types: Inputs for FEAT-00048 are the values required to perform this requirement: The system shall allow an authorized user to track hotel service jobs.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00069 Record a guest request, complaint, or incident. 8. Input fields and data types: Inputs for FEAT-00069 are the values required to perform this requirement: The system shall allow an authorized user to record a guest request, complaint, or incident.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00071 Record a shift handover. 8. Input fields and data types: Inputs for FEAT-00071 are the values required to perform this requirement: The system shall allow an authorized user to record a shift handover.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00072 Track parcels, valet, baggage, or lost items. 8. Input fields and data types: Inputs for FEAT-00072 are the values required to perform this requirement: The system shall allow an authorized user to track parcels, valet, baggage, or lost items.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00136 Raise a staff safety alert. 8. Input fields and data types: Inputs for FEAT-00136 are the values required to perform this requirement: The system shall allow an authorized user to raise a staff safety alert.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00182 Create and manage a hotel request ticket. 8. Input fields and data types: Inputs for FEAT-00182 are the values required to perform this requirement: The system shall allow an authorized user to create and manage a hotel request ticket.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00188 Manage hotel service orders. 8. Input fields and data types: Inputs for FEAT-00188 are the values required to perform this requirement: The system shall allow an authorized user to manage hotel service orders.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00323 Classify a hotel service request. 8. Input fields and data types: Inputs for FEAT-00323 are the values required to perform this requirement: The system shall classify a hotel service request by category.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00324 Assign a hotel service request. 8. Input fields and data types: Inputs for FEAT-00324 are the values required to perform this requirement: The system shall assign a hotel service request to a department or person.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00325 Set request priority and deadline. 8. Input fields and data types: Inputs for FEAT-00325 are the values required to perform this requirement: The system shall store priority and deadline on a hotel service request.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00326 Escalate an overdue service request. 8. Input fields and data types: Inputs for FEAT-00326 are the values required to perform this requirement: The system shall escalate a hotel service request that passes its deadline.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00327 Transfer a request between departments. 8. Input fields and data types: Inputs for FEAT-00327 are the values required to perform this requirement: The system shall transfer a hotel service request from one department to another.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00328 Complete a hotel service request. 8. Input fields and data types: Inputs for FEAT-00328 are the values required to perform this requirement: The system shall allow an authorized user to complete a hotel service request.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00329 Record guest feedback on a request. 8. Input fields and data types: Inputs for FEAT-00329 are the values required to perform this requirement: The system shall record guest feedback on a completed hotel service request.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00330 Refer a service request to maintenance. 8. Input fields and data types: Inputs for FEAT-00330 are the values required to perform this requirement: The system shall refer a hotel service request to maintenance when the request is a maintenance issue.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00331 Report hotel service requests. 8. Input fields and data types: Inputs for FEAT-00331 are the values required to perform this requirement: The system shall report hotel service requests for the selected property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-028 Asset management

- FEAT-00052 Register assets for maintenance. 8. Input fields and data types: scan_value (scanner; required Yes): scan_value: Resolve the public asset code on the server. site_context (hidden; required Yes): site_context: Current site narrows and validates the scan. manual_code (text; required No): manual_code: Fallback if the scanner is unavailable.
- FEAT-00337 Record asset location and condition. 8. Input fields and data types: meter_reading (number; required No): meter_reading: Optional asset meter reading. Monotonic rules if applicable.
- FEAT-00338 Link an asset to a work order. 8. Input fields and data types: Inputs for FEAT-00338 are the values required to perform this requirement: The system shall link a registered asset to a maintenance work order.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00339 Retire an asset. 8. Input fields and data types: Inputs for FEAT-00339 are the values required to perform this requirement: The system shall allow an authorized user to retire an asset.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-015 Guest communication and concierge

- FEAT-00065 Send a guest message or set a wake-up call. 8. Input fields and data types: Inputs for FEAT-00065 are the values required to perform this requirement: The system shall send a guest message or set a wake-up call.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00128 Sell ancillary offers and guide a call-center booking. 8. Input fields and data types: Inputs for FEAT-00128 are the values required to perform this requirement: The system shall record an ancillary offer and guide a call-center booking.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00131 Build a shared guest itinerary. 8. Input fields and data types: Inputs for FEAT-00131 are the values required to perform this requirement: The system shall build a shared guest itinerary.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00158 Schedule a wake-up call. 8. Input fields and data types: Inputs for FEAT-00158 are the values required to perform this requirement: The system shall schedule a wake-up call.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00398 Record message delivery status. 8. Input fields and data types: Inputs for FEAT-00398 are the values required to perform this requirement: The system shall record the delivery status of a guest message.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00399 Cancel a wake-up call. 8. Input fields and data types: Inputs for FEAT-00399 are the values required to perform this requirement: The system shall allow an authorized user to cancel a scheduled wake-up call.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-045 Guest technology and access

- FEAT-00068 Encode or issue a room key. 8. Input fields and data types: Inputs for FEAT-00068 are the values required to perform this requirement: The system shall encode or issue a room key.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00130 Manage guest and staff access. 8. Input fields and data types: Inputs for FEAT-00130 are the values required to perform this requirement: The system shall manage guest and staff access.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00145 Present in-room media and manage guest Wi-Fi. 8. Input fields and data types: Inputs for FEAT-00145 are the values required to perform this requirement: The system shall present in-room media and manage guest Wi-Fi.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00169 Manage guest Wi-Fi access. 8. Input fields and data types: Inputs for FEAT-00169 are the values required to perform this requirement: The system shall manage guest Wi-Fi access.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00438 Revoke an access credential. 8. Input fields and data types: Inputs for FEAT-00438 are the values required to perform this requirement: The system shall revoke an access credential.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00439 End a guest Wi-Fi grant. 8. Input fields and data types: Inputs for FEAT-00439 are the values required to perform this requirement: The system shall end a guest Wi-Fi grant.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-053 Audit and change history

- FEAT-00070 Review an operational change log. 8. Input fields and data types: filters for time, actor, record, action. Filters cannot widen scope.

## MOD-055 Data import and export

- FEAT-00073 Create and schedule a data export. 8. Input fields and data types: Inputs for FEAT-00073 are the values required to perform this requirement: The system shall allow an authorized user to create a data export.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00178 Schedule a data export. 8. Input fields and data types: Inputs for FEAT-00178 are the values required to perform this requirement: The system shall allow an authorized user to schedule a data export.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-036 Accounting management

- FEAT-00076 Manage accounts receivable. 8. Input fields and data types: Inputs for FEAT-00076 are the values required to perform this requirement: The system shall record a customer receivable and its outstanding balance.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00112 Create and send an accounting invoice. 8. Input fields and data types: Inputs for FEAT-00112 are the values required to perform this requirement: The system shall allow an authorized user to create and issue an accounting invoice.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00147 Import accounting actuals. 8. Input fields and data types: Inputs for FEAT-00147 are the values required to perform this requirement: The system shall import accounting actuals for a business and period.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00350 Maintain a billing account. 8. Input fields and data types: Inputs for FEAT-00350 are the values required to perform this requirement: The system shall allow an authorized user to maintain a billing account for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00351 Allocate a receipt to a receivable. 8. Input fields and data types: Inputs for FEAT-00351 are the values required to perform this requirement: The system shall allocate a recorded receipt to an open receivable.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00352 Issue a credit note. 8. Input fields and data types: Inputs for FEAT-00352 are the values required to perform this requirement: The system shall allow an authorized user to issue a credit note against an issued invoice.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00353 Maintain a chart of accounts. 8. Input fields and data types: Inputs for FEAT-00353 are the values required to perform this requirement: The system shall allow an authorized user to maintain account codes for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00354 Post a balanced journal. 8. Input fields and data types: Inputs for FEAT-00354 are the values required to perform this requirement: The system shall post a journal only when its lines balance.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00355 Record a supplier payable. 8. Input fields and data types: Inputs for FEAT-00355 are the values required to perform this requirement: The system shall record a supplier invoice as a payable for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00356 Record a cash or bank movement. 8. Input fields and data types: Inputs for FEAT-00356 are the values required to perform this requirement: The system shall record a cash or bank movement for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00357 Record a reconciliation difference. 8. Input fields and data types: Inputs for FEAT-00357 are the values required to perform this requirement: The system shall record a reconciliation difference between a stored balance and a compared amount.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00358 Classify a posting by cost center. 8. Input fields and data types: Inputs for FEAT-00358 are the values required to perform this requirement: The system shall allow an authorized user to classify a posting by cost center when cost centers are active.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00359 Close an accounting period. 8. Input fields and data types: Inputs for FEAT-00359 are the values required to perform this requirement: The system shall allow an authorized controller to close an accounting period.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-029 Human resource and employee management

- FEAT-00082 Send a team announcement. 8. Input fields and data types: employee_no (text; required Yes): employee_no: Tenant-unique workforce identifier. Uppercase or normalize if policy requires. first_name (text; required Yes): first_name: Maximum 100. last_name (text; required No): last_name: Maximum 100. work_email (email; required No): work_email: Valid email. Uniqueness follows policy. work_phone (phone; required No): work_phone: Normalize. employment_type (select; required Yes): employment_type: FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR. employment_status (select/workflow; required Yes): employment_status: PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED. Status changes may require an action. job_title (text; required No): job_title: Current role or title. primary_site_id (remote select; required No): primary_site_id: Scoped primary work site. department_id (remote select; required No): department_id: Must belong to the tenant or site. team_id (remote select; required No): team_id: Must belong to the department if configured. manager_employee_id (remote select; required No): manager_employee_id: No self-reference or cycle. hire_date (date; required No): hire_date: Employment start date. termination_date (date; required Conditional): termination_date: Cannot precede hire date. attendance_required (switch; required No): attendance_required: Default true. Whether attendance rules apply.
- FEAT-00104 Configure an HR approval process. 8. Input fields and data types: employee_no (text; required Yes): employee_no: Tenant-unique workforce identifier. Uppercase or normalize if policy requires. first_name (text; required Yes): first_name: Maximum 100. last_name (text; required No): last_name: Maximum 100. work_email (email; required No): work_email: Valid email. Uniqueness follows policy. work_phone (phone; required No): work_phone: Normalize. employment_type (select; required Yes): employment_type: FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR. employment_status (select/workflow; required Yes): employment_status: PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED. Status changes may require an action. job_title (text; required No): job_title: Current role or title. primary_site_id (remote select; required No): primary_site_id: Scoped primary work site. department_id (remote select; required No): department_id: Must belong to the tenant or site. team_id (remote select; required No): team_id: Must belong to the department if configured. manager_employee_id (remote select; required No): manager_employee_id: No self-reference or cycle. hire_date (date; required No): hire_date: Employment start date. termination_date (date; required Conditional): termination_date: Cannot precede hire date. attendance_required (switch; required No): attendance_required: Default true. Whether attendance rules apply.
- FEAT-00148 Configure location and workforce settings. 8. Input fields and data types: allowed site identifiers, employee numbering rule, whether attendance may use the minimum employee record.
- FEAT-00183 Automate an HR workflow. 8. Input fields and data types: employee_no (text; required Yes): employee_no: Tenant-unique workforce identifier. Uppercase or normalize if policy requires. first_name (text; required Yes): first_name: Maximum 100. last_name (text; required No): last_name: Maximum 100. work_email (email; required No): work_email: Valid email. Uniqueness follows policy. work_phone (phone; required No): work_phone: Normalize. employment_type (select; required Yes): employment_type: FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR. employment_status (select/workflow; required Yes): employment_status: PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED. Status changes may require an action. job_title (text; required No): job_title: Current role or title. primary_site_id (remote select; required No): primary_site_id: Scoped primary work site. department_id (remote select; required No): department_id: Must belong to the tenant or site. team_id (remote select; required No): team_id: Must belong to the department if configured. manager_employee_id (remote select; required No): manager_employee_id: No self-reference or cycle. hire_date (date; required No): hire_date: Employment start date. termination_date (date; required Conditional): termination_date: Cannot precede hire date. attendance_required (switch; required No): attendance_required: Default true. Whether attendance rules apply.
- FEAT-00224 Create and maintain an employee record. 8. Input fields and data types: employee identifier, display name, business membership, active state, and other fields the business marks required. Minimum fields remain provisional under WFM-DEC-002.
- FEAT-00225 Assign an employee to one or more businesses. 8. Input fields and data types: employee, business.
- FEAT-00226 Onboard and offboard an employee. 8. Input fields and data types: employee, effective date, offboard reason.

## MOD-030 Recruitment

- FEAT-00083 Post a job and collect hiring intake. 8. Input fields and data types: Inputs for FEAT-00083 are the values required to perform this requirement: The system shall allow an authorized user to post a job and collect hiring intake.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00241 Record a candidate application. 8. Input fields and data types: Inputs for FEAT-00241 are the values required to perform this requirement: The system shall allow a candidate application to be recorded against a posted job.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00242 Move an application through hiring statuses. 8. Input fields and data types: Inputs for FEAT-00242 are the values required to perform this requirement: The system shall allow an authorized user to move an application through configured hiring statuses.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00243 Record an interview outcome. 8. Input fields and data types: Inputs for FEAT-00243 are the values required to perform this requirement: The system shall allow an authorized user to record an interview outcome.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00244 Record a hiring decision. 8. Input fields and data types: Inputs for FEAT-00244 are the values required to perform this requirement: The system shall allow an authorized user to record a hiring decision.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-007 Channel management

- FEAT-00088 Publish channel rates, availability, and restrictions. 8. Input fields and data types: Inputs for FEAT-00088 are the values required to perform this requirement: The system shall publish channel rates, availability, and restrictions for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00170 Set channel sell limits. 8. Input fields and data types: Inputs for FEAT-00170 are the values required to perform this requirement: The system shall set a channel sell limit.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00171 Bulk-update channel inventory. 8. Input fields and data types: Inputs for FEAT-00171 are the values required to perform this requirement: The system shall bulk-update channel inventory.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00172 Distribute a multi-property rate plan. 8. Input fields and data types: Inputs for FEAT-00172 are the values required to perform this requirement: The system shall distribute a multi-property rate plan.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00379 Record a failed channel publication. 8. Input fields and data types: Inputs for FEAT-00379 are the values required to perform this requirement: The system shall record a failed channel publication and keep the last successful published value.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00380 Map a channel product. 8. Input fields and data types: Inputs for FEAT-00380 are the values required to perform this requirement: The system shall map a business sellable product to a channel product.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-048 Identity and access

- FEAT-00096 Sign in through the shared access service. 8. Input fields and data types: sign-in identifier, secret. The secret is never returned.
- FEAT-00115 Assign an application and create an access realm. 8. Input fields and data types: tenant identifier, realm name, allowed sign-in identifier type.
- FEAT-00221 Provision a user account for an invited person. 8. Input fields and data types: normalized email, display name, optional employee link.
- FEAT-00235 Select an authorized business context after sign-in. 8. Input fields and data types: business identifier that the server already knows the user may enter.

## MOD-050 Tenant and organization structure

- FEAT-00100 Switch or separate organizational accounts. 8. Input fields and data types: target tenant or business the server has already authorized.
- FEAT-00103 Create a legal entity and organization hierarchy. 8. Input fields and data types: legal name. Tax identity and address only when a later localization policy requires them.
- FEAT-00119 Enable organization structure inside one account. 8. Input fields and data types: confirmation that structure maintenance is enabled.
- FEAT-00152 Operate multiple businesses inside one tenant. 8. Input fields and data types: Current business context.
- FEAT-00184 Add another business to an account. 8. Input fields and data types: new business name, business type.
- FEAT-00186 Share or restrict a record by company. 8. Input fields and data types: record identifier.
- FEAT-00187 Configure inter-company transactions. 8. Input fields and data types: None accepted.
- FEAT-00216 Onboard a tenant. 8. Input fields and data types: customer name, primary contact, recorded commercial entitlement reference, first administrator email.
- FEAT-00217 Create a business inside an existing tenant. 8. Input fields and data types: business name, business type, optional site.
- FEAT-00218 Invite a user into a tenant and business. 8. Input fields and data types: email, display name, business, role, scope, optional employee link.
- FEAT-00229 Manage tenant lifecycle states. 8. Input fields and data types: tenant, action ACTIVATE, SUSPEND, RESTORE, or RETIRE, reason for suspend or retire.
- FEAT-00230 Grant a user membership in more than one business. 8. Input fields and data types: user, second business, role for that business.
- FEAT-00231 Manage business units and locations. 8. Input fields and data types: site code, site name, location name, parent location, active flag.

## MOD-009 Central reservations

- FEAT-00106 Create a central reservation. 8. Input fields and data types: Inputs for FEAT-00106 are the values required to perform this requirement: The system shall create a central reservation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00174 Guide a call-center reservation. 8. Input fields and data types: Inputs for FEAT-00174 are the values required to perform this requirement: The system shall guide a call-center reservation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00383 Modify a central reservation. 8. Input fields and data types: Inputs for FEAT-00383 are the values required to perform this requirement: The system shall allow an authorized agent to modify a central reservation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00384 Cancel a central reservation. 8. Input fields and data types: Inputs for FEAT-00384 are the values required to perform this requirement: The system shall allow an authorized user to cancel a central reservation with a reason.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00385 Hand off a central reservation. 8. Input fields and data types: Inputs for FEAT-00385 are the values required to perform this requirement: The system shall hand off a confirmed central reservation to the receiving property business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-008 Direct booking

- FEAT-00107 Create a direct-booking widget. 8. Input fields and data types: Inputs for FEAT-00107 are the values required to perform this requirement: The system shall allow an authorized user to publish a direct-booking widget for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00138 Publish a hospitality website. 8. Input fields and data types: Inputs for FEAT-00138 are the values required to perform this requirement: The system shall allow an authorized user to publish a hospitality website for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00381 Search direct-booking availability. 8. Input fields and data types: Inputs for FEAT-00381 are the values required to perform this requirement: The system shall search direct-booking availability for selected dates and products.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00382 Submit a direct booking request. 8. Input fields and data types: Inputs for FEAT-00382 are the values required to perform this requirement: The system shall create a direct booking request from a completed widget submission.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-010 Revenue management

- FEAT-00108 Set a base price and upload prices. 8. Input fields and data types: Inputs for FEAT-00108 are the values required to perform this requirement: The system shall allow an authorized user to set a base price and upload prices.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00386 Approve a price set. 8. Input fields and data types: Inputs for FEAT-00386 are the values required to perform this requirement: The system shall allow an authorized approver to approve a submitted price set.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00387 Release approved prices. 8. Input fields and data types: Inputs for FEAT-00387 are the values required to perform this requirement: The system shall release an approved price set for selling use.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-018 Point of sale

- FEAT-00111 Take an outlet payment and maintain menu items. 8. Input fields and data types: check, tender type, amount, idempotency key.
- FEAT-00168 Add or archive a menu item. 8. Input fields and data types: item name, price, outlet, active flag.
- FEAT-00412 Open an outlet check. 8. Input fields and data types: outlet, service period, optional table, optional server.
- FEAT-00413 Add an item to a check. 8. Input fields and data types: check, menu item, quantity, modifiers if configured.
- FEAT-00414 Void an outlet check. 8. Input fields and data types: check, reason.

## MOD-042 Inventory and warehouse management

- FEAT-00113 Create a storeroom or inventory site. 8. Input fields and data types: storeroom code, name, site, business.
- FEAT-00343 Record stock on hand. 8. Input fields and data types: storeroom, item.
- FEAT-00344 Issue stock from a storeroom. 8. Input fields and data types: storeroom, item, quantity, reason, optional work order.
- FEAT-00345 Transfer stock between storerooms. 8. Input fields and data types: source storeroom, destination storeroom, item, quantity.
- FEAT-00346 Count stock and record a variance. 8. Input fields and data types: storeroom, item, counted quantity, count time.

## MOD-041 Procurement management

- FEAT-00114 Create a requisition or purchase order. 8. Input fields and data types: supplier when the document is a purchase order, lines with item and quantity, business.
- FEAT-00118 Approve a procurement document. 8. Input fields and data types: document, decision, comment on rejection.
- FEAT-00173 Create and post a purchase order. 8. Input fields and data types: purchase order identifier.
- FEAT-00340 Maintain a supplier record. 8. Input fields and data types: supplier name, supplier code, active flag.
- FEAT-00341 Receive goods against a purchase order. 8. Input fields and data types: purchase order, lines, received quantity, storeroom when inventory is active.
- FEAT-00342 Reject a procurement document. 8. Input fields and data types: document, rejection reason.

## MOD-039 Payment management

- FEAT-00116 Take a hospitality payment. 8. Input fields and data types: Inputs for FEAT-00116 are the values required to perform this requirement: The system shall record a hospitality payment request and its business state.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00135 Score card-authorization fraud risk. 8. Input fields and data types: Inputs for FEAT-00135 are the values required to perform this requirement: The system shall record a card-authorization risk result for a payment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00154 Separate business payment management from payment integration. 8. Input fields and data types: Inputs for FEAT-00154 are the values required to perform this requirement: The system shall keep business payment management separate from payment-provider integration.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00368 Refund a captured payment. 8. Input fields and data types: Inputs for FEAT-00368 are the values required to perform this requirement: The system shall allow an authorized user to refund a captured payment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00369 Void an uncaptured payment. 8. Input fields and data types: Inputs for FEAT-00369 are the values required to perform this requirement: The system shall allow an authorized user to void a payment that has not been captured.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00370 Hold a payment for fraud review. 8. Input fields and data types: Inputs for FEAT-00370 are the values required to perform this requirement: The system shall place a payment on fraud-review hold.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00371 Release or reject a held payment. 8. Input fields and data types: Inputs for FEAT-00371 are the values required to perform this requirement: The system shall allow an authorized reviewer to release or reject a held payment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-037 Expense management

- FEAT-00122 Create and submit an expense report. 8. Input fields and data types: Inputs for FEAT-00122 are the values required to perform this requirement: The system shall allow an authorized claimant to create and submit an expense report.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00360 Add an expense line. 8. Input fields and data types: Inputs for FEAT-00360 are the values required to perform this requirement: The system shall allow a claimant to add an expense line to a draft expense report.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00361 Record an expense receipt reference. 8. Input fields and data types: Inputs for FEAT-00361 are the values required to perform this requirement: The system shall record a receipt reference on an expense line.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00362 Approve or reject an expense report. 8. Input fields and data types: Inputs for FEAT-00362 are the values required to perform this requirement: The system shall allow an authorized approver to approve or reject a submitted expense report.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00363 Mark an approved expense ready for reimbursement. 8. Input fields and data types: Inputs for FEAT-00363 are the values required to perform this requirement: The system shall mark an approved expense report ready for reimbursement.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-019 Dining reservations

- FEAT-00124 Book a dining reservation. 8. Input fields and data types: outlet, guest name, visit time, party size.
- FEAT-00415 Modify a dining reservation. 8. Input fields and data types: Inputs for FEAT-00415 are the values required to perform this requirement: The system shall allow an authorized user to modify a dining reservation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00416 Cancel a dining reservation. 8. Input fields and data types: Inputs for FEAT-00416 are the values required to perform this requirement: The system shall allow cancellation of a dining reservation with a reason.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00417 Seat a dining reservation. 8. Input fields and data types: dining reservation, table.

## MOD-011 Hotel content management

- FEAT-00126 Manage and distribute hotel content. 8. Input fields and data types: Inputs for FEAT-00126 are the values required to perform this requirement: The system shall allow an authorized user to manage and distribute hotel content.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00388 Save a content version. 8. Input fields and data types: Inputs for FEAT-00388 are the values required to perform this requirement: The system shall save hotel content as a version.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00389 Attach a media reference. 8. Input fields and data types: Inputs for FEAT-00389 are the values required to perform this requirement: The system shall attach a media reference to a content item.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-012 Market intelligence and rate parity

- FEAT-00127 Review market rates and parity violations. 8. Input fields and data types: Inputs for FEAT-00127 are the values required to perform this requirement: The system shall review market rates and parity differences.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00139 Bid and match metasearch prices. 8. Input fields and data types: Inputs for FEAT-00139 are the values required to perform this requirement: The system shall record a metasearch bid or price match action.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00390 Record a market rate observation. 8. Input fields and data types: Inputs for FEAT-00390 are the values required to perform this requirement: The system shall record a market rate observation for a business product and date.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00391 Close a parity difference review. 8. Input fields and data types: Inputs for FEAT-00391 are the values required to perform this requirement: The system shall allow an authorized user to record the review outcome of a parity difference.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-016 Reputation and guest feedback

- FEAT-00129 Collect reviews and guest feedback. 8. Input fields and data types: Inputs for FEAT-00129 are the values required to perform this requirement: The system shall collect reviews and guest feedback.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00400 Respond to guest feedback. 8. Input fields and data types: Inputs for FEAT-00400 are the values required to perform this requirement: The system shall allow an authorized user to record a response to guest feedback.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00401 Escalate a guest complaint. 8. Input fields and data types: Inputs for FEAT-00401 are the values required to perform this requirement: The system shall escalate a guest complaint for follow-up.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00402 Close reviewed feedback. 8. Input fields and data types: Inputs for FEAT-00402 are the values required to perform this requirement: The system shall allow an authorized user to close reviewed guest feedback.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-020 Spa and wellness

- FEAT-00132 Schedule spa services. 8. Input fields and data types: Inputs for FEAT-00132 are the values required to perform this requirement: The system shall schedule a spa service.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00418 Assign a spa therapist. 8. Input fields and data types: Inputs for FEAT-00418 are the values required to perform this requirement: The system shall assign an eligible therapist to a spa appointment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00419 Complete a spa appointment. 8. Input fields and data types: Inputs for FEAT-00419 are the values required to perform this requirement: The system shall complete a spa appointment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00420 Cancel a spa appointment. 8. Input fields and data types: Inputs for FEAT-00420 are the values required to perform this requirement: The system shall cancel a spa appointment with a reason.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-022 Sales and event management

- FEAT-00133 Create an event. 8. Input fields and data types: Inputs for FEAT-00133 are the values required to perform this requirement: The system shall create an event.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00140 Identify group meeting opportunities. 8. Input fields and data types: Inputs for FEAT-00140 are the values required to perform this requirement: The system shall identify a group meeting opportunity.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00424 Hold function space for an event. 8. Input fields and data types: Inputs for FEAT-00424 are the values required to perform this requirement: The system shall hold function space for an event.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00425 Confirm an event. 8. Input fields and data types: Inputs for FEAT-00425 are the values required to perform this requirement: The system shall confirm an event.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00426 Record an intended event contract reference. 8. Input fields and data types: Inputs for FEAT-00426 are the values required to perform this requirement: The system shall record an intended contract reference on an event.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00427 Record an intended catering request. 8. Input fields and data types: Inputs for FEAT-00427 are the values required to perform this requirement: The system shall record an intended catering request for an event.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00428 Convert a group opportunity to an event. 8. Input fields and data types: Inputs for FEAT-00428 are the values required to perform this requirement: The system shall convert a group opportunity into an event.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-043 Membership and club management

- FEAT-00134 Manage club membership operations. 8. Input fields and data types: Inputs for FEAT-00134 are the values required to perform this requirement: The system shall manage club membership operations.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00432 Renew a membership. 8. Input fields and data types: Inputs for FEAT-00432 are the values required to perform this requirement: The system shall renew an eligible membership.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00433 Suspend a membership. 8. Input fields and data types: Inputs for FEAT-00433 are the values required to perform this requirement: The system shall suspend a membership.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00434 Check membership access. 8. Input fields and data types: Inputs for FEAT-00434 are the values required to perform this requirement: The system shall check whether a membership is active for access.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-035 Learning management

- FEAT-00137 Assign hospitality training. 8. Input fields and data types: Inputs for FEAT-00137 are the values required to perform this requirement: The system shall assign hospitality training.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00429 Maintain a training course. 8. Input fields and data types: Inputs for FEAT-00429 are the values required to perform this requirement: The system shall maintain a training course for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00430 Record training completion. 8. Input fields and data types: Inputs for FEAT-00430 are the values required to perform this requirement: The system shall record completion of an assigned training course.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00431 Identify overdue training. 8. Input fields and data types: Inputs for FEAT-00431 are the values required to perform this requirement: The system shall identify an assigned training course that is past its due date and incomplete.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-021 Golf and recreation

- FEAT-00141 Operate a golf tee sheet and multi-course operation. 8. Input fields and data types: Inputs for FEAT-00141 are the values required to perform this requirement: The system shall operate a golf tee sheet and multi-course operation.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00421 Book a tee time. 8. Input fields and data types: Inputs for FEAT-00421 are the values required to perform this requirement: The system shall book an open tee time.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00422 Check in a tee time. 8. Input fields and data types: Inputs for FEAT-00422 are the values required to perform this requirement: The system shall check in a booked tee time.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00423 Cancel a tee time. 8. Input fields and data types: Inputs for FEAT-00423 are the values required to perform this requirement: The system shall cancel a booked tee time.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-044 Parking and valet

- FEAT-00142 Control parking access and payment. 8. Input fields and data types: Inputs for FEAT-00142 are the values required to perform this requirement: The system shall control parking access and payment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00435 Record parking entry. 8. Input fields and data types: Inputs for FEAT-00435 are the values required to perform this requirement: The system shall record parking entry and create a ticket.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00436 Record parking exit. 8. Input fields and data types: Inputs for FEAT-00436 are the values required to perform this requirement: The system shall record parking exit for an eligible ticket.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00437 Record parking payment. 8. Input fields and data types: Inputs for FEAT-00437 are the values required to perform this requirement: The system shall record payment against a parking ticket.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-046 Sustainability and energy

- FEAT-00143 Control guestroom energy use. 8. Input fields and data types: Inputs for FEAT-00143 are the values required to perform this requirement: The system shall control guestroom energy use.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00144 Collect hotel sustainability data. 8. Input fields and data types: Inputs for FEAT-00144 are the values required to perform this requirement: The system shall collect hotel sustainability data.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00440 Record an energy-control override. 8. Input fields and data types: Inputs for FEAT-00440 are the values required to perform this requirement: The system shall record a manual guestroom energy override.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00441 Correct a sustainability reading. 8. Input fields and data types: Inputs for FEAT-00441 are the values required to perform this requirement: The system shall correct a sustainability reading while retaining the previous value.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-038 Budgeting and forecasting

- FEAT-00146 Create a budget and rolling forecast. 8. Input fields and data types: Inputs for FEAT-00146 are the values required to perform this requirement: The system shall allow an authorized user to create a budget and a rolling forecast.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00364 Create a budget version. 8. Input fields and data types: Inputs for FEAT-00364 are the values required to perform this requirement: The system shall allow an authorized user to create a budget version.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00365 Approve a budget version. 8. Input fields and data types: Inputs for FEAT-00365 are the values required to perform this requirement: The system shall allow an authorized approver to approve a submitted budget version.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00366 Compare budget with actuals. 8. Input fields and data types: Inputs for FEAT-00366 are the values required to perform this requirement: The system shall compare an approved budget with imported actuals for the same business and period.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00367 Revise a rolling forecast. 8. Input fields and data types: Inputs for FEAT-00367 are the values required to perform this requirement: The system shall allow an authorized user to revise a rolling forecast.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-017 Restaurant management

- FEAT-00149 Represent restaurant management beyond the register. 8. Input fields and data types: Inputs for FEAT-00149 are the values required to perform this requirement: The system shall represent restaurant management beyond the register.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00403 Open a restaurant service period. 8. Input fields and data types: outlet, service date, service name.
- FEAT-00404 Seat a restaurant table. 8. Input fields and data types: table, party size, optional dining reservation.
- FEAT-00405 Send a kitchen ticket. 8. Input fields and data types: check, line identifiers to send.
- FEAT-00406 Mark a kitchen ticket prepared. 8. Input fields and data types: ticket identifier.
- FEAT-00407 Maintain a recipe reference. 8. Input fields and data types: Inputs for FEAT-00407 are the values required to perform this requirement: The system shall maintain a recipe reference for a menu item.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00408 Record an intended food cost. 8. Input fields and data types: Inputs for FEAT-00408 are the values required to perform this requirement: The system shall record an intended food-cost amount for a menu item.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00409 Record outlet waste. 8. Input fields and data types: Inputs for FEAT-00409 are the values required to perform this requirement: The system shall record outlet waste for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00410 Record a room-service order. 8. Input fields and data types: Inputs for FEAT-00410 are the values required to perform this requirement: The system shall record a room-service order.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00411 Record a minibar posting. 8. Input fields and data types: Inputs for FEAT-00411 are the values required to perform this requirement: The system shall record a minibar posting.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-047 Casino hospitality integration

- FEAT-00151 Exchange casino and hotel guest data. 8. Input fields and data types: Inputs for FEAT-00151 are the values required to perform this requirement: The system shall exchange casino and hotel guest data.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00442 Match a casino guest to a hospitality guest. 8. Input fields and data types: Inputs for FEAT-00442 are the values required to perform this requirement: The system shall match a casino guest reference to a hospitality guest reference.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00443 Record a failed casino guest match. 8. Input fields and data types: Inputs for FEAT-00443 are the values required to perform this requirement: The system shall record a failed casino and hospitality guest match.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-051 Shared workflow execution service

- FEAT-00153 Use a shared workflow runtime inside business modules. 8. Input fields and data types: instance, action, comment when required, idempotency key.

## MOD-001 Hotel property management

- FEAT-00192 Coordinate property stay operations. 8. Input fields and data types: Inputs for FEAT-00192 are the values required to perform this requirement: The system shall coordinate a lodging stay across the modules activated for the property without taking over room, reservation, front-desk, folio, or housekeeping ownership.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00252 Configure a hotel property. 8. Input fields and data types: property name, business, timezone, site.
- FEAT-00253 Manage multiple properties in one tenant. 8. Input fields and data types: Inputs for FEAT-00253 are the values required to perform this requirement: The system shall allow an authorized tenant to operate more than one hotel property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00254 Maintain property operational settings and policies. 8. Input fields and data types: inspection required flag, not-ready arrival handling, out-of-service sellability.
- FEAT-00255 Maintain the property business date. 8. Input fields and data types: Inputs for FEAT-00255 are the values required to perform this requirement: The system shall maintain a business date for each hotel property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00256 Define accommodation types. 8. Input fields and data types: Inputs for FEAT-00256 are the values required to perform this requirement: The system shall allow an authorized user to define accommodation types for a property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00257 Show a property operational dashboard. 8. Input fields and data types: Inputs for FEAT-00257 are the values required to perform this requirement: The system shall show an operational dashboard for the selected property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00258 Coordinate activated lodging modules. 8. Input fields and data types: Inputs for FEAT-00258 are the values required to perform this requirement: The system shall coordinate reservations, rooms, front desk, folios, and housekeeping when those modules are activated for the property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00259 Control multi-property and multi-business access. 8. Input fields and data types: Inputs for FEAT-00259 are the values required to perform this requirement: The system shall restrict hotel operations to the properties and businesses the user is authorized to access.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00260 Produce property operational reports. 8. Input fields and data types: Inputs for FEAT-00260 are the values required to perform this requirement: The system shall produce operational reports for the selected property.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00261 Synchronize cross-module stay status. 8. Input fields and data types: Inputs for FEAT-00261 are the values required to perform this requirement: The system shall synchronize stay status across activated lodging modules.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00262 Record property configuration exceptions. 8. Input fields and data types: Inputs for FEAT-00262 are the values required to perform this requirement: The system shall record exceptions when property configuration or cross-module synchronization fails.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-052 Notifications

- FEAT-00193 Deliver operational notifications. 8. Input fields and data types: recipient, business, event type, subject record, message.

## MOD-056 Reporting services

- FEAT-00194 Produce operational and consolidated reports. 8. Input fields and data types: Inputs for FEAT-00194 are the values required to perform this requirement: The system shall produce operational reports for the permitted business and consolidated reports only with a grant.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.

## MOD-058 Payment integration service

- FEAT-00195 Connect a payment provider. 8. Input fields and data types: Inputs for FEAT-00195 are the values required to perform this requirement: The system shall allow an authorized administrator to connect a payment provider for a business.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00375 Submit a payment authorization request. 8. Input fields and data types: Inputs for FEAT-00375 are the values required to perform this requirement: The system shall submit a payment authorization request to the connected provider.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00376 Record a provider result. 8. Input fields and data types: Inputs for FEAT-00376 are the values required to perform this requirement: The system shall record the provider result for a payment authorization request.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00377 Submit a provider refund request. 8. Input fields and data types: Inputs for FEAT-00377 are the values required to perform this requirement: The system shall submit a refund request to the provider for a captured provider payment.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
- FEAT-00378 Record a provider failure. 8. Input fields and data types: Inputs for FEAT-00378 are the values required to perform this requirement: The system shall record a payment-provider failure without deleting the business payment request.. No original field table names this feature. Field names are not invented beyond the requirement and its acceptance criterion.
