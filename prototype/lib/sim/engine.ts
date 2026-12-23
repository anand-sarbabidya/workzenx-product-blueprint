import { ACTOR_FOR_ROLE, MODULES, TEMPLATES } from "./catalog";
import type { Business, BusinessType, Person, Role, SimState } from "./types";

const STAFF: Person[] = [
  person("nabila", "Nabila Chowdhury", "Platform Superadmin", "active"),
  person("amina", "Amina Rahman", "Tenant administrator", "invited"),
  person("sohana", "Sohana Akter", "Employee", "invited"),
  person("farhan", "Farhan Islam", "Approver", "invited"),
  person("laila", "Laila Hasan", "Front desk", "invited"),
  person("mina", "Mina Sultana", "Housekeeper", "invited"),
  person("rahim", "Rahim Uddin", "Inspector", "invited"),
  person("nadia", "Nadia Karim", "Server", "invited"),
  person("imran", "Imran Hossain", "Kitchen", "invited"),
  person("sabbir", "Sabbir Ahmed", "Stock user", "invited"),
  person("tania", "Tania Begum", "Buyer", "invited"),
  person("outsider", "Rafi Khan", "Other business member", "active"),
];

function person(id: string, name: string, title: string, account: Person["account"]): Person {
  return {
    id,
    name,
    title,
    account,
    tenantMember: id === "outsider",
    businessIds: id === "outsider" ? ["biz-other"] : [],
    workspaceMembership: id === "outsider" ? { "biz-other": "active" } : {},
    roles: {},
  };
}

export function initialState(): SimState {
  return {
    area: "platform",
    role: "superadmin",
    catalogPublished: false,
    templates: {
      "tpl-attendance": "draft",
      "tpl-workforce": "draft",
      "tpl-hotel": "draft",
      "tpl-restaurant": "draft",
      "tpl-software": "draft",
    },
    customer: null,
    entitlement: [],
    companyProfile: "",
    legalEntity: "",
    businesses: [],
    currentBusinessId: null,
    people: STAFF.map((item) => ({ ...item, businessIds: [...item.businessIds], workspaceMembership: { ...item.workspaceMembership }, roles: {} })),
    audit: ["Simulation started. Catalog is unpublished."],
    notice: null,
    attendance: { clockIn: null, clockOut: null, exception: null, timesheet: "none" },
    leave: { status: "none", shiftDecision: "none", replacement: "" },
    task: { status: "none", assignee: "" },
    hotel: { reservation: "none", room: "", roomState: "ready", arrivalBlocked: null },
    check: { status: "none", item: "" },
    stock: { onHand: 12, counted: false, order: "none" },
    maintenance: { status: "none", roomReleased: false },
    workflow: { definitionVersion: 1, instanceVersion: null, instanceStatus: "none" },
    sourceOpen: false,
  };
}

function clone(state: SimState): SimState {
  return structuredClone(state);
}

function note(state: SimState, kind: "ok" | "block", text: string) {
  state.notice = { kind, text };
  state.audit = [`${kind === "block" ? "Blocked" : "Recorded"}: ${text}`, ...state.audit].slice(0, 40);
}

function actor(state: SimState) {
  return state.people.find((item) => item.id === ACTOR_FOR_ROLE[state.role]);
}

function currentBusiness(state: SimState) {
  return state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;
}

function adminReady(state: SimState) {
  const admin = state.people.find((item) => item.id === "amina");
  return Boolean(state.customer && state.customer.status === "active" && admin?.account === "active");
}

function requireAdmin(state: SimState) {
  if (!state.customer) {
    note(state, "block", "No customer is registered.");
    return false;
  }
  if (state.customer.status === "disabled") {
    note(state, "block", "Customer account is Disabled. Setup and operation stop. Records remain.");
    return false;
  }
  if (state.role !== "tenantAdmin" && state.role !== "businessAdmin") {
    note(state, "block", "Role permission failed. Configuration belongs to the tenant administrator.");
    return false;
  }
  const admin = state.people.find((item) => item.id === "amina");
  if (!admin || admin.account !== "active") {
    note(state, "block", "Account activation failed. The invited administrator cannot configure the workspace.");
    return false;
  }
  return true;
}

