# SUB-0018 Content and media

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-011 Hotel content management

## Feature inventory

- FEAT-00126 Manage and distribute hotel content (PARTIALLY VERIFIED). FR-000349: The system shall allow an authorized user to manage and distribute hotel content.
- FEAT-00388 Save a content version (PROPOSED). FR-000370: The system shall save hotel content as a version.
- FEAT-00389 Attach a media reference (PROPOSED). FR-000371: The system shall attach a media reference to a content item.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000349 (PARTIALLY VERIFIED): The system shall allow an authorized user to manage and distribute hotel content.
- FR-000370 (PROPOSED): The system shall save hotel content as a version.
- FR-000371 (PROPOSED): The system shall attach a media reference to a content item.

## Actors and responsibilities

Content editor maintains descriptions and media references. Publisher distributes approved content.

## Master data requirements

Business, content item, language, media reference, and publication target.

## Preconditions and triggers

Content management is active. Trigger is content save, media attachment, or distribution.

## Inputs and outputs

Inputs are content text, language, and media reference. Outputs are content version and distribution record.

## Business processing logic

Save content as a draft version. Publish a version to selected targets. A later edit creates a new version and does not silently rewrite the published version.

## Validation requirements

Business, content item, and language are required. Distribution of a draft is refused.

## Configuration options

Languages and publication targets are business configuration.

## Statuses and state transitions

Draft, published, or superseded.

## Approval and rejection mechanisms

Publication may require publisher authority.

## Permissions and data visibility

Editors see content for authorized businesses. Public targets receive only published content.

## Notifications and escalations

Notify the publisher when content is submitted for publication.

## Exception handling

Missing language, draft distribution, and wrong business are refused.

## Audit requirements

Record content version, media reference, and publication.

## Reporting requirements

Published and draft content items are reported for the permitted business.

## Business rules

- BR-00354 (confirmed_constraint): Hotel content belongs to one business. Distribution sends a published version and does not publish a draft.
- BR-00375 (confirmed_constraint): Editing published content creates a new draft version. The published version remains until a new version is published.
- BR-00376 (confirmed_constraint): A media reference belongs to the content item and business that own it.

## Acceptance criteria

- AC-000359: FR-000349 / FEAT-00126: Editor publishes Harbor description version C-10 to the direct-booking site. The published version is recorded. A draft version is not distributed. This is a draft acceptance criterion, not an executed software test.
- AC-000380: FR-000370 / FEAT-00388: Editor saves Harbor description version C-11 as draft. Published C-10 remains the distributed text. This is a draft acceptance criterion, not an executed software test.
- AC-000381: FR-000371 / FEAT-00389: Editor attaches media reference M-10 to Harbor content C-10. The reference is stored. Quay content cannot use the Harbor attachment by this action. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Content management can operate without Hotel PMS.

## Unresolved decisions

Licensing of media and required languages remain unresolved.
