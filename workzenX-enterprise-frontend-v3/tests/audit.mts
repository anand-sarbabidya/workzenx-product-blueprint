import assert from "node:assert/strict";
import { apply, buildScenario, canReadBusiness, initialState } from "../src/sim/engine";
import { businessDataset } from "../src/sim/connected";
import { searchCatalog } from "../src/sim/catalog";
import { approvalInbox, notifications, searchRecords } from "../src/access";
import { visibleAudit } from "../src/sim/engine";
import { guideStep } from "../src/guide";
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

check("AUDIT-suspended-user-cannot-read", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "suspend", { id: "laila" });
  state = run(state, "role", { role: "frontDesk" });
  const businessId = state.currentBusinessId!;
  assert.equal(canReadBusiness(state, businessId), false);
  assert.equal(searchRecords(state, "Room").length, 0);
});

check("AUDIT-disabled-customer-cannot-search", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "superadmin" });
  state = run(state, "disable-customer");
  state = run(state, "role", { role: "frontDesk" });
  assert.equal(canReadBusiness(state, state.currentBusinessId), false);
  assert.equal(searchRecords(state, "Room").length, 0);
  assert.equal(approvalInbox(state).length, 0);
});

check("AUDIT-software-guide-invites-before-readiness", () => {
  let state = initialState();
  for (const [action, payload] of [
    ["publish-catalog", {}],
    ["publish-template", { id: "tpl-software" }],
    ["register-customer", { name: "Cedar Works", contact: "Amina Rahman" }],
    ["invite-admin", {}],
    ["accept", { id: "amina" }],
    ["role", { role: "tenantAdmin" }],
    ["save-company", {}],
    ["create-business", { type: "software", name: "Cedar Studio", location: "Dhaka" }],
    ["preview-template", { id: "tpl-software" }],
    ["master-data", { field: "employee" }],
  ] as const) state = run(state, action, payload);
  const step = guideStep(state);
  assert.match(step.label.toLowerCase(), /invite|activat|member/);
  assert.equal(step.view, "people");
});

check("AUDIT-hotel-attendance-dataset", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "add-module", { id: "MOD-031" });
  assert.equal(state.notice?.kind, "ok", state.notice?.text);
  state = run(state, "invite-employee", { id: "sohana" });
  state = run(state, "accept", { id: "sohana" });
  state = run(state, "assign-role", { id: "sohana", role: "employee" });
  const business = state.businesses[0];
  const data = businessDataset(state, business);
  assert.equal(business.modules.includes("MOD-031"), true);
  assert.ok("employees" in data && data.employees.length > 0);
  assert.ok("attendance" in data && data.attendance.every((item) => item.businessId === business.id));
});

check("AUDIT-catalog-not-truncated", () => {
  const resultsAll = searchCatalog("", "all");
  assert.equal(resultsAll.modules.length, 59);
  assert.equal(resultsAll.submodules.length, 86);
  assert.equal(resultsAll.features.length, 443);
});

check("AUDIT-selected-reservation-updates-that-record", () => {
  let state = buildScenario("hotel");
  const business = state.businesses[0];
  const before = businessDataset(state, business);
  assert.equal(before.kind, "hotel");
  if (before.kind !== "hotel") return;
  const target = before.reservations.find((item) => item.status === "arriving" && item.room !== "204");
  assert.ok(target);
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "check-in", { id: target!.id });
  assert.equal(state.notice?.kind, "ok", state.notice?.text);
  const after = businessDataset(state, business);
  if (after.kind !== "hotel") return;
  assert.equal(after.reservations.find((item) => item.id === target!.id)?.status, "in-house");
  assert.equal(state.operations[business.id].hotel.reservation, "none");
});