function requireOperation(state: SimState, moduleId: string, roles: Role[]) {
  const business = currentBusiness(state);
  const person = actor(state);
  if (!state.customer || state.customer.status !== "active") {
    note(state, "block", "Commercial entitlement failed. The customer account cannot operate.");
    return false;
  }
  if (!state.entitlement.includes(moduleId)) {
    note(state, "block", `Commercial entitlement failed. ${moduleId} is not entitled.`);
    return false;
  }
  if (!person || person.account !== "active") {
    note(state, "block", "Account activation failed. An invited, suspended, or inactive account cannot operate.");
    return false;
  }
  if (!business || business.workspace !== "active") {
    note(state, "block", "Workspace membership failed. The workspace is not Active, so no operational action is offered.");
    return false;
  }
  if (!person.businessIds.includes(business.id) || person.workspaceMembership[business.id] !== "active") {
    note(state, "block", "Workspace membership failed. This person is not an active member of the current business.");
    return false;
  }
  if (!business.modules.includes(moduleId)) {
    note(state, "block", `Module activation failed. ${moduleId} is not activated on this workspace.`);
    return false;
  }
  const held = person.roles[business.id] ?? [];
  if (!roles.some((role) => held.includes(role) || state.role === role)) {
    note(state, "block", "Role permission failed. This member does not hold the required role.");
    return false;
  }
  if (!held.includes(state.role)) {
    note(state, "block", "Role permission failed. Switch to the role assigned for this action.");
    return false;
  }
  return true;
}

function blankBusiness(id: string, name: string): Business {
  return {
    id,
    name,
    type: "",
    location: "",
    workspace: "draft",
    modules: [],
    selected: [],
    submodules: [],
    templateId: null,
    employeeRecord: false,
    outlet: false,
    menuItem: false,
    property: false,
    roomsReady: false,
    storeroom: false,
    scheduling: false,
    inspectionRequired: false,
    arrivalPolicy: "block",
    timesheetApproval: true,
  };
}

function readiness(business: Business, state: SimState) {
  const missing: string[] = [];
  if (!adminReady(state)) missing.push("Active administrator");
  if (!business.type) missing.push("Business type");
  for (const id of business.selected) {
    const mod = MODULES.find((item) => item.id === id);
    if (!mod?.entitled || !state.entitlement.includes(id)) missing.push(`${id} entitlement`);
  }
  if (business.selected.includes("MOD-031") && !business.employeeRecord) {
    missing.push("Minimum employee record. DEP-0005 fallback, WFM-DEC-002 provisional");
  }
  if (business.selected.includes("MOD-032") && !business.employeeRecord) missing.push("Employee record for leave");
  if (business.selected.includes("MOD-023") && !state.people.some((item) => item.businessIds.includes(business.id) && item.account === "active")) {
    missing.push("Eligible business member for task assignment");
  }
  if (business.selected.includes("MOD-018") && (!business.outlet || !business.menuItem)) missing.push("Outlet and menu item");
  if (business.selected.includes("MOD-003") && (!business.property || !business.roomsReady)) missing.push("Property and room list");
  if (business.selected.includes("MOD-004") && !business.selected.includes("MOD-003")) missing.push("DEP-0045 reservation context");
  if (business.selected.includes("MOD-004") && !business.selected.includes("MOD-002")) missing.push("DEP-0046 room context");
  if (business.selected.includes("MOD-042") && !business.storeroom) missing.push("Storeroom");
  if (business.selected.includes("MOD-025") && !state.customer) missing.push("DEP-0010 workflow runtime");
  if (business.selected.length === 0) missing.push("At least one module");
  return missing;
}

