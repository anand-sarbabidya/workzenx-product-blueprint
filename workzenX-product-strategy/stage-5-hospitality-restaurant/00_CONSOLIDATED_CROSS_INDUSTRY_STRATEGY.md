# Consolidated cross-industry strategy

Date: 2026-12-23
Status: Provisional strategy for stakeholder approval. Not canonical reconciliation and not an approved product design.
Tracks: Hospitality Management and Restaurant Management were researched separately and are reconciled here.

## Purpose

The research supports one configurable management platform. A customer activates the modules needed for a hotel, a restaurant, or both. Shared systems are reused. Industry records and handoffs are added only where the lifecycle requires them.

This strategy does not create separate disconnected products. It also does not require every customer to activate every module.

## What the two tracks established

Hospitality operations depend on a stay lifecycle: reservation, room state, check-in, housekeeping, folio, checkout, and business-date close. Restaurant operations depend on a service lifecycle: outlet context, order, kitchen preparation where used, payment exception, stock where tracked, and day close. A hotel restaurant adds a room-charge handoff. It does not merge the two lifecycles into one record.

The examined products already cover the market-standard controls for these lifecycles. The remaining workzenX opportunity is to keep unsafe or unfinished states visible, to run a handoff only when both modules are active, and to let a narrower customer finish the cycle they activated.

## Shared functionality reconciled with Workforce Management

The accepted Stage 4 workforce findings remain in force.

| Workforce finding | Reconciliation in this tranche |
| --- | --- |
| Missed-punch handling and coverage tools are market-standard. | Unchanged. Hotel and restaurant operations do not create a second attendance or coverage system. |
| Remaining opportunities are leave-to-schedule decision, visible payroll readiness, standalone activation, and location readiness. | Reused only when those workforce modules are active for the hotel or restaurant business. HM-JRN-011. |
| Coverage stays in MOD-033. Timesheets stay in MOD-031. | Unchanged. |
| Attendance-only does not require hotel or restaurant modules. | Restated as configuration 6. |
| Hotel and restaurant workforce rows in Stage 4 were boundary statements only. | This tranche adds the industry cycles. It does not convert Unifocus or 7shifts labor evidence into hospitality or restaurant requirements. |
| MBD-001 to MBD-010 and GAP-0018 remain open. | Still open. Multi-business hotel and restaurant operation stays inside one business context until those decisions are made. |
| Minimum employee record is pending confirmation. | Still pending. Industry modules do not redefine it. |

Square close of day can require clock-out. That requirement applies only if the restaurant configured it and attendance is active. It does not make attendance mandatory for POS.

## Shared systems

Inventory, procurement, payment, maintenance, tasks, reporting, notifications, and identity are shared. Hospitality uses them for rooms, folios, and restrictions. Restaurant uses them for checks, stock, waste, and purchasing. The owning record stays with the shared module. The industry module owns the stay, room, request, check, or kitchen state that caused the handoff.

MOD-001 remains the hotel solution bundle. Restaurant management remains a configurable set of MOD-017, MOD-018, and optional shared modules. No new canonical module is proposed.

## Differentiation position

No superiority is claimed.

The strongest review candidates are:

1. Recorded arrival readiness when the property rule requires a ready room.
2. Room release only when the owning room condition is ready.
3. Visible restaurant close override and excluded open checks.
4. Pending external channel or delivery status.
5. Configurable module selection, still a hypothesis until activation scope is decided.

Market-standard functions are not presented as gaps. A function not found in this pass is not treated as absent.

## Configuration position

The ten configurations in the configuration assessment are functional examples. They show that a hotel can operate without a restaurant, a restaurant can operate with POS and inventory, and an attendance-only customer needs neither industry set. They are not prices or packages.

## Stop

This strategy waits for stakeholder approval. It does not start prototype development, architecture, implementation, pricing, canonical reconciliation, or the next enterprise research tranche.
