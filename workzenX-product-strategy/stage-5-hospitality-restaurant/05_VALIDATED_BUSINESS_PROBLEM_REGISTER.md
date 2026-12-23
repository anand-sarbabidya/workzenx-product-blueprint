# Validated business problem register

Date: 2026-12-23
Status: Challenged register. Not an approved requirement list.
Rule: a missing public procedure is not a product gap. A common industry problem is not an automatic workzenX opportunity. Review comments are individual experiences unless the help text itself states the constraint.

Classifications:
- Common problem already addressed
- Documented limitation or coordination burden
- Evidence incomplete
- Watch list

## Track A — Hospitality

| ID | Problem | Segment | Classification | Why this class | Evidence | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| HM-PRB-001 | A guest arrives and the assigned room is not ready. | Hotel front desk; independent and enterprise lodging | Common problem already addressed, with configuration and continuation differences | Cloudbeds can block check-in when the clean-room rule is required, and API or bulk check-in bypasses the checklist. OPERA can queue the arrival or prompt the agent to continue, then finish check-in after the room is vacant and clean or inspected. | HR-SRC-002, HR-SRC-003, HR-SRC-013 | High that the problem and controls exist. Medium that continuation remains a daily risk. |
| HM-PRB-002 | A room can look sellable, occupied, dirty, or restricted in ways that do not match. | Revenue, front desk, housekeeping | Documented state distinction | Cloudbeds Dirty rooms remain bookable unless Out of Service or otherwise blocked. OPERA Out of Service can remain sellable. Out of Order is removed from inventory. | HR-SRC-004, HR-SRC-007, HR-SRC-011 | High |
| HM-PRB-003 | Checkout or a room move does not make the vacated room ready. | Housekeeping; front desk | Common problem already addressed | Cloudbeds marks the room Dirty on check-in-related vacancy events and on an in-house move. Historical Mews checkout marks the room dirty. A ready room still needs cleaning and, if configured, inspection. | HR-SRC-004, HR-SRC-005, HR-SRC-008, HR-SRC-027 | High |
| HM-PRB-004 | An external housekeeping completion does not update the owning room condition. | Hotels using a specialist or connected housekeeping tool | Documented integration limitation | Cloudbeds states that completing a Whistle ticket does not update Cloudbeds room condition. | HR-SRC-004 | High for that integration. Not generalized to every vendor. |
| HM-PRB-005 | A restricted room is returned to use while another commitment or an unfinished repair remains. | Front desk; maintenance | Common problem with a documented restoration check | Cloudbeds says a removed block can leave the room unavailable if another reservation, hold, or group block remains. OPERA Out of Order returns at end of day on the through date if status is not changed earlier, using the configured return status. | HR-SRC-007, HR-SRC-010 | High for the documented return rules. Low that automatic return is an unmet need. |
| HM-PRB-006 | Business-date close can be attempted while departures, moves, or folios remain open. | Night audit; managers | Common problem already addressed in the examined OPERA procedure | OPERA end of day stops for unresolved departures, scheduled room moves, open folios, and configured deposit balances. The Cloudbeds night-audit article does not describe those stops. Absence is not claimed. | HR-SRC-006, HR-SRC-012 | High for OPERA. Incomplete for Cloudbeds close blockers. |
| HM-PRB-007 | A guest or internal request is not owned by the stay record alone. | Guest services; departments | Common problem already addressed by specialist ticket tools | ALICE creates guest requests and internal requests with required fields. PMS stay records were not shown as the request owner in the examined PMS articles. | HR-SRC-014 | High that tickets exist. Incomplete for closure and escalation. |
| HM-PRB-008 | A local reservation change is not yet reflected on the channel. | Hotels selling through OTAs | Documented integration burden | Cloudbeds says some OTA changes also need an extranet update, and some channel closeouts are managed in the extranet. | HR-SRC-002, HR-SRC-007 | High for Cloudbeds. Not a general OTA finding. |
| HM-PRB-009 | Housekeeping planning, future lists, and mobile visibility are harder than the daily status board. | Housekeeping managers | Watch list | Help comments describe future planning, reservation notes, and out-of-service rooms missing from a mobile view. Verified help limits are narrower: no housekeeping schedule by guest SMS or WhatsApp; housekeeper entry is not system access; Inspected is not on by default. | HR-SRC-004, HR-SRC-005, HR-SRC-031 | Medium for the verified limits. Low for the comments as defects. |
| HM-PRB-010 | Hotel restaurant charges can post to the wrong stay, or to a stay that must not be charged. | Hotel restaurants; front desk | Common problem already addressed | Simphony lookup shows No Post guests. Assigning a guest does not charge the folio. Room charge excludes No Post guests. | HR-SRC-021, HR-SRC-022 | High |