export function apply(prev: SimState, action: string, payload: Record<string, string> = {}): SimState {
  const state = clone(prev);
  state.notice = null;

  if (action === "area") {
    state.area = payload.area as SimState["area"];
    return state;
  }
  if (action === "role") {
    state.role = payload.role as Role;
    state.notice = { kind: "ok", text: `Simulation control: now acting as ${payload.role}. This is not authentication.` };
    return state;
  }
  if (action === "business") {
    const next = state.businesses.find((item) => item.id === payload.id);
    if (!next) {
      note(state, "block", "That business is not in this tenant.");
      return state;
    }
    state.currentBusinessId = next.id;
    note(state, "ok", `Switched to ${next.name}. Operational modules follow this business only.`);
    return state;
  }
  if (action === "source") {
    state.sourceOpen = payload.open === "yes";
    return state;
  }
  if (action === "reset") return initialState();

  if (action === "publish-catalog") {
    if (state.role !== "superadmin") {
      note(state, "block", "Role permission failed. Only Platform Superadmin changes the catalog.");
      return state;
    }
    state.catalogPublished = true;
    state.templates["tpl-attendance"] = "published";
    note(state, "ok", "Catalog published. Attendance-only template version 1 is published. Other templates remain draft until published.");
    return state;
  }
  if (action === "publish-template") {
    if (state.role !== "superadmin") {
      note(state, "block", "Role permission failed. Only Platform Superadmin publishes a template.");
      return state;
    }
    state.templates[payload.id] = "published";
    const template = TEMPLATES.find((item) => item.id === payload.id);
    note(state, "ok", `${template?.name ?? "Template"} published.`);
    return state;
  }
  if (action === "offer-draft") {
    note(state, "block", "Draft template cannot be selected. RX-SCN-001.");
    return state;
  }
  if (action === "register-customer") {
    if (state.role !== "superadmin") {
      note(state, "block", "Role permission failed. Platform Superadmin registers the customer.");
      return state;
    }
    if (!state.catalogPublished) {
      note(state, "block", "Catalog is not published.");
      return state;
    }
    state.customer = {
      name: "Northline Holdings",
      contact: "Amina Rahman",
      status: "active",
      tenantStatus: "provisioning",
    };
    state.entitlement = MODULES.filter((item) => item.entitled).map((item) => item.id);
    note(state, "ok", "Customer, tenant, and company are separate records. Tenant is Provisioning. Shared services are provisioned. No business module is active.");
    return state;
  }
  if (action === "disable-customer") {
    if (!state.customer) return state;
    state.customer.status = "disabled";
    note(state, "block", "Customer Disabled. Setup and operation stop. Records remain.");
    return state;
  }
  if (action === "restore-customer") {
    if (!state.customer) return state;
    state.customer.status = "active";
    note(state, "ok", "Customer restored to Active.");
    return state;
  }
  if (action === "invite-admin") {
    if (state.role !== "superadmin" || !state.customer) {
      note(state, "block", "Administrator invitation requires a registered customer and Platform Superadmin.");
      return state;
    }
    const admin = state.people.find((item) => item.id === "amina")!;
    admin.account = "invited";
    admin.tenantMember = true;
    state.customer.tenantStatus = "onboarding";
    note(state, "ok", "Amina Rahman is Invited. An invited administrator cannot configure a workspace.");
    return state;
  }
  if (action === "accept") {
    const person = state.people.find((item) => item.id === payload.id);
    if (!person) return state;
    if (state.customer?.status === "disabled") {
      note(state, "block", "Customer account is Disabled.");
      return state;
    }
    person.account = "active";
    person.tenantMember = true;
    for (const business of state.businesses) {
      if (business.workspace === "active" && person.workspaceMembership[business.id] === "pending") {
        person.workspaceMembership[business.id] = "active";
      }
    }
    note(state, "ok", `${person.name} account is Active. Workspace membership is still separate from account activation.`);
    return state;
  }
  if (action === "save-company") {
    if (!requireAdmin(state)) return state;
    state.companyProfile = "Northline Holdings, customer organization";
    state.legalEntity = "Northline Legal Entity, shown separately and not finalized. MBD-002 remains open.";
    if (state.customer) state.customer.tenantStatus = "onboarding";
    note(state, "ok", "Company profile saved. Legal entity remains a distinct record.");
    return state;
  }
  if (action === "create-business") {
    if (!requireAdmin(state)) return state;
    if (!state.companyProfile) {
      note(state, "block", "Company profile is missing.");
      return state;
    }
    const type = payload.type as BusinessType | "";
    if (!type) {
      note(state, "block", "Business type is missing. Workspace setup does not start.");
      return state;
    }
    const business = blankBusiness(`biz-${type}`, payload.name || type);
    business.type = type;
    business.location = payload.location || "Dhaka desk";
    state.businesses.push(business);
    state.currentBusinessId = business.id;
    note(state, "ok", `${business.name} created. The business unit is not operational. Workspace is Draft.`);
    return state;
  }
  if (action === "create-branch-as-entity") {
    note(state, "block", "A branch cannot be created as an independent legal entity. AC-015.");
    return state;
  }
  if (action === "invite-employee") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) {
      note(state, "block", "Create a business unit first.");
      return state;
    }
    const person = state.people.find((item) => item.id === payload.id);
    if (!person) return state;
    person.tenantMember = true;
    if (!person.businessIds.includes(business.id)) person.businessIds.push(business.id);
    person.workspaceMembership[business.id] = "pending";
    note(state, "ok", `${person.name} has tenant and business membership. Workspace membership is Pending because the workspace is not the operating boundary yet.`);
    return state;
  }
  if (action === "assign-role-early") {
    const business = currentBusiness(state);
    if (!business || business.workspace !== "active") {
      note(state, "block", "Operational role assignment waits until the workspace is Active and the module is activated.");
      return state;
    }
    return state;
  }
  if (action === "preview-template") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    const template = TEMPLATES.find((item) => item.id === payload.id);
    if (!business || !template) return state;
    if (state.templates[template.id] !== "published") {
      note(state, "block", "Draft template cannot be selected.");
      return state;
    }
    if (business.type && template.type !== business.type) {
      note(state, "block", "Template business type does not match this business unit.");
      return state;
    }
    business.templateId = template.id;
    business.selected = [...template.modules];
    business.workspace = "previewed";
    note(state, "ok", "Template preview recorded. Preview does not activate the workspace or create operational records.");
    return state;
  }
  if (action === "empty-start") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    business.templateId = null;
    business.selected = [];
    business.workspace = "configuring";
    note(state, "ok", "Empty start. The workspace is Configuring, not Active.");
    return state;
  }
  if (action === "toggle-module") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    const mod = MODULES.find((item) => item.id === payload.id);
    if (!business || !mod) return state;
    if (!mod.entitled || !state.entitlement.includes(mod.id)) {
      note(state, "block", `Commercial entitlement failed. ${mod.id} cannot be selected.`);
      return state;
    }
    if (business.workspace === "active") {
      note(state, "block", "Adding a module to an existing customer is a future demonstration. Configure modules before activation.");
      return state;
    }
    business.workspace = "configuring";
    business.selected = business.selected.includes(mod.id)
      ? business.selected.filter((id) => id !== mod.id)
      : [...business.selected, mod.id];
    business.scheduling = business.selected.includes("MOD-033");
    note(state, "ok", `${mod.id} selection updated. Optional modules stay off until selected.`);
    return state;
  }
  if (action === "master-data") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    if (payload.field === "employee") business.employeeRecord = true;
    if (payload.field === "outlet") business.outlet = true;
    if (payload.field === "menu") business.menuItem = true;
    if (payload.field === "property") business.property = true;
    if (payload.field === "rooms") business.roomsReady = true;
    if (payload.field === "storeroom") business.storeroom = true;
    if (payload.field === "inspection") business.inspectionRequired = payload.value === "yes";
    if (payload.field === "arrival") business.arrivalPolicy = payload.value === "continue" ? "continue" : "block";
    note(state, "ok", "Workspace master data or policy recorded. Open decisions stay labeled.");
    return state;
  }
  if (action === "check-readiness") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    const missing = readiness(business, state);
    if (missing.length) {
      business.workspace = "blocked";
      note(state, "block", `Activation blocked. Missing: ${missing.join("; ")}.`);
      return state;
    }
    business.workspace = "ready";
    note(state, "ok", "Readiness checks passed. The workspace is Ready, not yet Active.");
    return state;
  }
  if (action === "activate-workspace") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    const missing = readiness(business, state);
    if (missing.length || business.workspace === "previewed" || business.workspace === "blocked") {
      business.workspace = "blocked";
      note(state, "block", missing.length ? `Activation blocked. The workspace remains Blocked. Missing: ${missing.join("; ")}.` : "Preview is not activation. Run readiness checks first.");
      return state;
    }
    business.modules = [...business.selected];
    business.submodules = business.modules.includes("MOD-031") ? ["SUB-0046", "SUB-0047"] : [];
    business.workspace = "active";
    for (const person of state.people) {
      if (person.workspaceMembership[business.id] === "pending" && person.account === "active") {
        person.workspaceMembership[business.id] = "active";
      }
    }
    if (state.customer) state.customer.tenantStatus = "active";
    note(state, "ok", "Workspace Active. Only activated modules appear as operations. Operational roles can now be assigned.");
    return state;
  }
  if (action === "assign-role") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    const person = state.people.find((item) => item.id === payload.id);
    const role = payload.role as Role;
    if (!business || !person) return state;
    if (business.workspace !== "active") {
      note(state, "block", "Operational role assignment waits for workspace activation.");
      return state;
    }
    if (person.account !== "active") {
      note(state, "block", "Account activation failed. Role cannot be verified for an inactive account.");
      return state;
    }
    const needed = roleModule(role);
    if (needed && !business.modules.includes(needed)) {
      note(state, "block", `Role cannot exceed activated modules. ${needed} is inactive.`);
      return state;
    }
    person.roles[business.id] = Array.from(new Set([...(person.roles[business.id] ?? []), role]));
    person.workspaceMembership[business.id] = "active";
    if (!person.businessIds.includes(business.id)) person.businessIds.push(business.id);
    note(state, "ok", `${person.name} holds ${role} on ${business.name}. Permission is verified when the action is attempted.`);
    return state;
  }
  if (action === "suspend") {
    const person = state.people.find((item) => item.id === payload.id);
    if (person) person.account = "suspended";
    note(state, "ok", "Account suspended. History remains.");
    return state;
  }
  if (action === "restore-account") {
    const person = state.people.find((item) => item.id === payload.id);
    if (person) person.account = "active";
    note(state, "ok", "Account restored to Active.");
    return state;
  }
  if (action === "clock-in") {
    if (!requireOperation(state, "MOD-031", ["employee"])) return state;
    state.attendance.clockIn = "09:02";
    state.attendance.exception = null;
    note(state, "ok", "Clock-in recorded for Sohana Akter. Hotel, restaurant, payroll, and projects are not required.");
    return state;
  }
  if (action === "clock-out") {
    if (!requireOperation(state, "MOD-031", ["employee"])) return state;
    if (!state.attendance.clockIn) {
      state.attendance.exception = "Missing clock-in";
      state.attendance.timesheet = "needs-review";
      note(state, "block", "Attendance exception: missing clock-in. Recovery is to correct the exception.");
      return state;
    }
    state.attendance.clockOut = "17:41";
    state.attendance.timesheet = currentBusiness(state)?.timesheetApproval ? "needs-review" : "approved";
    note(state, "ok", "Clock-out recorded. Timesheet approval is part of this demonstration cycle.");
    return state;
  }
  if (action === "correct-exception") {
    if (!requireOperation(state, "MOD-031", ["employee", "approver"])) return state;
    state.attendance.clockIn = state.attendance.clockIn ?? "09:02";
    state.attendance.exception = null;
    note(state, "ok", "Exception corrected. The cycle can continue.");
    return state;
  }
  if (action === "approve-time") {
    if (!requireOperation(state, "MOD-031", ["approver"])) return state;
    if (!state.attendance.clockOut) {
      note(state, "block", "Timesheet cannot be approved before clock-out.");
      return state;
    }
    state.attendance.timesheet = "approved";
    note(state, "ok", "Attendance cycle approved. Unrelated modules were not used.");
    return state;
  }
  if (action === "request-leave") {
    if (!requireOperation(state, "MOD-032", ["employee"])) return state;
    state.leave.status = "pending";
    note(state, "ok", "Leave request submitted. Scheduling is not required. DEP-0032 is optional.");
    return state;
  }
  if (action === "decide-leave") {
    if (!requireOperation(state, "MOD-032", ["approver"])) return state;
    state.leave.status = payload.decision === "decline" ? "declined" : "approved";
    note(state, "ok", state.leave.status === "approved" ? "Leave approved and stored. Scheduling is optional." : "Leave declined.");
    return state;
  }
  if (action === "shift-decision") {
    const business = currentBusiness(state);
    if (!business?.modules.includes("MOD-033")) {
      note(state, "block", "Scheduling is inactive. Leave finishes without a shift decision.");
      return state;
    }
    if (!requireOperation(state, "MOD-033", ["manager", "approver"])) return state;
    if (payload.replacement === "outsider") {
      note(state, "block", "Replacement is ineligible. Choose another person. WFM-DEC-004 remains open.");
      return state;
    }
    state.leave.shiftDecision = "covered";
    state.leave.replacement = "Farhan Islam";
    note(state, "ok", "Shift decision recorded as a provisional policy. WFM-DEC-004 is not approved.");
    return state;
  }
  if (action === "create-task") {
    if (!requireOperation(state, "MOD-023", ["manager", "approver", "businessAdmin"])) return state;
    state.task.status = "open";
    note(state, "ok", "Task created. DEP-0009 does not require workflow management.");
    return state;
  }
  if (action === "assign-task") {
    if (!requireOperation(state, "MOD-023", ["manager", "approver", "businessAdmin"])) return state;
    if (payload.assignee === "outsider") {
      note(state, "block", "Assignee is outside this business. Reassign to an eligible member.");
      return state;
    }
    state.task.assignee = "Sohana Akter";
    state.task.status = "assigned";
    note(state, "ok", "Task assigned to an eligible member of the same business.");
    return state;
  }
  if (action === "complete-task") {
    if (!requireOperation(state, "MOD-023", ["employee"])) return state;
    if (state.task.status !== "assigned") {
      note(state, "block", "Task has no eligible assignee.");
      return state;
    }
    state.task.status = "complete";
    note(state, "ok", "Task completed without attendance or hotel modules.");
    return state;
  }
  if (action === "reserve") {
    if (!requireOperation(state, "MOD-003", ["frontDesk"])) return state;
    state.hotel.reservation = "confirmed";
    note(state, "ok", "Reservation confirmed for guest Farida Noor.");
    return state;
  }
  if (action === "assign-room") {
    if (!requireOperation(state, "MOD-004", ["frontDesk"])) return state;
    if (payload.room === "none") {
      note(state, "block", "No assignable room. Check-in stays blocked. DEP-0046.");
      return state;
    }
    state.hotel.room = "204";
    state.hotel.roomState = payload.ready === "no" ? "not-ready" : "ready";
    note(state, "ok", `Room 204 assigned. Readiness is ${state.hotel.roomState}.`);
    return state;
  }
  if (action === "check-in") {
    if (!requireOperation(state, "MOD-004", ["frontDesk"])) return state;
    const business = currentBusiness(state);
    if (state.hotel.reservation !== "confirmed" || !state.hotel.room) {
      note(state, "block", "Required dependency inactive. Check-in needs a reservation and an assigned room.");
      return state;
    }
    if (state.hotel.roomState !== "ready") {
      if (business?.arrivalPolicy === "continue") {
        state.hotel.reservation = "checked-in";
        state.hotel.roomState = "occupied";
        state.hotel.arrivalBlocked = null;
        note(state, "ok", "Arrival continued under the selected property policy. HRS-DEC-001 remains open. This is not an approved rule.");
        return state;
      }
      state.hotel.arrivalBlocked = "Room 204 is not ready. Property policy blocks arrival. HRS-DEC-001.";
      note(state, "block", state.hotel.arrivalBlocked);
      return state;
    }
    state.hotel.reservation = "checked-in";
    state.hotel.roomState = "occupied";
    note(state, "ok", "Guest is in house. The room is occupied, not available.");
    return state;
  }
  if (action === "checkout") {
    if (!requireOperation(state, "MOD-004", ["frontDesk"])) return state;
    if (state.hotel.reservation !== "checked-in") {
      note(state, "block", "No in-house stay.");
      return state;
    }
    state.hotel.reservation = "checked-out";
    state.hotel.roomState = "dirty";
    note(state, "ok", "Checkout recorded. The room is dirty and is not released. AC-044.");
    return state;
  }
  if (action === "clean-room") {
    if (!requireOperation(state, "MOD-006", ["housekeeper"])) return state;
    if (state.hotel.roomState !== "dirty") {
      note(state, "block", "Room is not waiting for cleaning.");
      return state;
    }
    state.hotel.roomState = "clean";
    note(state, "ok", "Room cleaned. Release still follows the ready-state rule.");
    return state;
  }
  if (action === "inspect-room") {
    if (!requireOperation(state, "MOD-006", ["inspector"])) return state;
    const business = currentBusiness(state);
    if (!business?.inspectionRequired) {
      note(state, "block", "Inspection is off for this property. HRS-DEC-003 remains open.");
      return state;
    }
    if (payload.result === "fail") {
      state.hotel.roomState = "dirty";
      note(state, "block", "Failed inspection returns the room to cleaning. The room is not offered for arrival.");
      return state;
    }
    state.hotel.roomState = "inspected";
    note(state, "ok", "Inspection passed.");
    return state;
  }
  if (action === "release-room") {
    if (!requireOperation(state, "MOD-006", ["housekeeper", "inspector", "frontDesk"])) return state;
    const business = currentBusiness(state);
    const ready = business?.inspectionRequired ? state.hotel.roomState === "inspected" : state.hotel.roomState === "clean" || state.hotel.roomState === "inspected";
    if (!ready) {
      note(state, "block", "Room is not at the configured ready state. It cannot be released.");
      return state;
    }
    state.hotel.roomState = "ready";
    note(state, "ok", "Room released for the next arrival.");
    return state;
  }
  if (action === "open-check") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    state.check = { status: "open", item: "Grilled hilsa" };
    note(state, "ok", "Check opened. Hotel modules are not required.");
    return state;
  }
  if (action === "send-check") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    const business = currentBusiness(state);
    state.check.status = "sent";
    note(state, "ok", business?.modules.includes("MOD-017") ? "Fired item sent to the kitchen." : "Check sent. Kitchen module is inactive, so settlement can still use local payment.");
    return state;
  }
  if (action === "prepare-item") {
    if (!requireOperation(state, "MOD-017", ["kitchen"])) return state;
    if (state.check.status !== "sent") {
      note(state, "block", "Kitchen prepares only fired items.");
      return state;
    }
    state.check.status = "prepared";
    note(state, "ok", "Kitchen completed the fired item.");
    return state;
  }
  if (action === "fail-payment") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    state.check.status = "payment-failed";
    note(state, "block", "Payment failed. The check stays open. MOD-039 is inactive, so payment is local to the check. DEP-0084.");
    return state;
  }
  if (action === "pay-check") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    state.check.status = "paid";
    note(state, "ok", "Local payment recorded on the check.");
    return state;
  }
  if (action === "close-check") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    if (state.check.status !== "paid") {
      note(state, "block", "Unpaid close refused. A failed payment keeps the check open.");
      return state;
    }
    state.check.status = "closed";
    note(state, "ok", "Check closed.");
    return state;
  }
  if (action === "room-charge") {
    note(state, "block", "Cross-business room charge refused. HRS-DEC-008 remains open. Separate businesses do not charge each other.");
    return state;
  }
  if (action === "count-stock") {
    if (!requireOperation(state, "MOD-042", ["stock"])) return state;
    state.stock.counted = true;
    note(state, "ok", `Count recorded. On hand remains ${state.stock.onHand}.`);
    return state;
  }
  if (action === "confirm-order") {
    if (!requireOperation(state, "MOD-041", ["buyer"])) return state;
    state.stock.order = "confirmed";
    note(state, "ok", "Purchase confirmed. Stock did not increase. AC-047.");
    return state;
  }
  if (action === "receive-order") {
    if (!requireOperation(state, "MOD-041", ["buyer", "stock"])) return state;
    if (state.stock.order !== "confirmed") {
      note(state, "block", "Receipt requires a confirmed order.");
      return state;
    }
    state.stock.order = "received";
    state.stock.onHand += 6;
    note(state, "ok", `Receipt increased on-hand quantity to ${state.stock.onHand}.`);
    return state;
  }
  if (action === "open-maintenance") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk"])) return state;
    state.maintenance = { status: "restricted", roomReleased: false };
    note(state, "ok", "Work order opened. The affected room stays restricted.");
    return state;
  }
  if (action === "complete-maintenance") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk"])) return state;
    state.maintenance.status = "complete";
    note(state, "ok", "Work marked complete. Completion does not release the room. AC-048.");
    return state;
  }
  if (action === "verify-maintenance") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "inspector", "frontDesk"])) return state;
    if (payload.result === "fail") {
      note(state, "block", "Verification failed. The restriction remains.");
      return state;
    }
    state.maintenance.status = "verified";
    note(state, "ok", "Restoration verified. Room release remains a separate housekeeping action.");
    return state;
  }
  if (action === "publish-workflow") {
    if (!requireOperation(state, "MOD-025", ["manager", "approver", "businessAdmin"])) return state;
    note(state, "ok", `Workflow definition version ${state.workflow.definitionVersion} published.`);
    return state;
  }
  if (action === "start-workflow") {
    if (!requireOperation(state, "MOD-025", ["manager", "approver", "employee"])) return state;
    state.workflow.instanceVersion = state.workflow.definitionVersion;
    state.workflow.instanceStatus = "running";
    note(state, "ok", `Instance started on version ${state.workflow.instanceVersion}.`);
    return state;
  }
  if (action === "edit-workflow") {
    if (!requireOperation(state, "MOD-025", ["manager", "approver", "businessAdmin"])) return state;
    state.workflow.definitionVersion += 1;
    note(state, "ok", `Definition changed to version ${state.workflow.definitionVersion}. A running instance keeps its started version.`);
    return state;
  }
  if (action === "advance-workflow") {
    if (!requireOperation(state, "MOD-025", ["employee", "manager", "approver"])) return state;
    if (state.workflow.instanceStatus !== "running") {
      note(state, "block", "No running instance.");
      return state;
    }
    state.workflow.instanceStatus = "complete";
    note(state, "ok", `Instance completed on version ${state.workflow.instanceVersion}. Current definition is version ${state.workflow.definitionVersion}.`);
    return state;
  }
  if (action === "cross-business") {
    note(state, "block", "Workspace membership failed. Rafi Khan belongs to another business and cannot open these records. Cross-business membership is not assumed. MBD-004 remains open.");
    return state;
  }
  if (action === "deactivate-attendance") {
    const business = currentBusiness(state);
    if (!business || !requireAdmin(state)) return state;
    business.modules = business.modules.filter((id) => id !== "MOD-031");
    note(state, "ok", "Attendance deactivated. New clocking stops. Existing attendance records remain visible.");
    return state;
  }

  note(state, "block", "Unknown action.");
  return state;
}

