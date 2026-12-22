#!/usr/bin/env python3
"""Hand-corrected workflows named by the external audit and equivalent early defects."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / "05_workflows"


def doc(title: str, body: str) -> str:
    return f"# {title}\n\n{body.strip()}\n"


WORKFLOWS = {
    "submodule_workflows/WF-00090-SUB-0040.md": doc(
        "WF-00090 Work order lifecycle",
        """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: submodule
Business objective: Create, assign, start, and complete a maintenance work order for one business.
Primary and supporting actors: Requester raises work. Maintenance supervisor prioritizes and assigns. Technician starts the work, records labor and parts, and completes the work order.
Trigger: A requester, housekeeping finding, or supervisor creates a maintenance request.
Preconditions: Maintenance is active for the selected business. The location exists. The actor is authorized for that business.

## Normal flow

1. Requester records the location and description
2. Supervisor prioritizes the work order when occupancy priority is configured
3. Supervisor assigns an eligible technician
4. Technician starts the work order
5. Technician records labor and parts
6. Technician completes the started work order
7. An authorized user releases a room restriction when the work order created one

## Decision and conditional path

The description and business are checked when the work order is created. Assignment eligibility is checked before assignment. Completion is decided only after the work order has been started.

- Yes: the started work order may be completed.
- No: completion is refused and the work order stays open.
- Cancellation is an alternative outcome from created, assigned, or started. It is not a step after completion.

## Alternative flow

The requester may stop before the work order is created. A cancelled work order keeps its history and does not become completed.

## Exception flow

Missing location, inactive module, wrong business, ineligible technician, and completion before start are refused and audited.

## Approval and rejection

Ordinary work-order completion does not require a separate approval. Approval is not applicable to ordinary completion because the specification reserves authority for a room-release override. A room-release override requires supervisor authority.

## Business rules

- BR-00275: A housekeeping maintenance request creates a maintenance record. It does not by itself complete the housekeeping task.
- BR-00278: Occupied, arrival, and vacant rooms may receive different maintenance priority. The priority order is business configuration.
- BR-00285: A work order moves from created to started to completed. Completion requires the work record and does not delete the request history.
- BR-00287: A technician may be assigned only in a business where that person is eligible for maintenance work.
- BR-00288: Parts recorded on a work order reduce inventory only when inventory management is active.
- BR-00289: A room restriction from maintenance remains active until the work order releases it or an authorized user clears it.

## Entity state transitions

Work order: created -> assigned -> started -> completed. Cancelled is an alternative outcome. Room restriction is a separate entity: active -> released.

## Related processes

Preventive maintenance generation is a separate process in SUB-0041. Housekeeping completion is not part of work-order completion.

## Postconditions

The work order is completed, cancelled, or left open after a refusal. The audit entry records the action.

## Related functional requirements

FR-000270 FR-000273 FR-000280 FR-000282 FR-000283 FR-000284

## Expected outcome

The work order reaches the state required by the branch taken.

## Acceptance scenario

Harbor starts and completes WO-10. Completion before start is refused. This is a draft scenario, not an executed software test.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized business]
  S1[Record location and description]
  D1{Are description and business present?}
  S2[Prioritize when occupancy priority is configured]
  S3[Assign an eligible technician]
  S4[Start the work order]
  S5[Record labor and parts]
  D2{Has the work order been started?}
  S6[Complete the work order]
  S7[Release the room restriction when authorized]
  Cancel[Cancel and keep history]
  X[Refuse and audit]
  End[Record the result and audit]
  Start --> S1 --> D1
  D1 -->|Yes| S2 --> S3 --> S4 --> S5 --> D2
  D1 -->|No| X
  D2 -->|Yes| S6 --> S7 --> End
  D2 -->|No| X
  S4 -->|Cancel instead of complete| Cancel --> End
```

## Swimlane

```mermaid
flowchart LR
  subgraph Requester[Requester]
    R1[Record location and description]
  end
  subgraph Supervisor[Maintenance supervisor]
    P1[Prioritize the work order]
    P2[Assign an eligible technician]
  end
  subgraph Technician[Technician]
    T1[Start the work order]
    T2[Record labor and parts]
    T3[Complete the started work order]
  end
  subgraph Control[Business control]
    C1[Refuse completion before start]
  end
  R1 --> P1 --> P2 --> T1 --> T2 --> T3
  T3 --> C1
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> Created
  Created --> Assigned: technician assigned
  Assigned --> Started: work started
  Started --> Completed: completion accepted
  Created --> Cancelled: cancelled
  Assigned --> Cancelled: cancelled
  Started --> Cancelled: cancelled
  Completed --> [*]
  Cancelled --> [*]
