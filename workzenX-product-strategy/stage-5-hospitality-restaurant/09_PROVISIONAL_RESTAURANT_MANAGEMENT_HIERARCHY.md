# Provisional Restaurant Management hierarchy

Date: 2026-12-23
Status: Provisional research hierarchy. Canonical IDs are referenced, not changed.
No new canonical module or submodule is introduced.
MOD-017 is a restaurant operating module. It is not the only way to take a payment.

## Bundle reading and modules

Restaurant Management is treated here as a configurable operating set, not as an approved commercial bundle. The baseline does not currently name a restaurant solution-bundle module equivalent to MOD-001. This tranche does not add one.

| Layer | ID | Name | Role in this tranche | Standalone reading |
| --- | --- | --- | --- | --- |
| Module | MOD-017 | Restaurant management | Outlet operation beyond the payment register, including kitchen coordination where used. | Needs business context. DEP-0095. Can keep a kitchen ticket and leave settlement pending if POS is absent. DEP-0083. |
| Module | MOD-018 | Point of sale | Outlet checks, menu items, payment on the check. | Viable standalone candidate. Payment can be recorded locally if payment management is absent. DEP-0084. |
| Module | MOD-019 | Dining reservations | Table booking and visit. | Viable standalone candidate. Can seat without a restaurant table record. DEP-0085. |
| Shared module | MOD-042 | Inventory and warehouse | Storerooms, counts, movements, waste when inventory is active. | Not required for a POS-only check. |
| Shared module | MOD-041 | Procurement | Purchase orders and supplier ordering. | Optional to inventory. DEP-0061. |
| Shared module | MOD-039 | Payment management | Business payment and refund when that module is active. | Optional to POS. |
| Adjacent hotel modules | MOD-004, MOD-005 | Front desk and folio | Room charge for a hotel restaurant. | Inactive for a standalone restaurant. |
| Workforce | MOD-031, MOD-033 | Attendance and scheduling | Shift and clock context. | Reused from Stage 4. Not required to open a check. |

## Submodules already in the baseline

| Submodule | Module | Use in the hierarchy |
| --- | --- | --- |
| SUB-0025 | MOD-017 | Restaurant operations |
| SUB-0086 | MOD-017 | Recipes, food cost, and outlet exceptions. Baseline note already lists waste, room service, and minibar as intended functions with unresolved mandate seeds. |
| SUB-0026 | MOD-018 | Outlet checks and menu |
| SUB-0027 | MOD-019 | Dining booking |
| SUB-0064 | MOD-042 | Storerooms and sites |
| SUB-0084 | MOD-042 | Stock movements and counts |
| SUB-0062 | MOD-041 | Requisitions and purchase orders |
| SUB-0063 | MOD-041 | Procurement approval |
| SUB-0059 | MOD-039 | Payment capture and refund |

## Features that stay inside existing records

These are operating distinctions found in the research. They are not new modules.

- Send, hold, stay, void, refund, and comp are POS check states on MOD-018.
- Kitchen ticket, prep completion, expo completion, and recall are restaurant or POS operating states. This tranche does not create a kitchen module.
- Table, seat, waitlist, and dining status stay with MOD-019 and, when active, MOD-017.
- Takeaway and delivery are order channels on the same check, not a separate product.
- Hotel room service is an outlet exception already noted on SUB-0086, and it posts through POS and folio when those modules are active.
- End-of-day restaurant close is a POS operating close. It is not hotel night audit.

## Operating-model configuration, not separate hierarchies

| Model | Modules typically active | What changes |
| --- | --- | --- |
| Full-service | MOD-018, often MOD-017 and MOD-019 | Table, hold, send, kitchen, and later settlement |
| Quick-service | MOD-018, kitchen path optional | Order can fire with less table control. Send and Hold may be optional. |
| Takeaway or delivery | MOD-018, channel integration optional | Channel status and kitchen status can diverge |
| Hotel-operated restaurant | MOD-018 plus hotel stay and folio | Room charge and No Post |
| POS and inventory only | MOD-018 and MOD-042 | Checks, stock, and replenishment without dining reservations |

## What this hierarchy does not decide

- Whether restaurant management should later become a named solution bundle.
- Whether kitchen display is a feature of MOD-017 or MOD-018.
- Recipe depth, because sales-depletion procedure was not verified.
- Seating procedure depth, because SevenRooms evidence is only partial.
- Canonical reconciliation, which is not authorized in this tranche.
