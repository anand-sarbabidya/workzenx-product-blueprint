import { canReadBusiness, visibleAudit } from "./sim/engine";
import { businessDataset } from "./sim/connected";
import { ACTOR_FOR_ROLE } from "./sim/catalog";
import type { Business, Role, SimState } from "./sim/types";

export type SearchHit = {
  id: string;
  title: string;
  detail: string;
  businessId: string;
  view: string;
};

export type InboxItem = {
  id: string;
  title: string;
  detail: string;
  businessId: string;
  view: string;
  owner: Role;
};

function readableBusinesses(state: SimState) {
  return state.businesses.filter((business) => canReadBusiness(state, business.id));
}

export function searchRecords(state: SimState, query: string): SearchHit[] {
  const needle = query.trim().toLowerCase();
  if (needle.length < 2) return [];
  const hits: SearchHit[] = [];
  for (const business of readableBusinesses(state)) {
    if (business.workspace !== "active") continue;
    const data = businessDataset(state, business);
    const push = (id: string, title: string, detail: string, view: string) => {
      if (`${id} ${title} ${detail}`.toLowerCase().includes(needle)) {
        hits.push({ id, title, detail, businessId: business.id, view });
      }
    };
    if (data.kind === "hotel") {
      for (const room of data.rooms) push(room.id, `Room ${room.number}`, `${room.type} · ${room.state}`, "rooms");
      for (const item of data.reservations) push(item.id, item.guest, `Reservation · ${item.status}`, "reservations");
      for (const item of data.maintenance) push(item.id, item.title, `Maintenance · ${item.status}`, "maintenance");
    }
    if (data.kind === "restaurant") {
      for (const item of data.orders) push(item.id, item.item, `Check ${item.table} · ${item.status}`, "orders");
      for (const item of data.inventory) push(item.id, item.name, `On hand ${item.onHand} ${item.unit}`, "inventory");
      for (const item of data.purchases) push(item.id, item.supplier, `Purchase · ${item.status}`, "purchasing");
    }
    if (data.kind === "software") {
      for (const item of data.tasks) push(item.id, item.title, `Task · ${item.status}`, "tasks");
      for (const item of data.projects) push(item.id, item.name, `Project · ${item.status}`, "projects");
    }
    if ("employees" in data) {
      const people = state.role === "employee" ? data.employees.filter((item) => item.name === state.people.find((person) => person.id === "sohana")?.name) : data.employees;
      for (const item of people) push(item.id, item.name, item.department, "directory");
    }
  }
  const reader = state.people.find((person) => person.id === ACTOR_FOR_ROLE[state.role]);
  const adminSearch = Boolean(reader && reader.account === "active" && state.customer?.status !== "disabled");
  if (adminSearch && (state.role === "superadmin" || state.role === "tenantAdmin" || state.role === "businessAdmin")) {
    for (const person of state.people) {
      if (`${person.name} ${person.title}`.toLowerCase().includes(needle)) {
        hits.push({ id: person.id, title: person.name, detail: person.title, businessId: state.currentBusinessId ?? "", view: "people" });
      }
    }
  }
  return hits.slice(0, 20);
}

export function approvalInbox(state: SimState): InboxItem[] {
  const items: InboxItem[] = [];
  for (const business of readableBusinesses(state)) {
    if (business.workspace !== "active") continue;
    const ops = state.operations[business.id];
    if (!ops) continue;
    if (business.modules.includes("MOD-032") && ops.leave.status === "pending" && (state.role === "approver" || state.role === "tenantAdmin" || state.role === "manager")) {
      items.push({ id: `leave-${business.id}`, title: "Leave request", detail: `${business.name} · pending decision`, businessId: business.id, view: "leave", owner: "approver" });
    }
    if (business.modules.includes("MOD-031") && ops.attendance.timesheet === "needs-review" && (state.role === "approver" || state.role === "tenantAdmin")) {
      items.push({ id: `time-${business.id}`, title: "Timesheet review", detail: `${business.name} · needs review`, businessId: business.id, view: "attendance", owner: "approver" });
    }
    if (business.modules.includes("MOD-027") && ["requested", "triaged", "complete"].includes(ops.maintenance.status) && (state.role === "manager" || state.role === "frontDesk" || state.role === "tenantAdmin" || state.role === "inspector")) {
      items.push({ id: `mnt-${business.id}`, title: "Maintenance review", detail: `${business.name} · ${ops.maintenance.status}`, businessId: business.id, view: "maintenance", owner: "manager" });
    }
    if (business.modules.includes("MOD-025") && ops.workflow.instanceStatus === "running") {
      const stage = ops.workflow.stages[ops.workflow.stageIndex];
      if (stage && (stage.actor === state.role || state.role === "tenantAdmin")) {
        items.push({ id: `wf-${business.id}`, title: ops.workflow.name, detail: `${business.name} · ${stage.name}`, businessId: business.id, view: "workflow", owner: stage.actor });
      }
    }
  }
  return items;
}

export function notifications(state: SimState) {
  return visibleAudit(state).slice(0, 12).map((entry) => ({
    id: entry.id,
    text: entry.text,
    kind: entry.kind,
    businessId: entry.businessId,
  }));
}

export function businessReadable(state: SimState, business: Business | null) {
  if (!business) return false;
  return canReadBusiness(state, business.id);
}