```

## Room restriction state diagram

```mermaid
stateDiagram-v2
  [*] --> RestrictionActive
  RestrictionActive --> RestrictionReleased: authorized release
  RestrictionReleased --> [*]
```
""",
    ),
    "cross_module_workflows/XWF-0007.md": doc(
        "XWF-0007 Checkout to housekeeping and room release",
        """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: cross_module
Business objective: Check a guest out, clean and inspect the room, and release the room only when inspection passes and no maintenance restriction remains.
Primary and supporting actors: Front-desk agent, housekeeping attendant, inspector, maintenance supervisor
Trigger: The front-desk agent checks the guest out.
Preconditions: The stay is in house in the authorized property. Housekeeping is active. The actors hold the property permissions.

## Normal flow

1. Front-desk agent checks the guest out
2. System marks the room vacant and dirty
3. Housekeeping attendant cleans the room
4. Inspector inspects the cleaned room
5. System checks whether a maintenance restriction is still active
6. Supervisor or system releases the room when inspection passed and no restriction remains

## Decision and conditional path

The inspection decision is made only after cleaning and inspection have occurred.

- Inspection passed and no maintenance restriction: release the room.
- Inspection failed: open rework, clean again, and reinspect. Do not release the room.
- Maintenance restriction still active: keep the room restricted even if cleaning passed.
- Wrong property or missing permission: refuse and audit.

## Alternative flow

Checkout may be refused earlier if the stay is not ready. That refusal happens before housekeeping starts and does not mark the room released.

## Exception flow

Wrong property, missing permission, failed inspection without rework, and release while a maintenance restriction is active are refused and audited.

## Approval and rejection

Approval is not applicable to ordinary inspection release. A room-release override during an active maintenance restriction requires supervisor authority.

## Business rules

- Checkout marks the room vacant dirty. It does not release the room.
- Inspection follows cleaning.
- Failed inspection creates rework.
- A maintenance restriction blocks release until it is cleared.

## Entity state transitions

Stay: in house -> checked out.
Room: occupied -> vacant dirty -> vacant clean -> released, or vacant dirty -> rework -> vacant clean.
Maintenance restriction, when present: active -> released.

## Related processes

WF-00066 housekeeping end-to-end, WF-00067 cleaning assignment, WF-00068 inspection, XWF-0008 rework.

## Postconditions

The stay is checked out. The room is released only after passed inspection and no active maintenance restriction.

## Related functional requirements

See the housekeeping, room, checkout, and maintenance specifications.

## Expected outcome

The room is released only after the required cleaning, inspection, and restriction checks.

## Acceptance scenario

Harbor checks out room 210, cleans it, passes inspection, and releases it. A failed inspection opens rework. An active maintenance restriction blocks release. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized property]
  S1[Check the guest out]
  S2[Mark the room vacant dirty]
  S3[Clean the room]
  S4[Inspect the cleaned room]
  D1{Did inspection pass?}
  S5[Open rework and clean again]
  S6[Reinspect the room]
  D2{Is a maintenance restriction still active?}
  S7[Release the room]
  Hold[Keep the room restricted]
  X[Refuse and audit]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> S4 --> D1
  D1 -->|Passed| D2
  D1 -->|Failed| S5 --> S6 --> D1
  D2 -->|No| S7 --> End
  D2 -->|Yes| Hold --> End
  S1 -->|Stay not ready or wrong property| X
```

## Swimlane

```mermaid
flowchart LR
  subgraph FrontDesk[Front-desk agent]
    F1[Check the guest out]
  end
  subgraph Attendant[Housekeeping attendant]
    H1[Clean the room]
    H2[Complete rework when inspection fails]
  end
  subgraph Inspector[Inspector]
    I1[Inspect the cleaned room]
    I2[Reinspect after rework]
  end
  subgraph Maintenance[Maintenance supervisor]
    M1[Confirm whether a room restriction remains]
  end
  subgraph Release[Room control]
    R1[Release the room only after pass and no restriction]
  end
  F1 --> H1 --> I1 --> M1 --> R1
  I1 -->|failed| H2 --> I2
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> Occupied
  Occupied --> VacantDirty: checkout
  VacantDirty --> InspectionPending: cleaning finished
  InspectionPending --> VacantClean: inspection passed
  InspectionPending --> ReworkOpen: inspection failed
  ReworkOpen --> InspectionPending: rework cleaned
  VacantClean --> Released: no maintenance restriction
  VacantClean --> Restricted: maintenance restriction remains
  Released --> [*]
```
""",
    ),
    "module_workflows/WF-00152-MOD-050.md": doc(
        "WF-00152 One tenant operates a hotel and a restaurant",
        """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: multi_business