check("AUDIT-new-customer-journeys", () => {
  for (const journey of [
    { type: "hotel", template: "tpl-hotel", name: "Cedar Hotel", members: [["laila", "frontDesk"], ["mina", "housekeeper"], ["rahim", "inspector"]] },
    { type: "restaurant", template: "tpl-restaurant", name: "Cedar Kitchen", members: [["nadia", "server"], ["imran", "kitchen"]] },
    { type: "software", template: "tpl-software", name: "Cedar Studio", members: [["farhan", "manager"], ["sohana", "employee"]] },
    { type: "attendance", template: "tpl-attendance", name: "Cedar Desk", members: [["sohana", "employee"], ["farhan", "approver"]] },
  ] as const) {
    let state = initialState();
    state = run(state, "publish-catalog");
    state = run(state, "publish-template", { id: journey.template });
    state = run(state, "register-customer", { name: "Cedar Works", contact: "Amina Rahman" });
    state = run(state, "invite-admin");
    state = run(state, "accept", { id: "amina" });
    state = run(state, "role", { role: "tenantAdmin" });
    state = run(state, "save-company");
    state = run(state, "create-business", { type: journey.type, name: journey.name, location: "Dhaka" });
    for (const [id] of journey.members) {
      state = run(state, "invite-employee", { id });
      state = run(state, "accept", { id });
    }
    state = run(state, "preview-template", { id: journey.template });
    if (journey.type === "hotel") {
      state = run(state, "master-data", { field: "property" });
      state = run(state, "master-data", { field: "rooms" });
      state = run(state, "master-data", { field: "inspection", value: "yes" });
    } else if (journey.type === "restaurant") {
      state = run(state, "master-data", { field: "outlet" });
      state = run(state, "master-data", { field: "menu" });
      state = run(state, "master-data", { field: "storeroom" });
    } else {
      state = run(state, "master-data", { field: "employee" });
    }
    state = run(state, "check-readiness");
    assert.equal(state.businesses[0].workspace, "ready", `${journey.type}: ${state.notice?.text}`);
    state = run(state, "activate-workspace");
    for (const [id, role] of journey.members) state = run(state, "assign-role", { id, role });
    const first = journey.members[0];
    state = run(state, "role", { role: first[1] });
    if (journey.type === "hotel") state = run(state, "reserve");
    if (journey.type === "restaurant") state = run(state, "open-check");
    if (journey.type === "software") state = run(state, "create-task", { title: "Confirm owner" });
    if (journey.type === "attendance") state = run(state, "clock-in");
    assert.equal(state.notice?.kind, "ok", `${journey.type} first operation: ${state.notice?.text}`);
  }
});

check("AUDIT-admin-search-notifications-audit-respect-status", () => {
  let suspended = buildScenario("hotel");
  suspended = run(suspended, "role", { role: "superadmin" });
  suspended = run(suspended, "suspend", { id: "amina" });
  suspended = run(suspended, "role", { role: "tenantAdmin" });
  assert.equal(searchRecords(suspended, "Laila").length, 0);
  assert.equal(notifications(suspended).length, 0);
  assert.equal(visibleAudit(suspended).length, 0);

  let disabled = buildScenario("hotel");
  disabled = run(disabled, "role", { role: "superadmin" });
  disabled = run(disabled, "disable-customer");
  assert.equal(searchRecords(disabled, "Laila").length, 0);
  assert.equal(notifications(disabled).length, 0);
  assert.equal(visibleAudit(disabled).length, 0);
  disabled = run(disabled, "role", { role: "tenantAdmin" });
  assert.equal(searchRecords(disabled, "Amina").length, 0);
  assert.equal(notifications(disabled).length, 0);
  assert.equal(visibleAudit(disabled).length, 0);
});

check("AUDIT-hotel-attendance-only-skips-hotel-roles", () => {
  let state = initialState();
  for (const [action, payload] of [
    ["publish-catalog", {}],
    ["publish-template", { id: "tpl-attendance" }],
    ["register-customer", { name: "Cedar Works", contact: "Amina Rahman" }],
    ["invite-admin", {}],
    ["accept", { id: "amina" }],
    ["role", { role: "tenantAdmin" }],
    ["save-company", {}],
    ["create-business", { type: "hotel", name: "Cedar Lodge", location: "Dhaka" }],
    ["empty-start", {}],
    ["toggle-module", { id: "MOD-031" }],
    ["master-data", { field: "employee" }],
  ] as const) state = run(state, action, payload);
  assert.deepEqual(state.businesses[0].selected, ["MOD-031"]);
  const step = guideStep(state);
  assert.match(step.label, /Sohana|Farhan|employee|approver/i);
  assert.doesNotMatch(`${step.label} ${step.detail}`, /Front desk|Housekeep|Inspector|Laila|Mina|Rahim/i);
  assert.equal(step.view, "people");
});

const failed = results.filter((item) => !item.ok);
for (const item of results) console.log(`${item.ok ? "PASS" : "FAIL"} ${item.id} ${item.ok ? "" : item.detail}`);
if (failed.length) {
  console.error(`${failed.length} failed`);
  process.exit(1);
}
console.log(`${results.length} passed`);