function roleModule(role: Role) {
  if (role === "employee" || role === "approver") return "";
  if (role === "frontDesk") return "MOD-004";
  if (role === "housekeeper" || role === "inspector") return "MOD-006";
  if (role === "server") return "MOD-018";
  if (role === "kitchen") return "MOD-017";
  if (role === "stock") return "MOD-042";
  if (role === "buyer") return "MOD-041";
  if (role === "manager") return "";
  return "";
}

export function nextStep(state: SimState) {
  if (!state.catalogPublished) return "Publish the catalog and the attendance-only template.";
  if (!state.customer) return "Register Northline Holdings and record entitlement.";
  const admin = state.people.find((item) => item.id === "amina");
  if (!admin?.tenantMember) return "Invite the tenant administrator.";
  if (admin.account !== "active") return "Accept the administrator invitation. Configuration stays unavailable until then.";
  if (!state.companyProfile) return "Save the company profile. The workspace does not need to be Active.";
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  if (business && business.workspace !== "active") {
    return `Finish setup for ${business.name}. Preview a published template, enter master data, invite required members, then activate.`;
  }
  if (business?.type === "hotel") {
    if (state.hotel.reservation === "none") return "Reserve a room for the hotel stay.";
    if (state.hotel.reservation === "confirmed") return "Assign a room and check the guest in.";
    if (state.hotel.reservation === "checked-in") return "Check the guest out. Checkout does not release the room.";
    if (state.hotel.roomState === "dirty") return "Clean the room. Checkout does not release it.";
    if (state.hotel.roomState !== "ready") return "Finish cleaning or inspection, then release the room only at the ready state.";
  }
  if (business?.type === "restaurant" && state.check.status !== "closed") return "Open a check, send fired items, and settle payment. A failed payment keeps the check open.";
  if (business?.type === "software" && state.task.status !== "complete") return "Assign and complete a task on this software business.";
  if (business?.type === "workforce" && state.leave.status === "none") return "Request and decide leave. Scheduling stays optional.";
  if (business?.type === "attendance" && state.attendance.timesheet !== "approved") return "Assign the clocking role, then complete clock-in, clock-out, and approval.";
  if (!state.businesses.some((item) => item.type === "attendance")) return "Create the attendance business unit and location.";
  const attendance = state.businesses.find((item) => item.type === "attendance");
  if (attendance && attendance.workspace !== "active") return "Invite the employee, preview the template, add the minimum employee record, then activate the workspace.";
  if (state.attendance.timesheet !== "approved") return "Assign the clocking role, then complete clock-in, clock-out, and approval.";
  return "Foundational journey is complete. Switch business or continue the current workspace operation.";
}