Business objective: Show one tenant operating a hotel business and a restaurant business with separate configuration, context, module activation, and authorization.
Primary and supporting actors: Tenant administrator, hotel business administrator, restaurant business administrator, hotel user, restaurant user
Trigger: The tenant administrator opens the tenant that will operate both business types.
Preconditions: The tenant is active. MBD-001 through MBD-010 remain proposed and are not treated as approved policy.

## Normal flow

1. Tenant administrator confirms the tenant is active
2. Tenant administrator creates the hotel business and the restaurant business
3. Each business administrator configures that business's own settings
4. Tenant administrator records commercial entitlement at tenant level
5. Each business administrator activates only the modules entitled and chosen for that business
6. A user selects one business context before acting
7. Authorization is checked for that user's role in the selected business

## Decision and conditional path

These checks are separate and occur after the inputs each check needs:

- After tenant selection: is the tenant active?
- After business creation: is the requested business one of this tenant's businesses?
- After entitlement is recorded: is the module entitled for the tenant?
- After business activation: is the module activated for the selected business?
- After business context is selected: does the user's role in that business allow the action?

Configuration, business context, module activation, and authorization are not one decision.

## Alternative flow

The hotel may activate maintenance while the restaurant activates restaurant service. Each business keeps its own workflow definitions and running instances.

## Exception flow

A suspended tenant cannot create a business. Activation without entitlement is refused. A user authorized only for the restaurant cannot change hotel records. Selecting no business context refuses the action.

## Approval and rejection

Approval is not applicable to creating the second business. Each business may later configure its own approval policy. Those policies remain business configuration and are not approved by this workflow.

## Business rules

- One tenant may operate multiple business types.
- Tenant entitlement is not the same as business module activation.
- Business records remain in the business that owns them.
- MBD-001 through MBD-010 remain proposed stakeholder decisions.

## Entity state transitions

Tenant: active.
Business: created -> configured -> modules activated.
The hotel maintenance instance and the restaurant service instance have their own lifecycles and are not states of the tenant.

## Related processes

Demonstration scenarios A through E. WF-00153 covers authorized and unauthorized consolidated reporting.

## Postconditions

Hotel and restaurant configuration, activation, and records remain separate inside the same tenant.

## Related functional requirements

See tenant, master-data, and role specifications, including business activation and scoped roles.

## Expected outcome

Each business runs only its activated modules, under the role held in the selected business context.

## Acceptance scenario

The tenant creates Harbor hotel and Harbor restaurant. Maintenance runs only in the hotel. Restaurant service runs only in the restaurant. A restaurant-only user cannot update the hotel work order. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Open the tenant]
  S1[Confirm the tenant is active]
  D1{Is the tenant active?}
  S2[Create hotel and restaurant businesses]
  S3[Configure each business separately]
  S4[Record tenant entitlement]
  D2{Is the module entitled?}
  S5[Activate the module only for the chosen business]
  S6[User selects one business context]
  D3{Does the role in that business allow the action?}
  S7[Perform the action in the selected business]
  X[Refuse and audit]
  End[Keep business records separate]
  Start --> S1 --> D1
  D1 -->|Yes| S2 --> S3 --> S4 --> D2
  D1 -->|No| X
  D2 -->|Yes| S5 --> S6 --> D3
  D2 -->|No| X
  D3 -->|Yes| S7 --> End
  D3 -->|No| X
```

## Swimlane

```mermaid
flowchart LR
  subgraph TenantAdmin[Tenant administrator]
    T1[Create the hotel and restaurant businesses]
    T2[Record tenant entitlement]
  end
  subgraph BusinessAdmin[Business administrator]
    B1[Configure the selected business]
    B2[Activate modules for that business only]
  end
  subgraph BusinessUser[Business user]
    U1[Select business context]
    U2[Perform the authorized action]
  end
  subgraph Control[Authorization]
    C1[Check role in the selected business]
  end
  T1 --> B1 --> T2 --> B2 --> U1 --> C1 --> U2
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> BusinessCreated
  BusinessCreated --> BusinessConfigured: settings saved
  BusinessConfigured --> ModuleActivated: activation accepted
  ModuleActivated --> [*]
