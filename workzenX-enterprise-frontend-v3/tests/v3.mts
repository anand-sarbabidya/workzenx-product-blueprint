import assert from "node:assert/strict";
import { apply, buildScenario, canReadBusiness, initialState, visibleAudit } from "../src/sim/engine";
import { businessDataset } from "../src/sim/connected";
import { approvalInbox, searchRecords } from "../src/access";
import { loadScenario } from "../src/store";
import type { SimState } from "../src/sim/types";

function run(state: SimState, action: string, payload: Record<string, string> = {}) {
  return apply(state, action, payload);
}

const results: { id: string; ok: boolean; detail: string }[] = [];
function check(id: string, fn: () => void) {
  try {
    fn();
    results.push({ id, ok: true, detail: "passed" });
  } catch (error) {
    results.push({ id, ok: false, detail: error instanceof Error ? error.message : String(error) });
  }
}

check("custom-customer-name", () => {
  let state = initialState();
  state = run(state, "publish-catalog");
  state = run(state, "register-customer", { name: "Harbor Group", contact: "Samira Haque" });
  assert.equal(state.customer?.name, "Harbor Group");
  state = run(state, "register-customer", { name: "A" });
  assert.equal(state.notice?.kind, "block");
});

check("checkout-creates-housekeeping-work", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "reserve");
  state = run(state, "assign-room");
  state = run(state, "check-in");
  state = run(state, "checkout");
  const business = state.businesses[0];
  const data = businessDataset(state, business);
  assert.equal(data.kind, "hotel");
  if (data.kind !== "hotel") return;
  assert.equal(state.operations[business.id].hotel.roomState, "dirty");
  assert.equal(data.housekeeping[0]?.room, "204");
  assert.equal(data.housekeeping[0]?.status, "queued");
});

check("purchase-receipt-updates-inventory", () => {
  let state = buildScenario("restaurant");
  const before = state.operations[state.currentBusinessId!].stock.onHand;
  state = run(state, "role", { role: "buyer" });
  state = run(state, "request-purchase");
  state = run(state, "confirm-order");
  assert.equal(state.operations[state.currentBusinessId!].stock.onHand, before);
  state = run(state, "receive-order");
  assert.equal(state.operations[state.currentBusinessId!].stock.onHand, before + 6);
});

check("leave-approval-updates-inbox", () => {
  let state = buildScenario("holdings");
  const attendance = state.businesses.find((item) => item.type === "attendance")!;
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "business", { id: attendance.id });
  state = run(state, "add-module", { id: "MOD-032" });
  state = run(state, "role", { role: "employee" });
  state = run(state, "request-leave");
  state = run(state, "role", { role: "approver" });
  assert.equal(approvalInbox(state).some((item) => item.title === "Leave request"), true);
  state = run(state, "decide-leave", { decision: "approve" });
  assert.equal(state.operations[attendance.id].leave.status, "approved");
  assert.equal(approvalInbox(state).some((item) => item.title === "Leave request"), false);
});

check("search-and-audit-respect-membership", () => {
  let state = buildScenario("holdings");
  state = run(state, "role", { role: "frontDesk" });
  const hits = searchRecords(state, "Room");
  const hotel = state.businesses.find((item) => item.type === "hotel")!;
  assert.equal(hits.every((hit) => hit.businessId === hotel.id || hit.businessId === ""), true);
  const kitchen = state.businesses.find((item) => item.type === "restaurant")!;
  assert.equal(canReadBusiness(state, kitchen.id), false);
  assert.equal(visibleAudit(state).some((entry) => entry.businessId === kitchen.id), false);
});

check("workflow-stage-actor-and-version", () => {
  let state = buildScenario("software");
  state = run(state, "role", { role: "manager" });
  state = run(state, "select-workflow-template", { id: "wf-incident" });
  state = run(state, "start-workflow");
  state = run(state, "complete-workflow-stage");
  assert.equal(state.notice?.kind, "block");
  state = run(state, "role", { role: "employee" });
  state = run(state, "complete-workflow-stage");
  assert.equal(state.notice?.kind, "block");
  state = run(state, "record-workflow-input", { value: "Kitchen display stalled" });
  state = run(state, "complete-workflow-stage");
  assert.equal(state.operations[state.currentBusinessId!].workflow.stageIndex, 1);
  state = run(state, "role", { role: "manager" });
  state = run(state, "edit-workflow");
  assert.equal(state.operations[state.currentBusinessId!].workflow.instanceVersion, 1);
  assert.equal(state.operations[state.currentBusinessId!].workflow.definitionVersion, 2);
});

check("harbor-scenario-renames-tenant", () => {
  const state = loadScenario("harbor");
  assert.equal(state.customer?.name, "Harbor Group");
  assert.equal(state.businesses.some((item) => item.name.startsWith("Harbor")), true);
});

check("business-switch-revalidates-role", () => {
  let state = buildScenario("holdings");
  state = run(state, "role", { role: "frontDesk" });
  const hotel = state.currentBusinessId;
  const kitchen = state.businesses.find((item) => item.type === "restaurant")!.id;
  state = run(state, "business", { id: kitchen });
  assert.equal(state.notice?.kind, "block");
  assert.equal(state.currentBusinessId, hotel);
  assert.equal(state.role, "frontDesk");
});

const failed = results.filter((item) => !item.ok);
for (const item of results) console.log(`${item.ok ? "PASS" : "FAIL"} ${item.id} ${item.ok ? "" : item.detail}`);
if (failed.length) {
  console.error(`${failed.length} failed`);
  process.exit(1);
}
console.log(`${results.length} passed`);