## Track B — Restaurant

| ID | Problem | Segment | Classification | Why this class | Evidence | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| RM-PRB-001 | An item is ordered, held, sent, voided, or refunded, and stock, kitchen, and payment do not stay aligned. | Full-service and quick-service restaurants | Common problem already addressed, with documented timing rules | Toast deducts item count on Hold, before kitchen fire, and restores it on void. An unsent item can be removed without a void. A refund does not fire a new kitchen ticket. | HR-SRC-015, HR-SRC-016, HR-SRC-018 | High |
| RM-PRB-002 | Staff use the wrong payment exception, so money, the check, or a future prepaid order is left inconsistent. | Servers; managers | Common problem already addressed by a documented decision rule | Toast separates same-day void from later refund. Voiding an item alone does not refund payment. A voided unpaid check cannot be reopened. Future prepaid cancellation should be refunded. | HR-SRC-016, HR-SRC-017 | High |
| RM-PRB-003 | Day close can be reported while checks remain open, or while the device is offline. | Restaurant managers | Documented limitation | Square excludes open checks from the close-of-day report, allows an owner-passcode override of close requirements, and cannot run the report offline. | HR-SRC-019 | High for Square. Not generalized to Toast or Simphony. |
| RM-PRB-004 | Waste is missed, or recorded twice, so on-hand quantity and variance are wrong. | Kitchen; inventory managers | Common problem already addressed, with a documented double-entry warning | MarketMan waste reduces on-hand quantity and says POS-recorded waste must not be entered again. Restaurant365 waste needs a waste account and moves through completion and approval. | HR-SRC-024, HR-SRC-026 | High |
| RM-PRB-005 | A kitchen recall does not reverse a third-party order status. | Delivery and takeaway restaurants | Documented integration limitation | Square says recalling a completed ticket does not remove Ready status on third-party platforms when automatic order update is enabled. | HR-SRC-020 | High for that Square setting. |
| RM-PRB-006 | Table reservation and seating evidence is thin in this pass. | Full-service restaurants | Evidence incomplete | SevenRooms training material describes seating and waitlist. Current help procedures were not opened. OpenTable restaurant procedure was not established. | HR-SRC-028 | Low to medium |
| RM-PRB-007 | Sales-to-ingredient consumption was not verified as a procedure. | Restaurants using recipes | Evidence incomplete | Count, waste, and purchase procedures were opened. A sales depletion procedure was not opened. | HR-SRC-023, HR-SRC-026 | Low |
| RM-PRB-008 | Multi-location counts and purchasing need a location context. | Multi-branch restaurants | Common problem already addressed | Restaurant365 count, waste, and purchase order all require a location. | HR-SRC-023, HR-SRC-024, HR-SRC-025 | High |
| RM-PRB-009 | Approved leave can leave a restaurant or hotel employee scheduled. | Hotels and restaurants using scheduling | Reused Stage 4 problem | This tranche does not revalidate workforce competitors. The accepted finding remains: leave overlap and coverage are already partly addressed, and the remaining opportunity is the leave-to-schedule decision when both modules are active. | Stage 4 WFM-PRB records | As accepted in Stage 4 |

## Problems not converted into workzenX gaps

- Missing Mews current help text.
- Flexkeeping marketing claims.
- Cloudbeds night-audit stops that were not described in the opened article.
- Recipe costing and MarketMan purchasing, which were seen only as marketing.
- Individual Capterra complaints about older void behavior, housekeeping web performance, or login delay.
- Any claim that a shortlisted product lacks reservations, check-in, POS, waste, or purchase orders.

## Problems that still justify a workzenX response

After challenge, the responses that remain useful are coordination and configuration rules, not claims of missing market functions:

1. Keep room sellability, occupancy, cleanliness, and restriction as separate states. HM-PRB-002.
2. When housekeeping is active, show arrival readiness and keep the property’s chosen check-in rule visible, including recorded continuation or bypass. HM-PRB-001.
3. Do not treat checkout, or an external housekeeping completion, as room release. HM-PRB-003, HM-PRB-004.
4. Do not treat a channel-local change as externally complete while the channel update is still pending. HM-PRB-008.
5. Keep hotel room charge blocked for No Post and unfinished until the folio tender is recorded. HM-PRB-010.
6. Keep restaurant stock, kitchen, and payment exception states consistent, including Hold depletion and void restoration. RM-PRB-001, RM-PRB-002.
7. When restaurant close requirements are overridden, keep excluded open checks and the override visible. RM-PRB-003.
8. Record waste once. RM-PRB-004.
9. Apply Stage 4 leave and coverage decisions only when the relevant workforce modules are active for that business. RM-PRB-009.
