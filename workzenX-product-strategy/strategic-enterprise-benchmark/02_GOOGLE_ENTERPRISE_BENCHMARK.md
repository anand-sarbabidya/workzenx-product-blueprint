# Google enterprise benchmark

Date: 2026-12-23
Classification: platform-design references. Not direct workzenX operating competitors.
Sources: SEB-SRC-001 through SEB-SRC-010. Identity-model claims also use SEB-SRC-004.

## Product boundaries

| Product | Current documented role | Not treated as |
| --- | --- | --- |
| Google Workspace | Organization services administered from the Admin console, including users, organizational units, and service on or off | A hotel, restaurant, or attendance system |
| Cloud Identity | Identity service that manages users and groups and can federate with other identity providers. For user, group, and sign-in administration it shares the Workspace administrative platform | A business application suite |
| AppSheet | Configurable application builder with deployment, sharing, sign-in, and automation bots | A complete business management platform |

A Cloud Identity or Google Workspace account is the top-level container for users, groups, configuration, and data. The identity documentation says this account corresponds to a tenant, and that the account is not itself a user account. Cloud Identity and Google Workspace share a common administrative platform for users, groups, and authentication. SEB-SRC-004. The identity architecture page was last reviewed 2024-06-26. Later Workspace help pages were opened in this tranche and do not contradict that account boundary.

## Problems addressed

- Give an organization managed accounts instead of unmanaged personal accounts. SEB-SRC-003, SEB-SRC-004.
- Let an administrator decide which services a user can use. SEB-SRC-002.
- Let a team build and share a limited application without a full custom system. SEB-SRC-007, SEB-SRC-008.

## Target customers

The opened pages address organizations and teams administering Workspace, Cloud Identity, or AppSheet. They do not define a hospitality or restaurant customer segment for workzenX comparison.

## Functional hierarchy

1. Organization account, identified with a domain.
2. Organizational units under a top-level unit.
3. Users and devices placed in one organizational unit.
4. Services turned on or off for everyone, an organizational unit, or an access group.
5. AppSheet apps, shared separately from the Workspace directory.

A user belongs to only one organizational unit. Organizational units apply configuration and can also turn a service on or off for the users in that unit. SEB-SRC-002, SEB-SRC-005. The identity documentation says organizational units are not intended for managing access, and it recommends groups for access. SEB-SRC-004. Access groups can also grant a service to selected people across organizational units. SEB-SRC-002, SEB-SRC-005.

## Organizational onboarding

Domain-verified organizations add users in the Admin console. Email-verified teams invite users, who join by accepting the invitation. SEB-SRC-001.

An organizational structure is optional. If none is defined, settings apply to all users. Child units inherit parent settings unless a child-specific setting is applied. SEB-SRC-005.

This onboarding creates an identity and service container. It does not create a legal entity, business unit, or operating workspace in the workzenX sense.

## User activation and administration

For a domain-verified organization, an administrator creates the user and can send account details. The new user can sign in, and services may take up to 24 hours to become available. A welcome message can include a password-reset link that expires in 48 hours. SEB-SRC-001.

For an email-verified team, the invited person must accept and join before using the service. Pending invitations can be cancelled. SEB-SRC-001.

Suspension blocks access and keeps data. A suspended user can be restored. Suspended accounts remain charged. SEB-SRC-006. Deletion removes the account. Transfer of a deleted user’s data requires restoring the user within 20 days. SEB-SRC-001.

Adding a user requires the user-management privilege. Missing licenses can block user creation. SEB-SRC-001.

## Entitlement and modular function

Workspace service access is an administrative on/off control, separate from the user’s ability to sign in. A signed-in user has only the services turned on for that user. SEB-SRC-002.

Annual-plan customers may need licenses before adding users. Flexible-plan additions increase the monthly payment. Those are documented commercial side effects, not a workzenX pricing decision. SEB-SRC-001.

AppSheet sign-in and sharing depend on the subscription. Publisher Pro does not support user sign-in. SEB-SRC-009.

## Configurable applications

An AppSheet app is edited, checked, and deployed. Some features, including some automation emails, do not work until deployment. An app can be paused, undeployed to prototype, or deleted. SEB-SRC-007.

Sharing can be public or restricted to named users, a domain, signed-in users, or a domain group. Restricted sharing requires sign-in. Public sharing without sign-in requires the creator to acknowledge that the app is insecure. Access can be use, view or copy, or edit. In-app role can be User or Admin. App version can be Default, Latest, or Stable. A shared user who has not yet opened the app is shown as invited. SEB-SRC-008, SEB-SRC-009.

## Workflow

AppSheet bots run a process when an event, data change, schedule, or Workspace interaction occurs. Bots stay inside one app. A change made through another app does not trigger the first app’s bots, even when both apps share a table. A user may submit changes against an older app version, and the matching bot version runs. SEB-SRC-010.

## Integration

Cloud Identity can federate with other identity providers, including Microsoft Entra ID. SEB-SRC-003. AppSheet bots can call a webhook. SEB-SRC-010. Workspace service lists include AppSheet and other Google services. SEB-SRC-002.

## Documented limitations

These are official limitations, not customer reviews.

- A user belongs to one organizational unit. SEB-SRC-004.
- Service changes can take up to 24 hours. SEB-SRC-002.
- Suspended accounts remain billable. SEB-SRC-006.
- Deletion is destructive unless data is transferred first. SEB-SRC-001.
- AppSheet security filters are not a complete security solution. SEB-SRC-009.
- An AppSheet app without required sign-in is documented as insecure for sensitive data. SEB-SRC-009.
- AppSheet bots do not coordinate across apps by default. SEB-SRC-010.
- Only one user should edit an AppSheet app at a time. SEB-SRC-008.

Customer reviews were not collected.

## Applicable principles for workzenX

- Keep the organization account distinct from a user account.
- Keep a settings grouping distinct from an access group and from a business unit.
- Separate sign-in from service availability.
- Separate draft or prototype configuration from deployed use.
- Keep automation inside the application that owns the record, unless an explicit handoff is defined.
- Preserve data when access is suspended.

## Improvement opportunities, not claimed superiority

workzenX can make the first operating path shorter than a general administration console by showing only the selected business modules. That is a design opportunity. It is not evidence that customers find Google administration difficult.

workzenX should not copy the organizational-unit model, the Admin console, or AppSheet sharing.