```

## Workflow definition and instance lifecycles

```mermaid
stateDiagram-v2
  [*] --> DefinitionDraft
  DefinitionDraft --> DefinitionPublished: published
  DefinitionPublished --> DefinitionDeactivated: deactivated
```

```mermaid
stateDiagram-v2
  [*] --> InstanceRunning
  InstanceRunning --> InstanceCompleted: completed
  InstanceRunning --> InstanceCancelled: cancelled
```
""",
    ),
    "module_workflows/WF-00153-MOD-040.md": doc(
        "WF-00153 Authorized and unauthorized consolidated reporting",
        """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: multi_business
Business objective: Return a business report to an authorized business user, return consolidated results only when consolidated access is granted, and refuse unauthorized consolidation.
Primary and supporting actors: Business report analyst, parent-level manager, tenant administrator
Trigger: A user requests a Harbor report or a Harbor and Quay consolidated report.
Preconditions: Harbor and Quay exist in the tenant. The requester is signed in. MBD-008 remains proposed.

## Normal flow

1. Requester selects the report and the requested business scope
2. System identifies the businesses requested
3. System checks the requester's grant for that scope
4. System returns only the permitted results, or refuses the request

## Decision and conditional path

The grant check occurs after the requested scope is known.

- Business-scoped request with business permission: return that business's results.
- Consolidated request with an explicit consolidated reporting grant: return the permitted consolidated results. This path is documented because Scenario E requires an authorized consolidated result. The grant model remains a proposed reading of unresolved MBD-008, not an approved policy.
- Consolidated request without that grant: refuse the request and audit the refusal.
- Business user requesting another business: refuse the request.

## Alternative flow

A parent-level manager may filter an authorized consolidated report to one business.

## Exception flow

Missing permission, inactive reporting, and a cross-business filter without the grant are refused and audited.

## Approval and rejection

Approval is not applicable to running a report. The consolidated grant is an authorization decision issued by a tenant administrator, not an operational approval of the report contents. Issuance of that grant remains subject to proposed MBD-008.

## Business rules

- Business isolation is the default.
- Consolidated access is not inferred from a parent-company relationship while MBD-008 remains unresolved.
- An unauthorized consolidated request is refused.
- An authorized consolidated request returns the permitted results.

## Entity state transitions

Report request: submitted -> authorized -> results returned, or submitted -> refused.

## Related processes

UC-00015 Scenario E. WF-00042 consolidated reporting grant check.

## Postconditions

The requester receives the permitted results or a refusal. No unauthorized business rows are returned.

## Related functional requirements

FR-000071 FR-000085 and the reporting requirements named in the reporting specifications.

## Expected outcome

Authorized reporting succeeds. Unauthorized consolidation is refused.

## Acceptance scenario

The Harbor manager sees Harbor results only. The granted parent-level manager sees Harbor and Quay. An ungranted consolidated request is refused. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Receive the report request]
  S1[Identify the requested business scope]
  S2[Check the requester grant for that scope]
  D{Is the requested scope permitted?}
  Biz[Return the permitted business results]
  Cons[Return the permitted consolidated results]
  X[Refuse the request and audit]
  End[Record the report outcome]
  Start --> S1 --> S2 --> D
  D -->|Business scope permitted| Biz --> End
  D -->|Consolidated grant present| Cons --> End
  D -->|Scope not permitted| X
```

## Swimlane

```mermaid
flowchart LR
  subgraph Analyst[Business report analyst]
    A1[Request the Harbor report]
  end
  subgraph Manager[Parent-level manager]
    M1[Request Harbor and Quay together]
  end
  subgraph Admin[Tenant administrator]
    T1[Issue or withhold the consolidated grant]
  end
  subgraph Reporting[Reporting service]
    R1[Return permitted results or refuse]
  end
  T1 --> R1
  A1 --> R1
  M1 --> R1
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> RequestSubmitted
  RequestSubmitted --> RequestAuthorized: grant permits the scope
  RequestAuthorized --> ResultsReturned: permitted results returned
  RequestSubmitted --> RequestRefused: grant does not permit the scope
  ResultsReturned --> [*]
  RequestRefused --> [*]
```
""",
    ),
}


EARLY = {
    "module_workflows/WF-00066-MOD-006.md": None,
    "submodule_workflows/WF-00067-SUB-0012.md": None,
    "submodule_workflows/WF-00068-SUB-0013.md": None,
    "submodule_workflows/WF-00051-SUB-0002.md": None,
    "cross_module_workflows/XWF-0008.md": None,
    "module_workflows/WF-00018-MOD-023.md": None,
}


def write_early() -> None:
    (WF / "module_workflows" / "WF-00066-MOD-006.md").write_text(
        doc(
            "WF-00066 Housekeeping management end-to-end operation",
            """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: module_end_to_end
