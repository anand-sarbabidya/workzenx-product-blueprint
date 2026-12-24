import assert from "node:assert/strict";
import { apply, buildScenario, canReadBusiness, initialState, visibleAudit } from "../src/sim/engine";
import { businessDataset } from "../src/sim/connected";
import { hotelSeed, restaurantSeed, softwareSeed } from "../src/sim/dataset";
import { CANONICAL } from "../src/sim/catalog";
import type { SimState } from "../src/sim/types";

function run(state: SimState, action: string, payload: Record<string, string> = {}) {
  return apply(state, action, payload);
}

function blocked(state: SimState) {
  assert.equal(state.notice?.kind, "block", state.notice?.text ?? "expected a block");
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

check("catalog-counts", () => {
  assert.equal(CANONICAL.modules.length, 59);
  assert.equal(CANONICAL.submodules.length, 86);
  assert.equal(CANONICAL.features.length, 443);
});

check("A1-records-per-business", () => {
  let state = buildScenario("two-attendance");
  const first = state.businesses[0].id;
  const second = state.businesses[1].id;
  assert.notEqual(first, second);
  state = run(state, "role", { role: "employee" });
  state = run(state, "business", { id: first });
  state = run(state, "clock-in");
  assert.equal(state.operations[first].attendance.clockIn, "09:02");
  assert.equal(state.operations[second].attendance.clockIn, null);
});

check("A2-unique-same-type-ids", () => {
  const state = buildScenario("two-attendance");
  assert.equal(state.businesses.length, 2);
  assert.equal(state.businesses[0].type, "attendance");
  assert.equal(state.businesses[1].type, "attendance");
  assert.notEqual(state.businesses[0].id, state.businesses[1].id);
});

check("A3-employee-cannot-disable-customer", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "employee" });
  state = run(state, "disable-customer");
  blocked(state);
  assert.equal(state.customer?.status, "active");
  state = run(state, "restore-customer");
  blocked(state);
});

check("A4-role-does-not-create-membership", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "tenantAdmin" });
  const businessId = state.currentBusinessId!;
  const farhan = state.people.find((item) => item.id === "rahim")!;
  assert.equal(farhan.businessIds.includes(businessId), false);
  state = run(state, "assign-role", { id: "rahim", role: "employee" });
  blocked(state);
  const after = state.people.find((item) => item.id === "rahim")!;
  assert.equal(after.businessIds.includes(businessId), false);
  assert.equal(after.workspaceMembership[businessId], undefined);
});

check("A5-activation-requires-ready", () => {
  let state = initialState();
  state = run(state, "publish-catalog");
  state = run(state, "register-customer");
  state = run(state, "invite-admin");
  state = run(state, "accept", { id: "amina" });
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "save-company");
  state = run(state, "create-business", { type: "attendance", name: "Desk", location: "Dhaka" });
  state = run(state, "preview-template", { id: "tpl-attendance" });
  state = run(state, "master-data", { field: "employee" });
  state = run(state, "activate-workspace");
  blocked(state);
  assert.notEqual(state.businesses[0].workspace, "active");
  state = run(state, "check-readiness");
  assert.equal(state.businesses[0].workspace, "ready");
  state = run(state, "activate-workspace");
  assert.equal(state.businesses[0].workspace, "active");
});

check("A6-active-reconfiguration-blocked", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "toggle-module", { id: "MOD-032" });
  blocked(state);
  state = run(state, "master-data", { field: "inspection", value: "yes" });
  blocked(state);
});

check("A7-history-after-deactivation", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "employee" });
  state = run(state, "clock-in");
  state = run(state, "clock-out");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "deactivate-attendance");
  const business = state.businesses[0];
  assert.equal(business.modules.includes("MOD-031"), false);
  assert.equal(state.operations[business.id].attendance.clockOut, "17:41");
  state = run(state, "role", { role: "approver" });
  assert.equal(canReadBusiness(state, business.id), true);
  state = run(state, "clock-in");
  blocked(state);
});

check("A8-leave-requires-pending", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "add-module", { id: "MOD-032" });
  state = run(state, "invite-employee", { id: "farhan" });
  state = run(state, "assign-role", { id: "farhan", role: "approver" });
  state = run(state, "role", { role: "approver" });
  state = run(state, "decide-leave", { decision: "approve" });
  blocked(state);
  assert.equal(state.operations[state.currentBusinessId!].leave.status, "none");
});

