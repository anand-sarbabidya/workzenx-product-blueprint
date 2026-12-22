# Stage A targeted correction report

Status: Draft corrections applied before management visual workflow design. Historical identifiers retained.

## Workflow corrections

- WF-00171 now records a metasearch bid or match action and does not change the stored rate.
- WF-00172 now adds or archives a menu item. Check payment remains WF-00127.
- WF-00173 now records an unpaid supplier payable.
- WF-00174 now records a cash or bank movement without reconciling a statement.
- WF-00175 now schedules or cancels a wake-up call.
- WF-00176 now maintains a guest itinerary without replacing the reservation.
- WF-00177 now records a stock count and variance without an automatic balance change.
- WF-00167 through WF-00170 diagrams now decide before the record is stored.

## Diagram corrections found during preparation

- XWF-0005 asked whether the stay was ready for checkout before check-in.
- XWF-0010 asked whether the request was completed before the work was completed.
- XWF-0011 and WF-00063 asked whether the balance was clear before payment.
- WF-00064 asked whether an adjustment was authorized after the adjustment.
- WF-00128 recorded arrival, cancellation, or no-show before asking whether the guest arrived.
- WF-00149 placed the Hotel PMS question after service and used a truncated branch. Restaurant service does not require Hotel PMS.
- WF-00151 asked whether procurement was active after the count and adjustment.
- WF-00154 asked whether the room was occupied after the repair was completed.
- WF-00155 asked whether the tee time was open after the booking was completed.
- WF-00159 asked whether the work order was started after completion.
- WF-00162 asked whether the menu item was active after payment and close.
- WF-00164 asked whether both storerooms belonged to the business after the transfer.
- WF-00165 asked whether the service period was open after the ticket was prepared.
- Truncated swimlane actor labels were replaced with the responsible role.

## Traceability corrections

- TR-000444 WF-00001: FR-000026 -> FR-000064
- TR-000447 WF-00009: FR-000020 -> FR-000074
- TR-000455 XWF-0004: FR-000026 -> FR-000065
- TR-000460 WF-00030: FR-000088 -> FR-000093
- TR-000467 WF-00060: FR-000130 -> FR-000145
- TR-000474 XWF-0007: FR-000130 -> FR-000254
- TR-000475 XWF-0008: FR-000133 -> FR-000256
- TR-000476 XWF-0009: FR-000129 -> FR-000284
- TR-000480 XWF-0013: FR-000130 -> FR-000235
- TR-000481 XWF-0014: FR-000126 -> FR-000127
- TR-000498 WF-00132: FR-000270 -> FR-000280
- TR-000515 XWF-0015: FR-000277 -> FR-000291
- TR-000516 XWF-0016: FR-000270 -> FR-000294
- TR-000517 XWF-0017: FR-000133 -> FR-000270
- TR-000528 WF-00152: FR-000026 -> FR-000034
- TR-000529 WF-00153: FR-000300 -> FR-000334
- TR-000530 WF-00154: FR-000270 -> FR-000284
- TR-000535 WF-00159: FR-000270 -> FR-000280
- TR-000539 WF-00163: FR-000301 -> FR-000314
- TR-000540 WF-00164: FR-000276 -> FR-000294
- TR-000541 WF-00165: FR-000399 -> FR-000405
- TR-000543 WF-00171: FR-000350 -> FR-000355
- TR-000544 WF-00175: FR-000341 -> FR-000356
- TR-000545 WF-00176: FR-000341 -> FR-000353
- TR-000546 WF-00172: FR-000386 -> FR-000401
- TR-000547 WF-00177: FR-000293 -> FR-000296
- TR-000548 WF-00173: FR-000313 -> FR-000315
- TR-000549 WF-00174: FR-000313 -> FR-000316
- TR-000550 WF-00167: FR-000407 -> FR-000408
- TR-000551 WF-00168: FR-000407 -> FR-000409
- TR-000552 WF-00169: FR-000407 -> FR-000410
- TR-000553 WF-00170: FR-000407 -> FR-000411

The other records among TR-000444 through TR-000553 were reviewed. Module end-to-end traces that name a primary operation of that module were retained when the requirement is part of the named process. Records that pointed at a different operation were retargeted.

## Dependency correction

DEP-0009 remains optional. If Configurable Workflow Management is absent, Task Management uses its default task path and does not block operation.
