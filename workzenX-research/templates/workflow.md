# WF-XXXXX — Workflow name

- Associated module:
- Associated submodule:
- Workflow type: module, submodule, or cross-module
- Industry context: general / hospitality-specific / cross-industry
- Verification status:

## Business objective

## Actors

- Primary actor:
- Supporting actors:

## Trigger

## Preconditions

## Required inputs

## Process steps

| Step | Actor | Action | System behavior | Status change |
| --- | --- | --- | --- | --- |

## Decision points

| Decision | Condition | Next step |
| --- | --- | --- |

## Approvals, notifications, and escalation

## Alternative paths

## Exception paths

## Failure handling

## Cancellation or reversal

## Final outputs

## Postconditions

## Audit trail

## Cross-module fields

Required when workflow type is cross-module:

- Participating modules:
- Process owner:
- Data exchanged:
- Synchronization requirements:
- Integration failure handling:
- Reconciliation requirements:
- Duplicate transaction prevention:
- Standalone alternatives:

## Related use cases, rules, requirements, and acceptance criteria

## Source references

## Diagrams

### Flowchart

```mermaid
flowchart TD
  A[Step 1] --> B{Decision}
  B -->|Condition| C[Step 2]
  B -->|Other condition| D[Exception path]
```

### Role-based process

```mermaid
flowchart TD
  subgraph ActorA[Primary actor]
    A1[Step 1]
  end
  subgraph System[System]
    S1[Step 2]
  end
  A1 --> S1
```

### State transitions

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted
  Submitted --> Approved
  Submitted --> Rejected
```

### Sequence

```mermaid
sequenceDiagram
  participant A as Primary actor
  participant S as System
  A->>S: Submit
  S-->>A: Result
```

Replace example diagrams with the actual workflow before marking the workflow complete.