check("A9-task-requires-created-task-and-eligible-assignee", () => {
  let state = buildScenario("software");
  state = run(state, "role", { role: "manager" });
  state = run(state, "assign-task", { assignee: "sohana" });
  blocked(state);
  state = run(state, "create-task");
  state = run(state, "assign-task", { assignee: "outsider" });
  blocked(state);
  state = run(state, "assign-task", { assignee: "sohana" });
  assert.equal(state.notice?.kind, "ok");
});

check("A10-inspection-and-release-preconditions", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "tenantAdmin" });
  // inspection policy must be set before activation; rebuild with policy
  state = initialState();
  const steps: [string, Record<string, string>?][] = [
    ["publish-catalog"],
    ["publish-template", { id: "tpl-hotel" }],
    ["register-customer"],
    ["invite-admin"],
    ["accept", { id: "amina" }],
    ["role", { role: "tenantAdmin" }],
    ["save-company"],
    ["create-business", { type: "hotel", name: "Hotel", location: "Gulshan" }],
    ["invite-employee", { id: "laila" }],
    ["accept", { id: "laila" }],
    ["invite-employee", { id: "mina" }],
    ["accept", { id: "mina" }],
    ["invite-employee", { id: "rahim" }],
    ["accept", { id: "rahim" }],
    ["preview-template", { id: "tpl-hotel" }],
    ["master-data", { field: "property" }],
    ["master-data", { field: "rooms" }],
    ["master-data", { field: "inspection", value: "yes" }],
    ["check-readiness"],
    ["activate-workspace"],
    ["assign-role", { id: "laila", role: "frontDesk" }],
    ["assign-role", { id: "mina", role: "housekeeper" }],
    ["assign-role", { id: "rahim", role: "inspector" }],
  ];
  for (const [action, payload] of steps) state = run(state, action, payload ?? {});
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "reserve");
  state = run(state, "assign-room");
  state = run(state, "check-in");
  state = run(state, "checkout");
  state = run(state, "role", { role: "inspector" });
  state = run(state, "inspect-room", { result: "pass" });
  blocked(state);
  state = run(state, "role", { role: "housekeeper" });
  state = run(state, "clean-room");
  state = run(state, "release-room");
  blocked(state);
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "open-maintenance");
  state = run(state, "role", { role: "inspector" });
  state = run(state, "inspect-room", { result: "pass" });
  assert.equal(state.operations[state.currentBusinessId!].hotel.roomState, "inspected");
  state = run(state, "role", { role: "housekeeper" });
  state = run(state, "release-room");
  blocked(state);
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "complete-maintenance");
  state = run(state, "verify-maintenance");
  state = run(state, "role", { role: "housekeeper" });
  state = run(state, "release-room");
  assert.equal(state.operations[state.currentBusinessId!].hotel.roomState, "ready");
});

check("A11-payment-and-close-require-check", () => {
  let state = buildScenario("restaurant");
  state = run(state, "role", { role: "server" });
  state = run(state, "pay-check");
  blocked(state);
  state = run(state, "close-check");
  blocked(state);
  state = run(state, "open-check");
  state = run(state, "pay-check");
  blocked(state);
  assert.equal(state.operations[state.currentBusinessId!].checks[0].status, "open");
  state = run(state, "send-check");
  state = run(state, "role", { role: "kitchen" });
  state = run(state, "prepare-item");
  state = run(state, "role", { role: "server" });
  state = run(state, "pay-check");
  assert.equal(state.operations[state.currentBusinessId!].checks[0].status, "paid");
});

check("happy-attendance", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "employee" });
  state = run(state, "clock-in");
  state = run(state, "clock-out");
  state = run(state, "role", { role: "approver" });
  state = run(state, "approve-time");
  assert.equal(state.operations[state.currentBusinessId!].attendance.timesheet, "approved");
});

check("happy-hotel", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "reserve");
  state = run(state, "assign-room");
  state = run(state, "check-in");
  state = run(state, "checkout");
  state = run(state, "role", { role: "housekeeper" });
  state = run(state, "clean-room");
  state = run(state, "role", { role: "inspector" });
  state = run(state, "inspect-room", { result: "pass" });
  state = run(state, "role", { role: "housekeeper" });
  state = run(state, "release-room");
  assert.equal(state.operations[state.currentBusinessId!].hotel.roomState, "ready");
});