Business objective: Generate, assign, clean, inspect, and release a room.
Primary and supporting actors: Housekeeping supervisor, attendant, inspector
Trigger: A room becomes vacant dirty or a cleaning task is generated.
Preconditions: Housekeeping is active for the property. Minimum room and person records exist. Hotel PMS is optional.

## Normal flow

1. Supervisor generates the cleaning task
2. Supervisor assigns an attendant
3. Attendant cleans the room
4. Inspector inspects the cleaned room
5. Room is released only after inspection passes

## Decision and conditional path

Inspection is decided after cleaning and inspection.

- Passed: release the room if no maintenance restriction is active.
- Failed: create rework and reinspect. Do not release the room.

## Alternative flow

If inspection is not required by business configuration, release may follow cleaning. That configuration is a business setting and is not an approved universal policy.

## Exception flow

Wrong property, missing permission, and release before inspection are refused.

## Approval and rejection

Approval is not applicable to ordinary cleaning completion. Inspection is a quality decision, not an approval of a commercial document.

## Business rules

Cleaning precedes inspection. Failed inspection creates rework. A maintenance restriction blocks release.

## Entity state transitions

Room: vacant dirty -> vacant clean -> released. Rework returns the room to cleaning.

## Related processes

XWF-0007, WF-00067, WF-00068, XWF-0008.

## Postconditions

The room is released or remains in rework.

## Related functional requirements

See the housekeeping specifications.

## Expected outcome

The room is released only after the required inspection path.

## Acceptance scenario

Harbor releases room 210 after passed inspection. Failed inspection opens rework. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized property]
  S1[Generate the cleaning task]
  S2[Assign an attendant]
  S3[Clean the room]
  S4[Inspect the cleaned room]
  D{Did inspection pass?}
  S5[Release the room]
  R1[Create rework]
  X[Refuse and audit]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> S4 --> D
  D -->|Passed| S5 --> End
  D -->|Failed| R1 --> S3
  S1 -->|Wrong property| X
```

## Swimlane

```mermaid
flowchart LR
  subgraph Supervisor[Housekeeping supervisor]
    A1[Generate and assign the cleaning task]
  end
  subgraph Attendant[Attendant]
    A2[Clean the room]
  end
  subgraph Inspector[Inspector]
    A3[Inspect the cleaned room]
  end
  subgraph Control[Room release]
    A4[Release only after inspection passes]
  end
  A1 --> A2 --> A3 --> A4
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> VacantDirty
  VacantDirty --> InspectionPending: cleaned
  InspectionPending --> VacantClean: inspection passed
  InspectionPending --> ReworkOpen: inspection failed
  ReworkOpen --> VacantDirty: rework assigned
  VacantClean --> Released: released
  Released --> [*]
```
""",
        )
    )
    (WF / "submodule_workflows" / "WF-00067-SUB-0012.md").write_text(
        doc(
            "WF-00067 Cleaning assignment and status",
            """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: submodule
Business objective: Assign cleaning and release the room only after the required cleaning and inspection.
Primary and supporting actors: Supervisor, attendant, inspector
Trigger: A cleaning task is generated for a vacant dirty room.
Preconditions: Housekeeping is active. The room and attendant records exist.

## Normal flow

1. Generate the cleaning task
2. Assign the attendant
3. Attendant cleans the room
4. Decide whether inspection is required
5. Inspect when required
6. Release the room when the required checks have passed

## Decision and conditional path

The inspection-required decision is made after cleaning, because release depends on the cleaning result.

- Inspection required and passed: release the room.
- Inspection required and failed: rework.
- Inspection not required: release after cleaning if no maintenance restriction is active.

## Alternative flow

The supervisor may reassign the task before cleaning starts.

## Exception flow

Wrong property, missing attendant, and release before the required inspection are refused.

## Approval and rejection

Approval is not applicable. Release depends on cleaning and inspection results, not on a document approval.

## Business rules

Assignment precedes cleaning. Inspection, when required, precedes release.

## Entity state transitions

Cleaning task: generated -> assigned -> cleaned -> released, or cleaned -> rework.

## Related processes

WF-00068 inspection. XWF-0007 checkout to release.

## Postconditions

The task is released or returned for rework.

## Related functional requirements

See SUB-0012.

## Expected outcome

The room is released only on the permitted branch.

## Acceptance scenario

Harbor assigns and cleans room 210. Inspection is required and passes before release. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized property]
  S1[Generate the cleaning task]
  S2[Assign the attendant]
  S3[Clean the room]
  D1{Is inspection required before release?}
  S4[Inspect the room]
  D2{Did inspection pass?}
  S5[Release the room]
  R1[Create rework]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> D1
  D1 -->|Yes| S4 --> D2
  D1 -->|No| S5
  D2 -->|Passed| S5 --> End
  D2 -->|Failed| R1 --> S3
```

