# WF-XXXXX — Workflow name

- Associated module:
- Associated submodule:
- Workflow type: module, submodule, or cross-module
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

## Related use cases, rules, and requirements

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

Use one subgraph per actor. Step numbers must match the process table.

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

Include when the workflow changes a record lifecycle.

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted
  Submitted --> Approved
  Submitted --> Rejected
```

### Sequence

Include for complex cross-module interaction.

```mermaid
sequenceDiagram
  participant A as Primary actor
  participant S as System
  A->>S: Submit
  S-->>A: Result
```

Replace these example diagrams with the actual workflow. Do not leave the example in a completed workflow.