check("happy-restaurant", () => {
  let state = buildScenario("restaurant");
  state = run(state, "role", { role: "server" });
  state = run(state, "open-check");
  state = run(state, "send-check");
  state = run(state, "role", { role: "kitchen" });
  state = run(state, "prepare-item");
  state = run(state, "role", { role: "server" });
  state = run(state, "fail-payment");
  state = run(state, "pay-check");
  state = run(state, "close-check");
  assert.equal(state.operations[state.currentBusinessId!].checks[0].status, "closed");
});

check("happy-software", () => {
  let state = buildScenario("software");
  state = run(state, "role", { role: "manager" });
  state = run(state, "create-task");
  state = run(state, "assign-task", { assignee: "sohana" });
  state = run(state, "role", { role: "employee" });
  state = run(state, "complete-task");
  assert.equal(state.operations[state.currentBusinessId!].tasks[0].status, "complete");
});

check("unauthorized-read", () => {
  let state = buildScenario("attendance");
  const businessId = state.currentBusinessId!;
  state = run(state, "role", { role: "outsider" });
  assert.equal(canReadBusiness(state, businessId), false);
  state = run(state, "business", { id: businessId });
  blocked(state);
});

check("add-leave-keeps-attendance", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "employee" });
  state = run(state, "clock-in");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "add-module", { id: "MOD-032" });
  assert.equal(state.notice?.kind, "ok");
  assert.equal(state.operations[state.currentBusinessId!].attendance.clockIn, "09:02");
  assert.equal(state.businesses[0].modules.includes("MOD-032"), true);
});

check("missing-dependency", () => {
  let state = initialState();
  state = run(state, "publish-catalog");
  state = run(state, "publish-template", { id: "tpl-hotel" });
  state = run(state, "register-customer");
  state = run(state, "invite-admin");
  state = run(state, "accept", { id: "amina" });
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "save-company");
  state = run(state, "create-business", { type: "hotel", name: "Hotel", location: "Gulshan" });
  state = run(state, "empty-start");
  state = run(state, "toggle-module", { id: "MOD-004" });
  state = run(state, "check-readiness");
  blocked(state);
  assert.match(state.notice?.text ?? "", /DEP-0045|DEP-0046|Property/);
});

check("BUG-001-reinvite", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "superadmin" });
  state = run(state, "invite-admin");
  blocked(state);
  assert.equal(state.people.find((item) => item.id === "amina")?.account, "active");
});

check("BUG-002-clock-state", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "employee" });
  state = run(state, "clock-in");
  state = run(state, "clock-in");
  blocked(state);
  state = run(state, "clock-out");
  state = run(state, "role", { role: "approver" });
  state = run(state, "approve-time");
  state = run(state, "role", { role: "employee" });
  state = run(state, "clock-in");
  blocked(state);
  assert.equal(state.operations[state.currentBusinessId!].attendance.timesheet, "approved");
});

check("BUG-003-leave-state", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "add-module", { id: "MOD-032" });
  state = run(state, "role", { role: "employee" });
  state = run(state, "request-leave");
  state = run(state, "role", { role: "approver" });
  state = run(state, "decide-leave", { decision: "approve" });
  state = run(state, "role", { role: "employee" });
  state = run(state, "request-leave");
  blocked(state);
  assert.equal(state.operations[state.currentBusinessId!].leave.status, "approved");
});

check("BUG-010-accept-authority", () => {
  let state = initialState();
  state = run(state, "publish-catalog");
  state = run(state, "register-customer");
  state = run(state, "invite-admin");
  state = run(state, "role", { role: "outsider" });
  state = run(state, "accept", { id: "amina" });
  blocked(state);
  assert.equal(state.people.find((item) => item.id === "amina")?.account, "invited");
});

check("BUG-011-restore-invited", () => {
  let state = initialState();
  state = run(state, "publish-catalog");
  state = run(state, "register-customer");
  state = run(state, "invite-admin");
  state = run(state, "restore-account", { id: "amina" });
  blocked(state);
  assert.equal(state.people.find((item) => item.id === "amina")?.account, "invited");
});

check("BUG-012-accept-suspended", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "suspend", { id: "sohana" });
  state = run(state, "accept", { id: "sohana" });
  blocked(state);
  assert.equal(state.people.find((item) => item.id === "sohana")?.account, "suspended");
});

check("BUG-013-pay-before-kitchen", () => {
  let state = buildScenario("restaurant");
  state = run(state, "role", { role: "server" });
  state = run(state, "open-check");
  state = run(state, "send-check");
  state = run(state, "pay-check");
  blocked(state);
  assert.equal(state.operations[state.currentBusinessId!].checks[0].status, "sent");
});