## Swimlane

```mermaid
flowchart LR
  subgraph Supervisor[Supervisor]
    A1[Generate and assign the task]
  end
  subgraph Attendant[Attendant]
    A2[Clean the room]
  end
  subgraph Inspector[Inspector]
    A3[Inspect when required]
  end
  subgraph Control[Release control]
    A4[Release after the required checks]
  end
  A1 --> A2 --> A3 --> A4
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> TaskGenerated
  TaskGenerated --> TaskAssigned: assigned
  TaskAssigned --> TaskCleaned: cleaned
  TaskCleaned --> TaskReleased: released
  TaskCleaned --> ReworkOpen: inspection failed
  TaskReleased --> [*]
```
""",
        )
    )
    (WF / "submodule_workflows" / "WF-00068-SUB-0013.md").write_text(
        doc(
            "WF-00068 Housekeeping inspection and exceptions",
            """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: submodule
Business objective: Inspect a cleaned room and either release it, open rework, or escalate a maintenance finding.
Primary and supporting actors: Inspector, attendant, maintenance supervisor
Trigger: Cleaning is complete and inspection is required.
Preconditions: The cleaning task is cleaned. The inspector is authorized for the property.

## Normal flow

1. Inspector inspects the cleaned room
2. Inspector records pass or fail
3. Passed room is released if no maintenance restriction is active
4. Failed room receives a rework task
5. A maintenance finding is escalated without completing the cleaning task

## Decision and conditional path

The pass or fail decision is made after inspection.

- Pass: release unless a maintenance restriction remains.
- Fail: create rework.
- Maintenance finding: create maintenance work and keep the housekeeping task open.

## Alternative flow

The inspector may record a finding during a passed cleaning inspection.

## Exception flow

Inspection before cleaning, wrong property, and release after failure are refused.

## Approval and rejection

Approval is not applicable. Inspection pass or fail is the operational decision.

## Business rules

Failed inspection creates rework. A maintenance finding does not complete housekeeping.

## Entity state transitions

Inspection: open -> passed or failed. Failed -> rework open.

## Related processes

XWF-0008, XWF-0017.

## Postconditions

The inspection result, rework, or maintenance referral is recorded.

## Related functional requirements

See SUB-0013.

## Expected outcome

The room follows the inspection result.

## Acceptance scenario

Harbor fails inspection of room 210 and opens rework. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start after cleaning]
  S1[Inspect the cleaned room]
  S2[Record pass or fail]
  D{Did inspection pass?}
  S3[Release the room if unrestricted]
  S4[Create rework]
  S5[Escalate a maintenance finding when recorded]
  End[Record the result and audit]
  Start --> S1 --> S2 --> D
  D -->|Passed| S3 --> S5 --> End
  D -->|Failed| S4 --> End
```

## Swimlane

```mermaid
flowchart LR
  subgraph Inspector[Inspector]
    A1[Inspect and record the result]
  end
  subgraph Attendant[Attendant]
    A2[Receive rework when inspection fails]
  end
  subgraph Maintenance[Maintenance supervisor]
    A3[Receive an escalated finding]
  end
  A1 -->|passed| Done[Release if unrestricted]
  A1 -->|failed| A2
  A1 -->|finding| A3
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> InspectionOpen
  InspectionOpen --> InspectionPassed: passed
  InspectionOpen --> InspectionFailed: failed
  InspectionFailed --> ReworkOpen: rework created
  InspectionPassed --> [*]
  ReworkOpen --> [*]
