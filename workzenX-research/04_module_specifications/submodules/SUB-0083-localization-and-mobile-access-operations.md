# SUB-0083 Localization and mobile access operations

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-059 Localization and mobile access

## Feature inventory

- FEAT-00022 Use the product in more than one language (VERIFIED). FR-000086: The system shall allow a user to use the product in a supported language.
- FEAT-00086 Use task management on a mobile device (VERIFIED). FR-000103: The system shall allow an authorized user to use enabled task functions on a mobile device.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000086 (VERIFIED): The system shall allow a user to use the product in a supported language.
- FR-000103 (VERIFIED): The system shall allow an authorized user to use enabled task functions on a mobile device.

## User roles and actors

User selects a supported language and may open an enabled mobile function. System falls back when a translation is missing.

## Required master data

Supported language, default language, and mobile enablement.

## Preconditions and triggers

- Preconditions: The user is signed in. Web access remains available.
- Trigger: Language selection or mobile use of an enabled function.

## Inputs and outputs

- Inputs: Language choice and requested function.
- Outputs: Displayed language and permitted mobile function, or refusal of disabled mobile access.

## Processing rules

Use the selected supported language. Fall back to the configured default when a translation is missing. Allow mobile use only for functions the business enabled.

## Statuses and transitions

Language applied. Mobile function available or refused.

## Validation requirements

An unsupported language is refused. A disabled mobile function is refused while web access remains.

## Configuration requirements

Supported languages and mobile-enabled functions are configuration. Jurisdiction rules are not invented here.

## Permissions

Mobile access does not expand the user's business permission.

## Approval and rejection rules

Language selection and mobile access have no approval step.

## Notifications

No notice is required.

## Exceptions and error scenarios

Unsupported language and disabled mobile function.

## Audit requirements

Record language configuration changes.

## Reporting requirements

No separate report is required for language selection.

## Business rules

- BR-00091 (configurable_policy): Supported languages are configuration. Absence of a translation falls back to the configured default language.
- BR-00108 (configurable_policy): Mobile use is available only for functions the business has enabled for mobile access. Web use remains available.

## Acceptance criteria

- AC-000096: FR-000086 / FEAT-00022: User selects a supported language. If a label has no translation, the configured default language is shown. This is a draft acceptance criterion, not an executed software test. Initial data and state: User selects a supported language. If a label has no translation, the configured default language is shown. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00022. Expected result: The system shall allow a user to use the product in a supported language. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000113: FR-000103 / FEAT-00086: Mobile task access is enabled. The assignee opens an assigned task on mobile. If mobile access is disabled, web access remains available. This is a draft acceptance criterion, not an executed software test. Initial data and state: Mobile task access is enabled. The assignee opens an assigned task on mobile. If mobile access is disabled, web access remains available. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00086. Expected result: The system shall allow an authorized user to use enabled task functions on a mobile device. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Web operation remains available if mobile access is unavailable.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