check("BUG-014-repeat-receipt", () => {
  let state = buildScenario("restaurant");
  state = run(state, "role", { role: "buyer" });
  state = run(state, "confirm-order");
  state = run(state, "role", { role: "stock" });
  state = run(state, "receive-order");
  const stock = state.operations[state.currentBusinessId!].stock.onHand;
  state = run(state, "role", { role: "buyer" });
  state = run(state, "confirm-order");
  blocked(state);
  state = run(state, "role", { role: "stock" });
  state = run(state, "receive-order");
  blocked(state);
  assert.equal(state.operations[state.currentBusinessId!].stock.onHand, stock);
});

check("BUG-015-workflow-restart", () => {
  let state = buildScenario("software");
  state = run(state, "role", { role: "manager" });
  state = run(state, "start-workflow");
  state = run(state, "edit-workflow");
  state = run(state, "start-workflow");
  blocked(state);
  assert.equal(state.operations[state.currentBusinessId!].workflow.instanceVersion, 1);
  assert.equal(state.operations[state.currentBusinessId!].workflow.instanceStatus, "running");
});

check("BUG-016-hotel-inspection-scenario", () => {
  const state = buildScenario("hotel");
  assert.equal(state.businesses[0].inspectionRequired, true);
});

check("BUG-017-suspend-superadmin", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "suspend", { id: "nabila" });
  blocked(state);
  assert.equal(state.people.find((item) => item.id === "nabila")?.account, "active");
});

check("dataset-scale", () => {
  const hotel = hotelSeed("biz-0001");
  assert.equal(hotel.rooms.length, 80);
  assert.equal(hotel.reservations.length, 30);
  assert.equal(hotel.reservations.filter((item) => item.status === "arriving").length, 12);
  assert.equal(hotel.reservations.filter((item) => item.status === "departing").length, 8);
  assert.equal(hotel.housekeeping.length, 15);
  assert.equal(hotel.maintenance.length, 5);
  const restaurant = restaurantSeed("biz-0002");
  assert.equal(restaurant.tables.length, 24);
  assert.equal(restaurant.menu.length, 40);
  assert.equal(restaurant.orders.length, 20);
  assert.equal(restaurant.inventory.length, 15);
  assert.equal(restaurant.purchases.length, 5);
  const software = softwareSeed("biz-0003");
  assert.equal(software.employees.length, 32);
  assert.equal(software.projects.length, 8);
  assert.equal(software.tasks.length, 30);
  const holdings = buildScenario("holdings");
  assert.equal(holdings.businesses.length, 4);
  assert.deepEqual(holdings.businesses.map((item) => item.name).sort(), ["Northline Attendance Desk", "Northline Hotel", "Northline Kitchen", "Northline Software"]);
});

check("connected-hotel-stay", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "reserve");
  state = run(state, "assign-room");
  state = run(state, "check-in");
  let data = businessDataset(state, state.businesses[0]);
  assert.equal(data.kind, "hotel");
  if (data.kind !== "hotel") return;
  assert.equal(data.reservations[0].guest, "Farida Noor");
  assert.equal(data.reservations[0].status, "in-house");
  assert.equal(data.rooms.find((room) => room.number === "204")?.state, "occupied");
  state = run(state, "checkout");
  data = businessDataset(state, state.businesses[0]);
  if (data.kind !== "hotel") return;
  assert.equal(data.housekeeping[0].room, "204");
  assert.equal(data.housekeeping[0].status, "queued");
  assert.equal(data.rooms.find((room) => room.number === "204")?.state, "dirty");
});

check("restaurant-day-close", () => {
  let state = buildScenario("restaurant");
  state = run(state, "role", { role: "server" });
  state = run(state, "open-check");
  state = run(state, "role", { role: "manager" });
  state = run(state, "close-day");
  blocked(state);
  state = run(state, "close-day", { offline: "yes" });
  blocked(state);
  state = run(state, "close-day", { override: "yes", reason: "Demonstration override" });
  assert.equal(state.operations[state.currentBusinessId!].dayClose.status, "closed-override");
  assert.ok(state.operations[state.currentBusinessId!].dayClose.excluded.length > 1);
  let clean = buildScenario("restaurant");
  const business = clean.businesses.find((item) => item.id === clean.currentBusinessId)!;
  const open = restaurantSeed(business.id).orders.filter((item) => item.status !== "paid" && item.status !== "closed");
  clean = run(clean, "role", { role: "manager" });
  clean = run(clean, "close-day");
  blocked(clean);
  for (const order of open) clean = run(clean, "settle-open-check", { id: order.id });
  clean = run(clean, "close-day");
  assert.equal(clean.operations[clean.currentBusinessId!].dayClose.status, "closed");
  assert.ok(clean.operations[clean.currentBusinessId!].dayClose.sales > 0);
});