```
""",
        )
    )
    (WF / "cross_module_workflows" / "XWF-0008.md").write_text(
        doc(
            "XWF-0008 Room inspection failure to cleaning rework",
            """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: cross_module
Business objective: Return a failed inspection to cleaning rework and release the room only after reinspection passes.
Primary and supporting actors: Inspector, attendant
Trigger: Inspection fails.
Preconditions: The room has been cleaned and inspected. The inspection result is failed.

## Normal flow

1. Inspector records the failed inspection
2. System creates rework for the attendant
3. Attendant cleans the failed items
4. Inspector reinspects the room
5. Room is released only if reinspection passes

## Decision and conditional path

Reinspection is decided after rework cleaning.

- Reinspection passed: release the room if unrestricted.
- Reinspection failed: keep rework open. This is not a generic refusal of the original inspection.

## Alternative flow

The supervisor may assign a different attendant to the rework.

## Exception flow

Reinspection before rework cleaning, wrong property, and release after failed reinspection are refused.

## Approval and rejection

Approval is not applicable. Reinspection is the operational decision.

## Business rules

Failed inspection keeps the room unreleased. Rework remains open until reinspection passes.

## Entity state transitions

Room: inspection failed -> rework open -> inspection pending -> released or rework open.

## Related processes

WF-00068, XWF-0007.

## Postconditions

The room is released or rework remains open.

## Related functional requirements

See housekeeping specifications.

## Expected outcome

Release occurs only after passed reinspection.

## Acceptance scenario

Harbor fails inspection, completes rework, passes reinspection, and releases the room. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Failed inspection recorded]
  S1[Create rework]
  S2[Attendant completes rework cleaning]
  S3[Reinspect the room]
  D{Did reinspection pass?}
  S4[Release the room]
  S5[Keep rework open]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> D
  D -->|Passed| S4 --> End
  D -->|Failed| S5 --> End
```

## Swimlane

```mermaid
flowchart LR
  subgraph Inspector[Inspector]
    A1[Record failure]
    A2[Reinspect after rework]
  end
  subgraph Attendant[Attendant]
    A3[Complete rework cleaning]
  end
  A1 --> A3 --> A2
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> InspectionFailed
  InspectionFailed --> ReworkOpen: rework created
  ReworkOpen --> ReinspectionPending: rework cleaned
  ReinspectionPending --> Released: reinspection passed
  ReinspectionPending --> ReworkOpen: reinspection failed
  Released --> [*]
```
""",
        )
    )
    (WF / "submodule_workflows" / "WF-00051-SUB-0002.md").write_text(
        doc(
            "WF-00051 Room inventory and status",
            """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: submodule
Business objective: Define room inventory and update room status after the relevant room action.
Primary and supporting actors: Room manager, inspector
Trigger: A room type or physical room is maintained, or a room status changes.
Preconditions: The property exists. The actor is authorized for that property.

## Normal flow

1. Define the room type
2. Add the physical room
3. Update the room status from the operational event
4. Record inspection when the status change requires inspection
5. Apply the inspection result to the room status

## Decision and conditional path

Inspection is decided after inspection is recorded, and only when the status change requires it.

- Inspection passed: set the room to the passed status.
- Inspection failed: set rework required and do not treat the room as released.

## Alternative flow

A room may be updated without inspection when the status change does not require it.

## Exception flow

Duplicate room, wrong property, and release while rework is required are refused.

## Approval and rejection

Approval is not applicable to ordinary room-status maintenance.

## Business rules

Room status follows the operational event. Inspection result changes status only after inspection.

## Entity state transitions

Room: defined -> available or dirty -> inspected -> released or rework required.

## Related processes

WF-00050 room management end-to-end. XWF-0007.

## Postconditions

The room status matches the recorded event.

## Related functional requirements

See SUB-0002.

## Expected outcome

The room status is updated on the correct branch.

## Acceptance scenario

Harbor adds room 210 and records a failed inspection. The room is not released. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized property]
  S1[Define the room type]
  S2[Add the physical room]
  S3[Update room status from the operational event]
  S4[Record inspection when required]
  D{Did the inspection pass?}
  S5[Apply the passed room status]
  S6[Mark rework required]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> S4 --> D
  D -->|Passed| S5 --> End
  D -->|Failed| S6 --> End
  S4 -->|Inspection not required| S5