check("project-lifecycle", () => {
  let state = buildScenario("software");
  state = run(state, "role", { role: "manager" });
  state = run(state, "create-project", { name: "Harbor billing follow-up" });
  const projectId = state.operations[state.currentBusinessId!].projects[0].id;
  state = run(state, "create-task", { title: "Confirm owner", projectId });
  state = run(state, "assign-task", { assignee: "sohana" });
  state = run(state, "role", { role: "employee" });
  state = run(state, "complete-task");
  state = run(state, "role", { role: "manager" });
  state = run(state, "verify-task");
  blocked(state);
  state = run(state, "review-task");
  state = run(state, "verify-task");
  state = run(state, "complete-project");
  assert.equal(state.operations[state.currentBusinessId!].projects[0].status, "complete");
});

check("payroll-handoff-hours-only", () => {
  let state = buildScenario("attendance");
  state = run(state, "role", { role: "employee" });
  state = run(state, "clock-in");
  state = run(state, "clock-out");
  state = run(state, "role", { role: "approver" });
  state = run(state, "approve-time");
  state = run(state, "payroll-handoff");
  assert.equal(state.operations[state.currentBusinessId!].payroll.status, "ready");
  assert.match(state.operations[state.currentBusinessId!].payroll.note, /No statutory/);
  state = run(state, "payroll-handoff");
  blocked(state);
});

check("cross-business-grant", () => {
  let state = buildScenario("hotel");
  state = run(state, "cross-business");
  blocked(state);
  state = run(state, "role", { role: "tenantAdmin" });
  state = run(state, "grant-membership", { id: "outsider" });
  state = run(state, "cross-business");
  assert.equal(state.notice?.kind, "ok");
});

check("holdings-standalone-attendance", () => {
  const state = buildScenario("holdings");
  assert.equal(state.businesses.some((item) => item.type === "hotel"), true);
  assert.equal(state.businesses.some((item) => item.type === "restaurant"), true);
  assert.equal(state.businesses.some((item) => item.type === "software"), true);
  const attendance = state.businesses.find((item) => item.type === "attendance");
  assert.ok(attendance);
  assert.deepEqual(attendance?.modules, ["MOD-031"]);
  let next = run(state, "role", { role: "tenantAdmin" });
  next = run(next, "create-business", { type: "restaurant", name: "Riverside Counter", location: "Dhanmondi" });
  assert.equal(next.businesses.at(-1)?.name, "Riverside Counter");
});

check("business-switch-does-not-elevate-role", () => {
  let state = buildScenario("holdings");
  state = run(state, "role", { role: "frontDesk" });
  const hotel = state.currentBusinessId;
  const kitchen = state.businesses.find((item) => item.type === "restaurant")!.id;
  state = run(state, "business", { id: kitchen });
  blocked(state);
  assert.equal(state.currentBusinessId, hotel);
  assert.equal(state.role, "frontDesk");
});

check("maintenance-keeps-room-restricted-until-release", () => {
  let state = buildScenario("hotel");
  state = run(state, "role", { role: "frontDesk" });
  state = run(state, "open-maintenance");
  state = run(state, "complete-maintenance");
  state = run(state, "verify-maintenance");
  let data = businessDataset(state, state.businesses[0]);
  assert.equal(data.kind, "hotel");
  if (data.kind !== "hotel") return;
  assert.equal(data.rooms.find((room) => room.number === "204")?.state, "restricted");
  state = run(state, "release-room");
  data = businessDataset(state, state.businesses[0]);
  if (data.kind !== "hotel") return;
  assert.equal(data.rooms.find((room) => room.number === "204")?.state, "ready");
});

check("audit-scoped", () => {
  let state = buildScenario("two-attendance");
  state = run(state, "role", { role: "employee" });
  const visible = visibleAudit(state);
  assert.equal(visible.some((entry) => entry.businessId === "biz-other"), false);
});

const failed = results.filter((item) => !item.ok);
for (const item of results) console.log(`${item.ok ? "PASS" : "FAIL"} ${item.id} ${item.ok ? "" : item.detail}`);
if (failed.length) {
  console.error(`${failed.length} failed`);
  process.exit(1);
}
console.log(`${results.length} passed`);