```

## Swimlane

```mermaid
flowchart LR
  subgraph Manager[Room manager]
    A1[Define the room and update status]
  end
  subgraph Inspector[Inspector]
    A2[Record inspection when required]
  end
  subgraph Control[Room status]
    A3[Apply pass or rework status]
  end
  A1 --> A2 --> A3
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> RoomDefined
  RoomDefined --> RoomDirty: marked dirty
  RoomDirty --> InspectionPending: inspection required
  InspectionPending --> RoomClean: inspection passed
  InspectionPending --> ReworkRequired: inspection failed
  RoomClean --> [*]
```
""",
        )
    )
    (WF / "module_workflows" / "WF-00018-MOD-023.md").write_text(
        doc(
            "WF-00018 Task management end-to-end operation",
            """
Status: Draft Phase 5 workflow corrected after external semantic audit. Not implementation approval.
Workflow type: module_end_to_end
Business objective: Create, assign, perform, and complete a task, with approval or rejection when the business task type requires it.
Primary and supporting actors: Task manager, assignee, approver
Trigger: A task manager creates work in the selected business.
Preconditions: Task management is active. Assignees have the minimum person identity. Configurable Workflow Management is optional.

## Normal flow

1. Configure the business task type, including whether approval is required
2. Create the task
3. Assign eligible employees
4. Assignees perform the checklist and status updates
5. Decide completion according to the task type

## Decision and conditional path

The approval decision is made after the assignees submit the work.

- Approval not required: complete the task.
- Approval required and approved: complete the task.
- Approval required and rejected: return the task to the assignees with a reason.
- Reopen is available only after completion, and only when the role permits it.

## Alternative flow

When Configurable Workflow Management is not entitled or not activated, Task Management uses this built-in task path: business task types, statuses, and the approval flag on the task type. It does not require purchase of Configurable Workflow Management. Published workflow definitions are used only when that module is activated.

## Exception flow

Cross-business assignment without a grant is refused. Completion while a blocking dependency is open is refused unless an authorized override is recorded.

## Approval and rejection

When the task type requires approval, approval and rejection are alternative outcomes. Rejection requires a reason. When the task type does not require approval, approval is not applicable.

## Business rules

A task belongs to one business. Approval, when required, happens before completion is final. MBD-004 remains unresolved for cross-business grants.

## Entity state transitions

Task: open -> in progress -> awaiting approval -> completed, or awaiting approval -> in progress after rejection. Completed -> open when reopened.

## Related processes

WF-00015 configurable workflow. Default task behavior does not depend on that module.

## Postconditions

The task is completed, returned, or refused.

## Related functional requirements

See MOD-023 and SUB-0032.

## Expected outcome

The task follows the business task-type rules.

## Acceptance scenario

Harbor requires approval. Rejection returns the task. A business without Configurable Workflow Management still completes the built-in task path. This is a draft scenario.

## Flowchart

```mermaid
flowchart TD
  Start[Start in the authorized business]
  S1[Configure the task type]
  S2[Create the task]
  S3[Assign eligible employees]
  S4[Perform checklist and status updates]
  D1{Does the task type require approval?}
  S5[Complete the task]
  D2{Approve or reject?}
  S6[Approve and complete]
  S7[Reject with a reason and return the task]
  S8[Reopen a completed task when permitted]
  X[Refuse and audit]
  End[Record the result and audit]
  Start --> S1 --> S2 --> S3 --> S4 --> D1
  D1 -->|No| S5 --> End
  D1 -->|Yes| D2
  D2 -->|Approve| S6 --> End
  D2 -->|Reject| S7 --> End
  D2 -->|Invalid| X
  S5 -->|Reopen permitted| S8
```

## Swimlane

```mermaid
flowchart LR
  subgraph Manager[Task manager]
    A1[Configure, create, and assign]
  end
  subgraph Assignee[Assignee]
    A2[Perform the work]
  end
  subgraph Approver[Approver]
    A3[Approve or reject when required]
  end
  A1 --> A2 --> A3
```

## State diagram

```mermaid
stateDiagram-v2
  [*] --> TaskOpen
  TaskOpen --> TaskInProgress: started
  TaskInProgress --> TaskCompleted: completed without approval
  TaskInProgress --> TaskAwaitingApproval: submitted for approval
  TaskAwaitingApproval --> TaskCompleted: approved
  TaskAwaitingApproval --> TaskInProgress: rejected
  TaskCompleted --> TaskOpen: reopened
  TaskCompleted --> [*]
```
""",
        )
    )


def main() -> None:
    for relative, text in WORKFLOWS.items():
        path = WF / relative
        path.write_text(text)
    write_early()
    print("wrote named workflow corrections")


if __name__ == "__main__":
    main()
