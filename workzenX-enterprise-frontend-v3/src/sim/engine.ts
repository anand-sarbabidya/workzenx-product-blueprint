import { ACTOR_FOR_ROLE, MANDATORY_SUBMODULES, MODULES, ROLE_LABEL, TEMPLATES, submodulesFor } from "./catalog";
import { liveHotel, liveRestaurant, liveSoftware } from "./connected";
import type {
  AuditEntry,
  Business,
  BusinessOps,
  BusinessType,
  CheckRecord,
  Person,
  Role,
  SimState,
} from "./types";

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

export function defaultWorkflow(): BusinessOps["workflow"] {
  return {
    definitionVersion: 1,
    instanceVersion: null,
    instanceStatus: "none",
    templateId: "wf-approval",
    name: "Standard approval",
    stageIndex: 0,
    history: ["Definition version 1 is the starting draft."],
    stages: [
      { id: "prepare", name: "Prepare", actor: "employee", checklist: ["Attach the working note"], requiredInput: "Working note", input: "", done: false },
      { id: "review", name: "Review", actor: "manager", checklist: ["Confirm the note is complete"], requiredInput: "", input: "", done: false },
      { id: "verify", name: "Verify", actor: "approver", checklist: ["Record the verification decision"], requiredInput: "", input: "", done: false },
    ],
  };
}

export function emptyOps(): BusinessOps {
  return {
    attendance: { clockIn: null, clockOut: null, exception: null, timesheet: "none" },
    leave: { status: "none", shiftDecision: "none", replacement: "" },
    tasks: [],
    projects: [],
    hotel: { reservation: "none", guest: "", room: "", roomState: "ready", arrivalBlocked: null },
    checks: [],
    stock: { onHand: 12, counted: false, order: "none", consumedCheckIds: [], settledOrderIds: [] },
    maintenance: { status: "none", roomReleased: false, title: "", assignee: "" },
    workflow: defaultWorkflow(),
    dayClose: { status: "open", sales: 0, excluded: [], overrideReason: "", actor: "" },
    payroll: { status: "none", employee: "", hours: "", note: "" },
    reservationOverlay: {},
    roomOverlay: {},
    orderOverlay: {},
    taskOverlay: {},
  };
}

export function initialState(): SimState {
  return {
    experience: "guided",
    screen: "platform",
    guideStage: 1,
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
    businessSeq: 0,
    currentBusinessId: null,
    people: STAFF.map((item) => ({
      ...item,
      businessIds: [...item.businessIds],
      workspaceMembership: { ...item.workspaceMembership },
      roles: {},
    })),
    operations: {},
    audit: [{ id: "aud-0", businessId: null, kind: "info", text: "Simulation started. Catalog is unpublished." }],
    notice: null,
    evidenceKey: null,
  };
}

function clone(state: SimState): SimState {
  return structuredClone(state);
}

function note(state: SimState, kind: "ok" | "block", text: string, businessId: string | null = state.currentBusinessId) {
  state.notice = { kind, text };
  const entry: AuditEntry = {
    id: `aud-${state.audit.length + 1}-${state.audit.length}-${text.length}`,
    businessId,
    kind,
    text: `${kind === "block" ? "Blocked" : "Recorded"}: ${text}`,
  };
  state.audit = [entry, ...state.audit].slice(0, 80);
}

function actor(state: SimState) {
  return state.people.find((item) => item.id === ACTOR_FOR_ROLE[state.role]);
}

function currentBusiness(state: SimState) {
  return state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;
}

function ops(state: SimState) {
  const business = currentBusiness(state);
  if (!business) return null;
  if (!state.operations[business.id]) state.operations[business.id] = emptyOps();
  return state.operations[business.id];
}

function currentCheck(state: SimState): CheckRecord | null {
  const record = ops(state);
  if (!record) return null;
  return [...record.checks].reverse().find((item) => item.status !== "closed") ?? record.checks.at(-1) ?? null;
}

function adminReady(state: SimState) {
  const admin = state.people.find((item) => item.id === "amina");
  return Boolean(state.customer && state.customer.status === "active" && admin?.account === "active");
}

function requirePlatform(state: SimState) {
  const person = actor(state);
  if (state.role !== "superadmin" || person?.id !== "nabila" || person.account !== "active") {
    note(state, "block", "Role permission failed. Platform administration belongs to the Platform Superadmin.", null);
    return false;
  }
  return true;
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
  if (!admin.tenantMember) {
    note(state, "block", "Membership failed. The administrator is not a tenant member.");
    return false;
  }
  return true;
}

function requireOperation(state: SimState, moduleId: string, roles: Role[], submoduleId?: string) {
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
    note(state, "block", "Business activation failed. The workspace is not Active.");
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
  if (submoduleId && !business.submodules.includes(submoduleId)) {
    note(state, "block", `Submodule activation failed. ${submoduleId} is not activated on this workspace.`);
    return false;
  }
  const held = person.roles[business.id] ?? [];
  if (!roles.includes(state.role) || !held.includes(state.role)) {
    note(state, "block", "Role permission failed. This member does not hold the required role on this business.");
    return false;
  }
  return true;
}

export function canReadBusiness(state: SimState, businessId: string | null) {
  const person = actor(state);
  if (!person || person.account !== "active") return false;
  if (state.customer?.status === "disabled") return false;
  if (!businessId) return state.role === "superadmin" || state.role === "tenantAdmin" || state.role === "businessAdmin";
  if (!state.businesses.some((item) => item.id === businessId)) return false;
  if (state.role === "superadmin" || state.role === "tenantAdmin" || state.role === "businessAdmin") return true;
  if (!person.businessIds.includes(businessId) || person.workspaceMembership[businessId] !== "active") return false;
  return (person.roles[businessId] ?? []).includes(state.role);
}

export function visibleAudit(state: SimState) {
  const person = actor(state);
  if (!person || person.account !== "active") return [];
  if (state.customer?.status === "disabled") return [];
  return state.audit.filter((entry) => {
    if (state.role === "superadmin") return true;
    if (state.role === "tenantAdmin" || state.role === "businessAdmin") return entry.businessId === null || state.businesses.some((item) => item.id === entry.businessId);
    if (!entry.businessId) return false;
    return canReadBusiness(state, entry.businessId);
  });
}

function blankBusiness(id: string, name: string): Business {
  return {
    id,
    name,
    type: "",
    location: "",
    workspace: "draft",
    modules: [],
    inactiveModules: [],
    selected: [],
    submodules: [],
    selectedSubmodules: [],
    templateId: null,
    start: null,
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

function defaultSubmodules(moduleIds: string[]) {
  const selected: string[] = [];
  for (const moduleId of moduleIds) {
    const mandatory = MANDATORY_SUBMODULES[moduleId] ?? [];
    for (const id of mandatory) if (!selected.includes(id)) selected.push(id);
    for (const sub of submodulesFor(moduleId)) {
      if (sub.coverage === "interactive" && !selected.includes(sub.id)) selected.push(sub.id);
    }
  }
  return selected;
}

function readiness(business: Business, state: SimState) {
  const missing: string[] = [];
  if (!adminReady(state)) missing.push("Active administrator");
  if (!business.type) missing.push("Business type");
  for (const id of business.selected) {
    const mod = MODULES.find((item) => item.id === id);
    if (!mod?.entitled || !state.entitlement.includes(id)) missing.push(`${id} entitlement`);
    for (const sub of MANDATORY_SUBMODULES[id] ?? []) {
      if (!business.selectedSubmodules.includes(sub)) missing.push(`${sub} mandatory submodule`);
    }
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
  if (business.selected.includes("MOD-006") && !business.selected.includes("MOD-002")) missing.push("Room context for housekeeping");
  if (business.selected.includes("MOD-042") && !business.storeroom) missing.push("Storeroom");
  if (business.selected.includes("MOD-025") && !state.customer) missing.push("DEP-0010 workflow runtime");
  if (business.inspectionRequired && business.selected.includes("MOD-006") && !business.selectedSubmodules.includes("SUB-0013")) {
    missing.push("SUB-0013 inspection submodule");
  }
  if (business.selected.length === 0) missing.push("At least one module");
  return missing;
}

function locked(business: Business) {
  return business.workspace === "active";
}

export function apply(prev: SimState, action: string, payload: Record<string, string> = {}): SimState {
  const state = clone(prev);
  state.notice = null;

  if (action === "experience") {
    state.experience = payload.experience === "explore" ? "explore" : "guided";
    return state;
  }
  if (action === "screen") {
    state.screen = payload.screen as SimState["screen"];
    return state;
  }
  if (action === "guide-stage") {
    state.guideStage = Number(payload.stage || "1");
    return state;
  }
  if (action === "role") {
    state.role = payload.role as Role;
    state.notice = { kind: "ok", text: `Simulation control: now acting as ${ROLE_LABEL[payload.role] ?? payload.role}. This is not authentication.` };
    return state;
  }
  if (action === "business") {
    const next = state.businesses.find((item) => item.id === payload.id);
    if (!next) {
      note(state, "block", "That business is not in this tenant.");
      return state;
    }
    if (!canReadBusiness({ ...state, currentBusinessId: next.id }, next.id)) {
      note(state, "block", "Workspace membership failed. This person cannot open that business. Switch to a role that belongs to it.", next.id);
      return state;
    }
    state.currentBusinessId = next.id;
    note(state, "ok", `Switched to ${next.name} (${next.id}). Records follow this business only.`, next.id);
    return state;
  }
  if (action === "clear-notice") {
    state.notice = null;
    return state;
  }
  if (action === "evidence") {
    state.evidenceKey = payload.key || null;
    return state;
  }
  if (action === "reset") return initialState();

  if (action === "publish-catalog") {
    if (!requirePlatform(state)) return state;
    state.catalogPublished = true;
    state.templates["tpl-attendance"] = "published";
    note(state, "ok", "Catalog published. Attendance-only template version 1 is published. Other templates remain draft until published.", null);
    return state;
  }
  if (action === "publish-template") {
    if (!requirePlatform(state)) return state;
    state.templates[payload.id] = "published";
    const template = TEMPLATES.find((item) => item.id === payload.id);
    note(state, "ok", `${template?.name ?? "Template"} published.`, null);
    return state;
  }
  if (action === "offer-draft") {
    note(state, "block", "Draft template cannot be selected. RX-SCN-001.", null);
    return state;
  }
  if (action === "register-customer") {
    if (!requirePlatform(state)) return state;
    if (!state.catalogPublished) {
      note(state, "block", "Catalog is not published.", null);
      return state;
    }
    const customerName = payload.name?.trim() || "Northline Holdings";
    const contact = payload.contact?.trim() || "Amina Rahman";
    if (customerName.length < 3) {
      note(state, "block", "Customer name must contain at least three characters.", null);
      return state;
    }
    state.customer = {
      name: customerName,
      contact,
      status: "active",
      tenantStatus: "provisioning",
    };
    state.entitlement = MODULES.filter((item) => item.entitled).map((item) => item.id);
    note(state, "ok", "Customer, tenant, and company are separate records. Tenant is Provisioning. No business module is active.", null);
    return state;
  }
  if (action === "disable-customer") {
    if (!requirePlatform(state)) return state;
    if (!state.customer) return state;
    state.customer.status = "disabled";
    note(state, "block", "Customer Disabled. Setup and operation stop. Records remain.", null);
    return state;
  }
  if (action === "restore-customer") {
    if (!requirePlatform(state)) return state;
    if (!state.customer) return state;
    state.customer.status = "active";
    note(state, "ok", "Customer restored to Active.", null);
    return state;
  }
  if (action === "invite-admin") {
    if (!requirePlatform(state) || !state.customer) {
      if (state.role === "superadmin" && !state.customer) note(state, "block", "Administrator invitation requires a registered customer.", null);
      return state;
    }
    const admin = state.people.find((item) => item.id === "amina")!;
    if (admin.account === "active") {
      note(state, "block", "The administrator account is already Active. Re-invitation does not change the account.", null);
      return state;
    }
    admin.account = "invited";
    admin.tenantMember = true;
    state.customer.tenantStatus = "onboarding";
    note(state, "ok", "Amina Rahman is Invited. An invited administrator cannot configure a workspace.", null);
    return state;
  }
  if (action === "accept") {
    const person = state.people.find((item) => item.id === payload.id);
    if (!person) return state;
    if (state.customer?.status === "disabled") {
      note(state, "block", "Customer account is Disabled.");
      return state;
    }
    const acting = actor(state);
    const administrator = state.people.find((item) => item.id === "amina");
    const adminMayAccept = state.role === "superadmin" || ((state.role === "tenantAdmin" || state.role === "businessAdmin") && administrator?.account === "active");
    if (acting?.id !== person.id && !adminMayAccept) {
      note(state, "block", "Role permission failed. Only the invited person or an active administrator can accept this invitation.");
      return state;
    }
    if (person.account === "suspended") {
      note(state, "block", "A suspended account cannot be activated by accepting an invitation. Restore the account.");
      return state;
    }
    if (person.account === "active") {
      note(state, "block", `${person.name} is already Active. Accepting the invitation does not change the account.`);
      return state;
    }
    if (person.account !== "invited") {
      note(state, "block", "Only an invited account can accept an invitation.");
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
    const companyName = state.customer?.name ?? "Northline Holdings";
    state.companyProfile = `${companyName}, customer organization`;
    state.legalEntity = `${companyName} Legal Entity, shown separately and not finalized. MBD-002 remains open.`;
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
    state.businessSeq += 1;
    const business = blankBusiness(`biz-${String(state.businessSeq).padStart(4, "0")}`, payload.name || type);
    business.type = type;
    business.location = payload.location || "Dhaka";
    state.businesses.push(business);
    state.operations[business.id] = emptyOps();
    state.currentBusinessId = business.id;
    note(state, "ok", `${business.name} created as ${business.id}. The business unit is not operational. Workspace is Draft.`, business.id);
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
    if (person.workspaceMembership[business.id] !== "active") person.workspaceMembership[business.id] = "pending";
    note(state, "ok", `${person.name} has tenant and business membership. Workspace membership is Pending. A role is not assigned by invitation.`);
    return state;
  }
  if (action === "assign-role-early") {
    note(state, "block", "Operational role assignment waits until the workspace is Active and the person is an active member.");
    return state;
  }
  if (action === "preview-template") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    const template = TEMPLATES.find((item) => item.id === payload.id);
    if (!business || !template) return state;
    if (locked(business)) {
      note(state, "block", "An Active workspace cannot be reconfigured by previewing a template.");
      return state;
    }
    if (state.templates[template.id] !== "published") {
      note(state, "block", "Draft template cannot be selected.");
      return state;
    }
    if (business.type && template.type !== business.type) {
      note(state, "block", "Template business type does not match this business unit.");
      return state;
    }
    business.templateId = template.id;
    business.start = "template";
    business.selected = [...template.modules];
    business.selectedSubmodules = [...template.submodules];
    business.workspace = "previewed";
    note(state, "ok", "Template preview recorded. Preview does not activate the workspace or create operational records.");
    return state;
  }
  if (action === "empty-start") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    if (locked(business)) {
      note(state, "block", "An Active workspace cannot be returned to a blank start.");
      return state;
    }
    business.templateId = null;
    business.start = "blank";
    business.selected = [];
    business.selectedSubmodules = [];
    business.workspace = "configuring";
    note(state, "ok", "Blank start. The workspace is Configuring, not Active.");
    return state;
  }
  if (action === "apply-bundle") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    if (locked(business)) {
      note(state, "block", "An Active workspace cannot be reconfigured from a solution bundle.");
      return state;
    }
    const modules = (payload.modules || "").split(",").filter(Boolean);
    for (const id of modules) {
      if (!state.entitlement.includes(id)) {
        note(state, "block", `Commercial entitlement failed. ${id} cannot be selected.`);
        return state;
      }
    }
    business.selected = Array.from(new Set([...business.selected, ...modules]));
    business.selectedSubmodules = defaultSubmodules(business.selected);
    business.scheduling = business.selected.includes("MOD-033");
    business.workspace = "configuring";
    note(state, "ok", "Solution bundle applied. Modules and eligible submodules can still be adjusted before readiness.");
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
    if (locked(business)) {
      note(state, "block", "An Active workspace cannot be destructively reconfigured. Use the labeled add-module action when it is offered.");
      return state;
    }
    business.workspace = "configuring";
    business.selected = business.selected.includes(mod.id)
      ? business.selected.filter((id) => id !== mod.id)
      : [...business.selected, mod.id];
    business.selectedSubmodules = business.selectedSubmodules.filter((id) => {
      const sub = submodulesForOwner(id);
      return sub ? business.selected.includes(sub) : false;
    });
    for (const id of defaultSubmodules(business.selected)) {
      if (!business.selectedSubmodules.includes(id)) business.selectedSubmodules.push(id);
    }
    business.scheduling = business.selected.includes("MOD-033");
    note(state, "ok", `${mod.id} selection updated. Optional modules stay off until selected.`);
    return state;
  }
  if (action === "toggle-submodule") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    if (locked(business)) {
      note(state, "block", "An Active workspace cannot change submodule selection.");
      return state;
    }
    const sub = payload.id;
    const owner = submodulesForOwner(sub);
    if (!owner || !business.selected.includes(owner)) {
      note(state, "block", "Select the parent module before choosing a submodule.");
      return state;
    }
    const mandatory = (MANDATORY_SUBMODULES[owner] ?? []).includes(sub);
    if (mandatory && business.selectedSubmodules.includes(sub)) {
      note(state, "block", `${sub} is mandatory for ${owner} and cannot be removed.`);
      return state;
    }
    business.workspace = "configuring";
    business.selectedSubmodules = business.selectedSubmodules.includes(sub)
      ? business.selectedSubmodules.filter((id) => id !== sub)
      : [...business.selectedSubmodules, sub];
    business.timesheetApproval = business.selectedSubmodules.includes("SUB-0047");
    note(state, "ok", `${sub} selection updated.`);
    return state;
  }
  if (action === "master-data") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    if (locked(business)) {
      note(state, "block", "An Active workspace cannot change master data or policies.");
      return state;
    }
    if (payload.field === "employee") business.employeeRecord = true;
    if (payload.field === "outlet") business.outlet = true;
    if (payload.field === "menu") business.menuItem = true;
    if (payload.field === "property") business.property = true;
    if (payload.field === "rooms") business.roomsReady = true;
    if (payload.field === "storeroom") business.storeroom = true;
    if (payload.field === "inspection") business.inspectionRequired = payload.value === "yes";
    if (payload.field === "arrival") business.arrivalPolicy = payload.value === "continue" ? "continue" : "block";
    if (business.workspace === "ready") business.workspace = "configuring";
    note(state, "ok", "Workspace master data or policy recorded. Open decisions stay labeled. Readiness must be checked again.");
    return state;
  }
  if (action === "check-readiness") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business) return state;
    if (locked(business)) {
      note(state, "block", "The workspace is already Active.");
      return state;
    }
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
    if (business.workspace !== "ready") {
      note(state, "block", "Activation requires an explicit Ready state. Run readiness checks first.");
      return state;
    }
    const missing = readiness(business, state);
    if (missing.length) {
      business.workspace = "blocked";
      note(state, "block", `Activation blocked. Missing: ${missing.join("; ")}.`);
      return state;
    }
    business.modules = [...business.selected];
    business.submodules = [...business.selectedSubmodules];
    business.inactiveModules = [];
    business.workspace = "active";
    if (!state.operations[business.id]) state.operations[business.id] = emptyOps();
    for (const person of state.people) {
      if (person.workspaceMembership[business.id] === "pending" && person.account === "active") {
        person.workspaceMembership[business.id] = "active";
      }
    }
    if (state.customer) state.customer.tenantStatus = "active";
    note(state, "ok", "Workspace Active. Only activated modules appear as operations. Role assignment still requires membership.");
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
    if (!person.businessIds.includes(business.id) || person.workspaceMembership[business.id] !== "active") {
      note(state, "block", "Membership failed. Role assignment does not create business or workspace membership.");
      return state;
    }
    const needed = roleModule(role);
    if (needed && !business.modules.includes(needed)) {
      note(state, "block", `Role cannot exceed activated modules. ${needed} is inactive.`);
      return state;
    }
    person.roles[business.id] = Array.from(new Set([...(person.roles[business.id] ?? []), role]));
    note(state, "ok", `${person.name} holds ${role} on ${business.name}. Membership was already required.`);
    return state;
  }
  if (action === "suspend") {
    if (state.role !== "superadmin" && state.role !== "tenantAdmin" && state.role !== "businessAdmin") {
      note(state, "block", "Role permission failed. Account suspension is an administration action.");
      return state;
    }
    if (state.role !== "superadmin" && !requireAdmin(state)) return state;
    const person = state.people.find((item) => item.id === payload.id);
    if (!person) return state;
    if (person.id === "nabila") {
      note(state, "block", "The Platform Superadmin account cannot be suspended from customer administration.", null);
      return state;
    }
    person.account = "suspended";
    note(state, "ok", "Account suspended. History remains.");
    return state;
  }
  if (action === "restore-account") {
    if (state.role !== "superadmin" && state.role !== "tenantAdmin" && state.role !== "businessAdmin") {
      note(state, "block", "Role permission failed. Account restoration is an administration action.");
      return state;
    }
    if (state.role !== "superadmin" && !requireAdmin(state)) return state;
    const person = state.people.find((item) => item.id === payload.id);
    if (!person) return state;
    if (person.account !== "suspended") {
      note(state, "block", "Restore applies only to a suspended account. An invited account must accept the invitation.");
      return state;
    }
    person.account = "active";
    note(state, "ok", "Account restored to Active.");
    return state;
  }
  if (action === "add-module") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    if (!business || business.workspace !== "active") {
      note(state, "block", "Add-module applies only to an Active business.");
      return state;
    }
    const horizontal = ["MOD-031", "MOD-032", "MOD-033", "MOD-023", "MOD-025"];
    if (!(payload.id === "MOD-032" && business.type === "attendance") && !horizontal.includes(payload.id)) {
      note(state, "block", "Only horizontal modules can be added to an active business in this demonstration. MBD-009 remains open.");
      return state;
    }
    if (payload.id !== "MOD-032" || business.type !== "attendance") {
      if (!state.entitlement.includes(payload.id)) {
        note(state, "block", `Commercial entitlement failed. ${payload.id} is not entitled.`);
        return state;
      }
      if ((payload.id === "MOD-031" || payload.id === "MOD-032" || payload.id === "MOD-023") && !business.employeeRecord) {
        business.employeeRecord = true;
      }
      if (!business.modules.includes(payload.id)) business.modules.push(payload.id);
      for (const sub of MANDATORY_SUBMODULES[payload.id] ?? []) {
        if (!business.submodules.includes(sub)) business.submodules.push(sub);
      }
      business.inactiveModules = business.inactiveModules.filter((id) => id !== payload.id);
      note(state, "ok", `${payload.id} added to ${business.name}. Existing records were kept. MBD-009 remains open.`);
      return state;
    }
    if (!state.entitlement.includes("MOD-032")) {
      note(state, "block", "Commercial entitlement failed. MOD-032 is not entitled.");
      return state;
    }
    if (!business.employeeRecord) {
      note(state, "block", "Employee record is required before Leave can be added.");
      return state;
    }
    if (!business.modules.includes("MOD-032")) business.modules.push("MOD-032");
    for (const sub of ["SUB-0048", "SUB-0049"]) {
      if (!business.submodules.includes(sub)) business.submodules.push(sub);
    }
    business.inactiveModules = business.inactiveModules.filter((id) => id !== "MOD-032");
    note(state, "ok", "Leave added to the active attendance business. Existing attendance records were kept. MBD-009 remains open.");
    return state;
  }

  const record = ops(state);
  const business = currentBusiness(state);

  if (action === "clock-in") {
    if (!requireOperation(state, "MOD-031", ["employee"], "SUB-0046")) return state;
    if (record!.attendance.timesheet === "approved" || record!.attendance.clockIn) {
      note(state, "block", "Clock-in refused. This business already has a clock-in or an approved timesheet.");
      return state;
    }
    record!.attendance.clockIn = "09:02";
    record!.attendance.exception = null;
    note(state, "ok", "Clock-in recorded on this business only.");
    return state;
  }
  if (action === "clock-out") {
    if (!requireOperation(state, "MOD-031", ["employee"], "SUB-0046")) return state;
    if (!record!.attendance.clockIn) {
      record!.attendance.exception = "Missing clock-in";
      record!.attendance.timesheet = "needs-review";
      note(state, "block", "Attendance exception: missing clock-in. Recovery is to correct the exception.");
      return state;
    }
    record!.attendance.clockOut = "17:41";
    record!.attendance.timesheet = business?.submodules.includes("SUB-0047") ? "needs-review" : "approved";
    note(state, "ok", "Clock-out recorded on this business.");
    return state;
  }
  if (action === "correct-exception") {
    if (!requireOperation(state, "MOD-031", ["employee", "approver"], "SUB-0046")) return state;
    record!.attendance.clockIn = record!.attendance.clockIn ?? "09:02";
    record!.attendance.exception = null;
    note(state, "ok", "Exception corrected. The cycle can continue.");
    return state;
  }
  if (action === "approve-time") {
    if (!requireOperation(state, "MOD-031", ["approver"], "SUB-0047")) return state;
    if (!record!.attendance.clockOut) {
      note(state, "block", "Timesheet cannot be approved before clock-out.");
      return state;
    }
    record!.attendance.timesheet = "approved";
    note(state, "ok", "Attendance cycle approved on this business.");
    return state;
  }
  if (action === "request-leave") {
    if (!requireOperation(state, "MOD-032", ["employee"], "SUB-0048")) return state;
    if (record!.leave.status === "pending" || record!.leave.status === "approved") {
      note(state, "block", "Leave request refused. This business already has a pending or approved request.");
      return state;
    }
    record!.leave.status = "pending";
    note(state, "ok", "Leave request submitted. Scheduling is not required. DEP-0032 is optional.");
    return state;
  }
  if (action === "decide-leave") {
    if (!requireOperation(state, "MOD-032", ["approver"], "SUB-0049")) return state;
    if (record!.leave.status !== "pending") {
      note(state, "block", "Leave approval requires a pending request.");
      return state;
    }
    record!.leave.status = payload.decision === "decline" ? "declined" : "approved";
    note(state, "ok", record!.leave.status === "approved" ? "Leave approved and stored." : "Leave declined.");
    return state;
  }
  if (action === "shift-decision") {
    if (!business?.modules.includes("MOD-033")) {
      note(state, "block", "Scheduling is inactive. Leave finishes without a shift decision.");
      return state;
    }
    if (!requireOperation(state, "MOD-033", ["manager", "approver"], "SUB-0050")) return state;
    if (payload.replacement === "outsider") {
      note(state, "block", "Replacement is ineligible. Choose another person. WFM-DEC-004 remains open.");
      return state;
    }
    record!.leave.shiftDecision = "covered";
    record!.leave.replacement = "Farhan Islam";
    note(state, "ok", "Shift decision recorded as a provisional policy. WFM-DEC-004 is not approved.");
    return state;
  }
  if (action === "create-task") {
    if (!requireOperation(state, "MOD-023", ["manager", "approver", "businessAdmin"], "SUB-0032")) return state;
    record!.tasks.push({
      id: `task-${record!.tasks.length + 1}`,
      title: payload.title || "Prepare the release note",
      status: "open",
      assignee: "",
      projectId: payload.projectId || record!.projects[0]?.id || "",
    });
    note(state, "ok", "Task created. DEP-0009 does not require workflow management.");
    return state;
  }
  if (action === "assign-task") {
    if (!requireOperation(state, "MOD-023", ["manager", "approver", "businessAdmin"], "SUB-0032")) return state;
    const task = record!.tasks.find((item) => item.status === "open") ?? record!.tasks[0];
    if (!task || task.status !== "open") {
      note(state, "block", "Task assignment requires a created task that is still open.");
      return state;
    }
    const assigneeId = payload.assignee || "sohana";
    const assignee = state.people.find((item) => item.id === assigneeId);
    if (!assignee || !business || !assignee.businessIds.includes(business.id) || assignee.workspaceMembership[business.id] !== "active" || assignee.account !== "active") {
      note(state, "block", "Assignee is not an eligible member of this business.");
      return state;
    }
    task.assignee = assignee.name;
    task.status = "assigned";
    note(state, "ok", `Task assigned to ${assignee.name}.`);
    return state;
  }
  if (action === "complete-task") {
    if (!requireOperation(state, "MOD-023", ["employee"])) return state;
    if (payload.id && business && !payload.id.startsWith("task-")) {
      const current = liveSoftware(business, record!);
      const seeded = current.tasks.find((item) => item.id === payload.id);
      if (!seeded || seeded.status !== "assigned" || seeded.assignee !== actor(state)?.name) {
        note(state, "block", "The selected task is not assigned to this employee.");
        return state;
      }
      record!.taskOverlay[seeded.id] = "complete";
      note(state, "ok", `${seeded.title} completed.`);
      return state;
    }
    const task = record!.tasks.find((item) => item.status === "assigned" && item.assignee === actor(state)?.name);
    if (!task) {
      note(state, "block", "No assigned task is waiting for this employee.");
      return state;
    }
    task.status = "complete";
    note(state, "ok", "Task completed without attendance or hotel modules.");
    return state;
  }
  if (action === "reserve") {
    if (!requireOperation(state, "MOD-003", ["frontDesk"], "SUB-0005")) return state;
    record!.hotel.reservation = "confirmed";
    record!.hotel.guest = "Farida Noor";
    note(state, "ok", "Reservation confirmed for guest Farida Noor.");
    return state;
  }
  if (action === "assign-room") {
    if (!requireOperation(state, "MOD-004", ["frontDesk"], "SUB-0008")) return state;
    if (record!.hotel.reservation !== "confirmed") {
      note(state, "block", "Room assignment requires a confirmed reservation.");
      return state;
    }
    if (payload.room === "none") {
      note(state, "block", "No assignable room. Check-in stays blocked. DEP-0046.");
      return state;
    }
    record!.hotel.room = "204";
    record!.hotel.roomState = payload.ready === "no" ? "not-ready" : "ready";
    note(state, "ok", `Room 204 assigned. Readiness is ${record!.hotel.roomState}.`);
    return state;
  }
  if (action === "check-in") {
    if (!requireOperation(state, "MOD-004", ["frontDesk"], "SUB-0008")) return state;
    if (payload.id && business && !payload.id.endsWith("-LIVE")) {
      const current = liveHotel(business, record!);
      const stay = current.reservations.find((item) => item.id === payload.id);
      if (!stay) {
        note(state, "block", "That reservation is not on this business.");
        return state;
      }
      if (stay.status !== "arriving" && stay.status !== "confirmed") {
        note(state, "block", "Check-in requires an arriving reservation.");
        return state;
      }
      const room = current.rooms.find((item) => item.number === stay.room);
      if (!room || room.state !== "ready") {
        note(state, "block", `Room ${stay.room} is not ready. Check-in stays blocked.`);
        return state;
      }
      record!.reservationOverlay[stay.id] = "in-house";
      record!.roomOverlay[stay.room] = "occupied";
      note(state, "ok", `${stay.guest} checked in to room ${stay.room}.`);
      return state;
    }
    if (record!.hotel.reservation !== "confirmed" || !record!.hotel.room) {
      note(state, "block", "Required dependency inactive. Check-in needs a reservation and an assigned room.");
      return state;
    }
    if (record!.hotel.roomState !== "ready") {
      if (business?.arrivalPolicy === "continue") {
        record!.hotel.reservation = "checked-in";
        record!.hotel.roomState = "occupied";
        record!.hotel.arrivalBlocked = null;
        note(state, "ok", "Arrival continued under the selected property policy. HRS-DEC-001 remains open. This is not an approved rule.");
        return state;
      }
      record!.hotel.arrivalBlocked = "Room 204 is not ready. Property policy blocks arrival. HRS-DEC-001.";
      note(state, "block", record!.hotel.arrivalBlocked);
      return state;
    }
    record!.hotel.reservation = "checked-in";
    record!.hotel.roomState = "occupied";
    note(state, "ok", "Guest is in house. The room is occupied, not available.");
    return state;
  }
  if (action === "checkout") {
    if (!requireOperation(state, "MOD-004", ["frontDesk"])) return state;
    if (payload.id && business && !payload.id.endsWith("-LIVE")) {
      const current = liveHotel(business, record!);
      const stay = current.reservations.find((item) => item.id === payload.id);
      if (!stay || stay.status !== "in-house") {
        note(state, "block", "Checkout requires the selected in-house stay.");
        return state;
      }
      record!.reservationOverlay[stay.id] = "checked-out";
      record!.roomOverlay[stay.room] = "dirty";
      note(state, "ok", `${stay.guest} checked out. Room ${stay.room} is dirty and is not released.`);
      return state;
    }
    if (record!.hotel.reservation !== "checked-in") {
      note(state, "block", "No in-house stay.");
      return state;
    }
    record!.hotel.reservation = "checked-out";
    record!.hotel.roomState = "dirty";
    note(state, "ok", "Checkout recorded. The room is dirty and is not released. AC-044.");
    return state;
  }
  if (action === "clean-room") {
    if (!requireOperation(state, "MOD-006", ["housekeeper"], "SUB-0012")) return state;
    if (record!.hotel.roomState !== "dirty") {
      note(state, "block", "Room is not waiting for cleaning.");
      return state;
    }
    record!.hotel.roomState = "clean";
    note(state, "ok", "Room cleaned. Release still follows the ready-state rule.");
    return state;
  }
  if (action === "inspect-room") {
    if (!requireOperation(state, "MOD-006", ["inspector"], "SUB-0013")) return state;
    if (!business?.inspectionRequired) {
      note(state, "block", "Inspection is off for this property. HRS-DEC-003 remains open.");
      return state;
    }
    if (record!.hotel.roomState !== "clean") {
      note(state, "block", "Inspection pass requires a cleaned room.");
      return state;
    }
    if (payload.result === "fail") {
      record!.hotel.roomState = "dirty";
      note(state, "block", "Failed inspection returns the room to cleaning. The room is not offered for arrival.");
      return state;
    }
    record!.hotel.roomState = "inspected";
    note(state, "ok", "Inspection passed.");
    return state;
  }
  if (action === "release-room") {
    if (!requireOperation(state, "MOD-006", ["housekeeper", "inspector", "frontDesk"])) return state;
    const maintenanceOpen = record!.maintenance.status !== "none" && record!.maintenance.status !== "verified" && record!.maintenance.status !== "closed";
    if (maintenanceOpen) {
      note(state, "block", "Maintenance restriction is still open. Room release requires verification.");
      return state;
    }
    const maintenanceReady = (record!.maintenance.status === "verified" || record!.maintenance.status === "closed") && !record!.maintenance.roomReleased;
    const ready = business?.inspectionRequired
      ? record!.hotel.roomState === "inspected" || (maintenanceReady && record!.hotel.roomState === "ready")
      : record!.hotel.roomState === "clean" || record!.hotel.roomState === "inspected" || (maintenanceReady && record!.hotel.roomState === "ready");
    if (!ready) {
      note(state, "block", "Room is not at the configured ready state. It cannot be released.");
      return state;
    }
    record!.hotel.roomState = "ready";
    record!.maintenance.roomReleased = true;
    note(state, "ok", "Room released for the next arrival.");
    return state;
  }
  if (action === "open-check") {
    if (!requireOperation(state, "MOD-018", ["server"], "SUB-0026")) return state;
    if (record!.dayClose.status !== "open") {
      note(state, "block", "This business day is closed. A new check cannot be opened.");
      return state;
    }
    if (record!.checks.some((item) => item.status !== "closed")) {
      note(state, "block", "An open check already exists on this outlet.");
      return state;
    }
    record!.checks.push({ id: `chk-${business?.id ?? "live"}-${record!.checks.length + 1}`, status: "open", item: "Grilled hilsa" });
    note(state, "ok", "Check opened. Hotel modules are not required.");
    return state;
  }
  if (action === "send-check") {
    if (!requireOperation(state, "MOD-018", ["server"], "SUB-0026")) return state;
    const check = currentCheck(state);
    if (!check || check.status !== "open") {
      note(state, "block", "Send requires an existing open check.");
      return state;
    }
    check.status = "sent";
    note(state, "ok", business?.modules.includes("MOD-017") ? "Fired item sent to the kitchen." : "Check sent. Kitchen module is inactive, so settlement can still use local payment.");
    return state;
  }
  if (action === "prepare-item") {
    if (!requireOperation(state, "MOD-017", ["kitchen"], "SUB-0025")) return state;
    if (payload.id && business && !payload.id.startsWith("chk-")) {
      const current = liveRestaurant(business, record!);
      const order = current.orders.find((item) => item.id === payload.id);
      if (!order || order.status !== "sent") {
        note(state, "block", "Kitchen prepares only the selected fired item.");
        return state;
      }
      record!.orderOverlay[order.id] = "prepared";
      note(state, "ok", `Kitchen completed ${order.item} on ${order.id}.`);
      return state;
    }
    const check = currentCheck(state);
    if (!check || check.status !== "sent") {
      note(state, "block", "Kitchen prepares only fired items on an existing check.");
      return state;
    }
    check.status = "prepared";
    note(state, "ok", "Kitchen completed the fired item.");
    return state;
  }
  if (action === "fail-payment") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    const check = currentCheck(state);
    if (!check || check.status === "closed" || check.status === "paid") {
      note(state, "block", "Payment requires an existing unpaid restaurant check.");
      return state;
    }
    check.status = "payment-failed";
    note(state, "block", "Payment failed. The check stays open. MOD-039 is inactive, so payment is local to the check. DEP-0084.");
    return state;
  }
  if (action === "pay-check") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    const check = currentCheck(state);
    if (!check || check.status === "closed" || check.status === "paid") {
      note(state, "block", "Payment requires an existing unpaid restaurant check.");
      return state;
    }
    if (business?.modules.includes("MOD-017") && check.status !== "prepared" && check.status !== "payment-failed") {
      note(state, "block", "Payment waits until the kitchen prepares the fired item.");
      return state;
    }
    check.status = "paid";
    if (business?.modules.includes("MOD-042") && !record!.stock.consumedCheckIds.includes(check.id)) {
      record!.stock.onHand = Math.max(0, record!.stock.onHand - 1);
      record!.stock.consumedCheckIds.push(check.id);
      note(state, "ok", `Local payment recorded. Inventory consumed one unit. On hand is ${record!.stock.onHand}.`);
    } else {
      note(state, "ok", "Local payment recorded on the check.");
    }
    return state;
  }
  if (action === "close-check") {
    if (!requireOperation(state, "MOD-018", ["server"])) return state;
    const check = currentCheck(state);
    if (!check) {
      note(state, "block", "Close requires an existing restaurant check.");
      return state;
    }
    if (check.status !== "paid") {
      note(state, "block", "Unpaid close refused. A failed payment keeps the check open.");
      return state;
    }
    check.status = "closed";
    note(state, "ok", "Check closed.");
    return state;
  }
  if (action === "room-charge") {
    note(state, "block", "Cross-business room charge refused. HRS-DEC-008 remains open. Separate businesses do not charge each other.");
    return state;
  }
  if (action === "count-stock") {
    if (!requireOperation(state, "MOD-042", ["stock"], "SUB-0084")) return state;
    record!.stock.counted = true;
    note(state, "ok", `Count recorded. On hand remains ${record!.stock.onHand}.`);
    return state;
  }
  if (action === "confirm-order") {
    if (!requireOperation(state, "MOD-041", ["buyer"], "SUB-0062")) return state;
    if (record!.stock.order === "confirmed" || record!.stock.order === "received") {
      note(state, "block", "This order is already confirmed or received. A second receipt needs a new order.");
      return state;
    }
    record!.stock.order = "confirmed";
    note(state, "ok", "Purchase confirmed. Stock did not increase. AC-047.");
    return state;
  }
  if (action === "receive-order") {
    if (!requireOperation(state, "MOD-041", ["buyer", "stock"])) return state;
    if (record!.stock.order !== "confirmed") {
      note(state, "block", "Receipt requires a confirmed order.");
      return state;
    }
    record!.stock.order = "received";
    if (business?.modules.includes("MOD-042")) {
      record!.stock.onHand += 6;
      note(state, "ok", `Receipt increased on-hand quantity to ${record!.stock.onHand}.`);
    } else {
      note(state, "ok", "Receipt recorded. Inventory is inactive, so stock did not increase. DEP-0061.");
    }
    return state;
  }
  if (action === "open-maintenance") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk"], "SUB-0040")) return state;
    record!.maintenance = { status: "restricted", roomReleased: false, title: record!.maintenance.title || "Room restriction after work order", assignee: record!.maintenance.assignee || "Engineering" };
    note(state, "ok", "Work order opened. The affected room stays restricted.");
    return state;
  }
  if (action === "complete-maintenance") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk"])) return state;
    if (record!.maintenance.status !== "restricted" && record!.maintenance.status !== "open" && record!.maintenance.status !== "assigned") {
      note(state, "block", "Completion requires an open work order.");
      return state;
    }
    record!.maintenance.status = "complete";
    note(state, "ok", "Work marked complete. Completion does not release the room. AC-048.");
    return state;
  }
  if (action === "verify-maintenance") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "inspector", "frontDesk"])) return state;
    if (record!.maintenance.status !== "complete") {
      note(state, "block", "Verification requires completed work.");
      return state;
    }
    if (payload.result === "fail") {
      note(state, "block", "Verification failed. The restriction remains.");
      return state;
    }
    record!.maintenance.status = "verified";
    note(state, "ok", "Restoration verified. Room release remains a separate housekeeping action.");
    return state;
  }
  if (action === "select-workflow-template") {
    if (!requireOperation(state, "MOD-025", ["manager", "approver", "businessAdmin"], "SUB-0036")) return state;
    if (record!.workflow.instanceStatus === "running") {
      note(state, "block", "A running instance keeps its started version. Template selection waits until that instance completes.");
      return state;
    }
    const templateId = payload.id || "wf-approval";
    record!.workflow = defaultWorkflow();
    record!.workflow.templateId = templateId;
    if (templateId === "wf-incident") {
      record!.workflow.name = "Incident review";
      record!.workflow.stages = [
        { id: "log", name: "Log incident", actor: "employee", checklist: ["Describe the incident"], requiredInput: "Incident summary", input: "", done: false },
        { id: "triage", name: "Triage", actor: "manager", checklist: ["Set the recovery owner"], requiredInput: "Recovery owner", input: "", done: false },
        { id: "close", name: "Close review", actor: "approver", checklist: ["Confirm the recovery action"], requiredInput: "", input: "", done: false },
      ];
    } else if (templateId === "wf-release") {
      record!.workflow.name = "Release note approval";
    } else {
      record!.workflow.name = "Standard approval";
      record!.workflow.templateId = "wf-approval";
    }
    record!.workflow.history = [`Template ${record!.workflow.name} selected. Preview does not start an instance.`];
    note(state, "ok", `${record!.workflow.name} is ready to preview. No instance has started.`);
    return state;
  }
  if (action === "record-workflow-input") {
    if (!requireOperation(state, "MOD-025", ["employee", "manager", "approver"])) return state;
    if (record!.workflow.instanceStatus !== "running") {
      note(state, "block", "A required input can be recorded only on a running instance.");
      return state;
    }
    const stage = record!.workflow.stages[record!.workflow.stageIndex];
    if (!stage) {
      note(state, "block", "No workflow stage is waiting.");
      return state;
    }
    if (stage.actor !== state.role) {
      note(state, "block", `This stage belongs to ${stage.actor}. The current role cannot record its input.`);
      return state;
    }
    const value = payload.value?.trim() ?? "";
    if (stage.requiredInput && value.length < 3) {
      note(state, "block", `${stage.requiredInput} is required before this stage can finish.`);
      return state;
    }
    stage.input = value || "Checklist confirmed";
    record!.workflow.history = [`${stage.name}: input recorded.`, ...record!.workflow.history];
    note(state, "ok", `${stage.name} input recorded.`);
    return state;
  }
  if (action === "complete-workflow-stage") {
    if (!requireOperation(state, "MOD-025", ["employee", "manager", "approver"])) return state;
    if (record!.workflow.instanceStatus !== "running") {
      note(state, "block", "No running instance.");
      return state;
    }
    const stage = record!.workflow.stages[record!.workflow.stageIndex];
    if (!stage || stage.done) {
      note(state, "block", "No open workflow stage is waiting.");
      return state;
    }
    if (stage.actor !== state.role) {
      note(state, "block", `Blocking condition: ${stage.name} is assigned to ${stage.actor}.`);
      return state;
    }
    if (stage.requiredInput && stage.input.trim().length < 3) {
      note(state, "block", `Blocking condition: ${stage.requiredInput} is missing. Record the input, then continue.`);
      return state;
    }
    stage.done = true;
    record!.workflow.history = [`${stage.name} completed by ${state.role}.`, ...record!.workflow.history];
    if (record!.workflow.stageIndex < record!.workflow.stages.length - 1) {
      record!.workflow.stageIndex += 1;
      const next = record!.workflow.stages[record!.workflow.stageIndex];
      note(state, "ok", `${stage.name} completed. Next stage is ${next.name}, assigned to ${next.actor}.`);
      return state;
    }
    record!.workflow.instanceStatus = "complete";
    note(state, "ok", `Workflow completed on version ${record!.workflow.instanceVersion}.`);
    return state;
  }
  if (action === "publish-workflow") {
    if (!requireOperation(state, "MOD-025", ["manager", "approver", "businessAdmin"], "SUB-0036")) return state;
    record!.workflow.history = [`Definition version ${record!.workflow.definitionVersion} published.`, ...record!.workflow.history];
    note(state, "ok", `Workflow definition version ${record!.workflow.definitionVersion} published.`);
    return state;
  }
  if (action === "start-workflow") {
    if (!requireOperation(state, "MOD-025", ["manager", "approver", "employee"])) return state;
    if (record!.workflow.instanceStatus === "running") {
      note(state, "block", "A running instance keeps its started version. Start is refused until that instance completes.");
      return state;
    }
    record!.workflow.instanceVersion = record!.workflow.definitionVersion;
    record!.workflow.instanceStatus = "running";
    record!.workflow.stageIndex = 0;
    record!.workflow.stages = record!.workflow.stages.map((stage) => ({ ...stage, done: false, input: "" }));
    record!.workflow.history = [`Instance started on version ${record!.workflow.instanceVersion}.`, ...record!.workflow.history];
    note(state, "ok", `Instance started on version ${record!.workflow.instanceVersion}.`);
    return state;
  }
  if (action === "edit-workflow") {
    if (!requireOperation(state, "MOD-025", ["manager", "approver", "businessAdmin"])) return state;
    record!.workflow.definitionVersion += 1;
    record!.workflow.history = [`Definition changed to version ${record!.workflow.definitionVersion}. A running instance keeps version ${record!.workflow.instanceVersion ?? "none"}.`, ...record!.workflow.history];
    note(state, "ok", `Definition changed to version ${record!.workflow.definitionVersion}. A running instance keeps its started version.`);
    return state;
  }
  if (action === "advance-workflow") {
    if (!requireOperation(state, "MOD-025", ["employee", "manager", "approver"])) return state;
    if (record!.workflow.instanceStatus !== "running") {
      note(state, "block", "No running instance.");
      return state;
    }
    record!.workflow.instanceStatus = "complete";
    record!.workflow.stages = record!.workflow.stages.map((stage) => ({ ...stage, done: true }));
    record!.workflow.history = [`Instance completed on version ${record!.workflow.instanceVersion}.`, ...record!.workflow.history];
    note(state, "ok", `Instance completed on version ${record!.workflow.instanceVersion}. Current definition is version ${record!.workflow.definitionVersion}.`);
    return state;
  }
  if (action === "request-purchase") {
    if (!requireOperation(state, "MOD-041", ["buyer"], "SUB-0062")) return state;
    if (record!.stock.order === "requested" || record!.stock.order === "confirmed" || record!.stock.order === "received") {
      note(state, "block", "A live purchase is already in progress.");
      return state;
    }
    record!.stock.order = "requested";
    note(state, "ok", "Purchase request recorded. Stock is unchanged.");
    return state;
  }
  if (action === "settle-open-check") {
    if (!requireOperation(state, "MOD-018", ["manager", "server"])) return state;
    if (record!.dayClose.status !== "open") {
      note(state, "block", "A closed day cannot take another settlement.");
      return state;
    }
    const service = liveRestaurant(business!, record!);
    const order = service.orders.find((item) => item.id === payload.id);
    if (!order) {
      note(state, "block", "Settlement needs an existing check on this business.");
      return state;
    }
    if (order.id.startsWith("chk-")) {
      note(state, "block", "A live check uses the service payment path. Kitchen preparation still applies while the kitchen module is active.");
      return state;
    }
    if (order.status === "paid" || order.status === "closed") {
      note(state, "block", "This check is already settled.");
      return state;
    }
    record!.stock.settledOrderIds.push(order.id);
    note(state, "ok", `Simulated local settlement recorded for ${order.id}. No tax rule was calculated.`);
    return state;
  }
  if (action === "close-day") {
    if (!requireOperation(state, "MOD-018", ["manager", "businessAdmin", "tenantAdmin"])) return state;
    if (payload.offline === "yes") {
      note(state, "block", "Close of day is refused while the demonstration device is offline. The day stays open. HR-SRC-019.");
      return state;
    }
    if (record!.dayClose.status !== "open") {
      note(state, "block", "This business day is already closed.");
      return state;
    }
    const service = liveRestaurant(business!, record!);
    const openChecks = service.orders.filter((item) => item.status !== "paid" && item.status !== "closed");
    const settled = service.orders.filter((item) => item.status === "paid" || item.status === "closed");
    const sales = settled.reduce((sum, item) => sum + (service.menu.find((menu) => menu.name === item.item)?.price ?? 420), 0);
    if (openChecks.length && payload.override !== "yes") {
      note(state, "block", "Close of day is refused while checks remain open. RM-JRN-007.");
      return state;
    }
    if (openChecks.length && !payload.reason) {
      note(state, "block", "A demonstration override needs a reason. HRS-DEC-005 remains open and is not approved.");
      return state;
    }
    record!.dayClose = {
      status: openChecks.length ? "closed-override" : "closed",
      sales,
      excluded: openChecks.map((item) => item.id),
      overrideReason: openChecks.length ? payload.reason : "",
      actor: actor(state)?.name ?? state.role,
    };
    note(state, "ok", openChecks.length
      ? `Day closed with a demonstration override. Excluded checks stay visible: ${record!.dayClose.excluded.join(", ")}. HRS-DEC-005 remains open.`
      : `Day closed. Simulated sales ${record!.dayClose.sales} from the settled checks on this business.`);
    return state;
  }
  if (action === "create-project") {
    if (!requireOperation(state, "MOD-024", ["manager", "approver", "businessAdmin"])) return state;
    record!.projects.push({
      id: `prj-live-${record!.projects.length + 1}`,
      name: payload.name || "Harbor billing follow-up",
      status: "active",
    });
    note(state, "ok", "Project created. Tasks can be defined against it.");
    return state;
  }
  if (action === "review-task") {
    if (!requireOperation(state, "MOD-023", ["manager", "approver"])) return state;
    const task = record!.tasks.find((item) => item.status === "complete");
    if (!task) {
      note(state, "block", "Review requires a completed task.");
      return state;
    }
    task.status = "review";
    note(state, "ok", "Task submitted for review.");
    return state;
  }
  if (action === "verify-task") {
    if (!requireOperation(state, "MOD-023", ["manager", "approver"])) return state;
    const task = record!.tasks.find((item) => item.status === "review");
    if (!task) {
      note(state, "block", "Verification requires a task in review.");
      return state;
    }
    if (payload.result === "fail") {
      task.status = "assigned";
      note(state, "block", "Verification failed. The task returned to the assignee.");
      return state;
    }
    task.status = "verified";
    note(state, "ok", "Task verified.");
    return state;
  }
  if (action === "complete-project") {
    if (!requireOperation(state, "MOD-024", ["manager", "approver", "businessAdmin"])) return state;
    const project = record!.projects.find((item) => item.status === "active");
    if (!project) {
      note(state, "block", "No active project is available to complete.");
      return state;
    }
    const projectTasks = record!.tasks.filter((item) => item.projectId === project.id);
    if (!projectTasks.length || projectTasks.some((item) => item.status !== "verified")) {
      note(state, "block", "Project completion requires at least one verified task.");
      return state;
    }
    project.status = "complete";
    note(state, "ok", "Project completed after task verification.");
    return state;
  }
  if (action === "request-service") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk", "employee"], "SUB-0040")) return state;
    if (record!.maintenance.status !== "none" && record!.maintenance.status !== "closed") {
      note(state, "block", "A service request is already in progress.");
      return state;
    }
    record!.maintenance = { status: "requested", roomReleased: false, title: payload.title || "Restore room 204 after the guest stay", assignee: "" };
    note(state, "ok", "Service request recorded and waiting for triage.");
    return state;
  }
  if (action === "triage-service") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk"])) return state;
    if (record!.maintenance.status !== "requested") {
      note(state, "block", "Triage requires a submitted service request.");
      return state;
    }
    record!.maintenance.status = "triaged";
    note(state, "ok", "Service request triaged.");
    return state;
  }
  if (action === "assign-work") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk"])) return state;
    if (record!.maintenance.status !== "triaged" && record!.maintenance.status !== "requested") {
      note(state, "block", "Assignment requires a triaged request.");
      return state;
    }
    record!.maintenance.status = "assigned";
    record!.maintenance.assignee = payload.assignee || "Engineering";
    note(state, "ok", `Work order assigned to ${record!.maintenance.assignee}.`);
    return state;
  }
  if (action === "close-work") {
    if (!requireOperation(state, "MOD-027", ["manager", "approver", "frontDesk"])) return state;
    if (record!.maintenance.status !== "verified") {
      note(state, "block", "Closure requires verified work.");
      return state;
    }
    record!.maintenance.status = "closed";
    note(state, "ok", "Work order closed. Room release remains a separate housekeeping action.");
    return state;
  }
  if (action === "payroll-handoff") {
    if (!requireOperation(state, "MOD-031", ["approver", "manager"])) return state;
    if (record!.attendance.timesheet !== "approved") {
      note(state, "block", "Payroll handoff requires an approved timesheet.");
      return state;
    }
    if (record!.payroll.status === "ready") {
      note(state, "block", "A payroll handoff is already prepared for this approved timesheet.");
      return state;
    }
    record!.payroll = {
      status: "ready",
      employee: "Sohana Akter",
      hours: record!.attendance.clockIn && record!.attendance.clockOut ? `${record!.attendance.clockIn}–${record!.attendance.clockOut}` : "approved time",
      note: "Simulated handoff. No statutory payroll or tax rule is calculated.",
    };
    note(state, "ok", "Payroll handoff prepared from approved time. Statutory rules are not invented.");
    return state;
  }
  if (action === "grant-membership") {
    if (!requireAdmin(state)) return state;
    const business = currentBusiness(state);
    const person = state.people.find((item) => item.id === (payload.id || "outsider"));
    if (!business || !person) {
      note(state, "block", "Membership grant requires a business and a person.");
      return state;
    }
    if (!person.businessIds.includes(business.id)) person.businessIds.push(business.id);
    person.workspaceMembership[business.id] = "active";
    note(state, "ok", `${person.name} received explicit membership in ${business.name}. MBD-004 remains open. This grant is a demonstration assumption.`);
    return state;
  }
  if (action === "cross-business") {
    const person = state.people.find((item) => item.id === "outsider");
    const business = currentBusiness(state);
    if (person && business && person.businessIds.includes(business.id) && person.workspaceMembership[business.id] === "active") {
      note(state, "ok", "Rafi Khan can open this business because membership was granted explicitly.");
      return state;
    }
    note(state, "block", "Workspace membership failed. Rafi Khan belongs to another business and cannot open these records. Cross-business membership is not assumed. MBD-004 remains open.");
    return state;
  }
  if (action === "deactivate-attendance") {
    if (!requireAdmin(state)) return state;
    if (!business || !business.modules.includes("MOD-031")) {
      note(state, "block", "Attendance is not active on this business.");
      return state;
    }
    business.modules = business.modules.filter((id) => id !== "MOD-031");
    if (!business.inactiveModules.includes("MOD-031")) business.inactiveModules.push("MOD-031");
    note(state, "ok", "Attendance deactivated. New clocking stops. Authorized reviewers can still open the historical attendance record.");
    return state;
  }

  note(state, "block", "Unknown action.");
  return state;
}

function submodulesForOwner(submoduleId: string) {
  const map: Record<string, string> = {
    "SUB-0046": "MOD-031",
    "SUB-0047": "MOD-031",
    "SUB-0048": "MOD-032",
    "SUB-0049": "MOD-032",
    "SUB-0050": "MOD-033",
    "SUB-0032": "MOD-023",
    "SUB-0002": "MOD-002",
    "SUB-0003": "MOD-002",
    "SUB-0005": "MOD-003",
    "SUB-0008": "MOD-004",
    "SUB-0012": "MOD-006",
    "SUB-0013": "MOD-006",
    "SUB-0025": "MOD-017",
    "SUB-0026": "MOD-018",
    "SUB-0040": "MOD-027",
    "SUB-0062": "MOD-041",
    "SUB-0064": "MOD-042",
    "SUB-0084": "MOD-042",
    "SUB-0036": "MOD-025",
    "SUB-0037": "MOD-025",
  };
  return map[submoduleId];
}

function roleModule(role: Role) {
  if (role === "frontDesk") return "MOD-004";
  if (role === "housekeeper" || role === "inspector") return "MOD-006";
  if (role === "server") return "MOD-018";
  if (role === "kitchen") return "MOD-017";
  if (role === "stock") return "MOD-042";
  if (role === "buyer") return "MOD-041";
  return "";
}

export function guidedHandoff(state: SimState): { label: string; action: string; payload?: Record<string, string>; screen?: SimState["screen"]; role?: Role } | null {
  if (!state.catalogPublished) return { label: "Publish the catalog", action: "publish-catalog", screen: "platform", role: "superadmin" };
  if (!state.customer) return { label: "Register Northline Holdings", action: "register-customer", screen: "platform", role: "superadmin" };
  const admin = state.people.find((item) => item.id === "amina");
  if (!admin?.tenantMember) return { label: "Invite the administrator", action: "invite-admin", screen: "platform", role: "superadmin" };
  if (admin.account !== "active") return { label: "Accept the administrator invitation", action: "accept", payload: { id: "amina" }, screen: "customers", role: "tenantAdmin" };
  if (!state.companyProfile) return { label: "Save the company profile", action: "save-company", screen: "customers", role: "tenantAdmin" };
  if (!state.businesses.some((item) => item.type === "attendance")) {
    return { label: "Create the attendance business", action: "create-business", payload: { type: "attendance", name: "Northline Attendance Desk", location: "Dhaka desk" }, screen: "customers", role: "tenantAdmin" };
  }
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? state.businesses.find((item) => item.type === "attendance");
  if (!business) return null;
  const sohana = state.people.find((item) => item.id === "sohana");
  if (!sohana?.businessIds.includes(business.id)) return { label: "Invite Sohana Akter to this business", action: "invite-employee", payload: { id: "sohana" }, screen: "users", role: "tenantAdmin" };
  if (sohana.account !== "active") return { label: "Accept Sohana Akter's invitation", action: "accept", payload: { id: "sohana" }, screen: "users", role: "tenantAdmin" };
  if (business.workspace === "draft") return { label: "Preview the attendance template", action: "preview-template", payload: { id: "tpl-attendance" }, screen: "templates", role: "tenantAdmin" };
  if (!business.employeeRecord && business.workspace !== "active") return { label: "Add the minimum employee record", action: "master-data", payload: { field: "employee" }, screen: "builder", role: "tenantAdmin" };
  if (business.workspace !== "ready" && business.workspace !== "active") return { label: "Check readiness", action: "check-readiness", screen: "builder", role: "tenantAdmin" };
  if (business.workspace === "ready") return { label: "Activate the workspace", action: "activate-workspace", screen: "builder", role: "tenantAdmin" };
  if (!(sohana.roles[business.id] ?? []).includes("employee")) return { label: "Assign the employee role", action: "assign-role", payload: { id: "sohana", role: "employee" }, screen: "users", role: "tenantAdmin" };
  const farhan = state.people.find((item) => item.id === "farhan");
  if (!farhan?.businessIds.includes(business.id)) return { label: "Invite Farhan Islam", action: "invite-employee", payload: { id: "farhan" }, screen: "users", role: "tenantAdmin" };
  if (farhan.account !== "active") return { label: "Accept Farhan Islam's invitation", action: "accept", payload: { id: "farhan" }, screen: "users" };
  if (!(farhan.roles[business.id] ?? []).includes("approver")) return { label: "Assign the approver role", action: "assign-role", payload: { id: "farhan", role: "approver" }, screen: "users", role: "tenantAdmin" };
  const record = state.operations[business.id];
  if (!record?.attendance.clockIn) return { label: "Clock in", action: "clock-in", screen: "workspace", role: "employee" };
  if (!record.attendance.clockOut) return { label: "Clock out", action: "clock-out", screen: "workspace", role: "employee" };
  if (record.attendance.timesheet !== "approved") return { label: "Approve the timesheet", action: "approve-time", screen: "workspace", role: "approver" };
  return { label: "Open reporting and audit", action: "screen", payload: { screen: "reports" }, screen: "reports", role: "approver" };
}

export function nextStep(state: SimState) {
  if (!state.catalogPublished) return "Publish the catalog and the attendance-only template.";
  if (!state.customer) return "Register Northline Holdings and record entitlement.";
  const admin = state.people.find((item) => item.id === "amina");
  if (!admin?.tenantMember) return "Invite the tenant administrator.";
  if (admin.account !== "active") return "Accept the administrator invitation. Configuration stays unavailable until then.";
  if (!state.companyProfile) return "Save the company profile. The workspace does not need to be Active.";
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  if (!business) return "Create a business unit with a business type.";
  if (business.workspace !== "active") {
    return `Finish setup for ${business.name}. Preview a published template, select submodules, enter master data, invite required members, check readiness, then activate.`;
  }
  const record = state.operations[business.id] ?? emptyOps();
  if (business.type === "hotel") {
    if (record.hotel.reservation === "none") return "Reserve a room for the hotel stay.";
    if (record.hotel.reservation === "confirmed") return "Assign a room and check the guest in.";
    if (record.hotel.reservation === "checked-in") return "Check the guest out. Checkout does not release the room.";
    if (record.hotel.roomState === "dirty") return "Clean the room. Checkout does not release it.";
    if (record.hotel.roomState !== "ready") return "Finish cleaning or inspection, then release the room only at the ready state.";
  }
  if (business.type === "restaurant") {
    const check = record.checks.at(-1);
    if (!check || check.status !== "closed") return "Open a check, send fired items, and settle payment. A failed payment keeps the check open.";
  }
  if (business.type === "software" && !record.tasks.some((item) => item.status === "complete")) return "Create, assign, and complete a task on this software business.";
  if (business.type === "workforce" && record.leave.status === "none") return "Request and decide leave. Scheduling stays optional.";
  if (business.modules.includes("MOD-031") && record.attendance.timesheet !== "approved") return "Assign the clocking role, then complete clock-in, clock-out, and approval.";
  return "The current business cycle is complete. Open reporting and audit, or switch business.";
}

type Step = { action: string; payload?: Record<string, string> };

function run(state: SimState, steps: Step[]) {
  let next = state;
  for (const step of steps) next = apply(next, step.action, step.payload);
  return next;
}

function preparePeople(state: SimState, businessType: BusinessType, members: { id: string; role: Role }[]) {
  const steps: Step[] = [
    { action: "role", payload: { role: "superadmin" } },
    { action: "publish-catalog" },
    { action: "publish-template", payload: { id: "tpl-workforce" } },
    { action: "publish-template", payload: { id: "tpl-hotel" } },
    { action: "publish-template", payload: { id: "tpl-restaurant" } },
    { action: "publish-template", payload: { id: "tpl-software" } },
    { action: "register-customer" },
    { action: "invite-admin" },
    { action: "accept", payload: { id: "amina" } },
    { action: "role", payload: { role: "tenantAdmin" } },
    { action: "save-company" },
    { action: "create-business", payload: { type: businessType, name: nameFor(businessType), location: locationFor(businessType) } },
  ];
  let next = run(state, steps);
  const template = TEMPLATES.find((item) => item.type === businessType);
  for (const member of members) {
    next = apply(next, "invite-employee", { id: member.id });
    next = apply(next, "accept", { id: member.id });
  }
  if (template) next = apply(next, "preview-template", { id: template.id });
  if (businessType === "attendance" || businessType === "workforce" || businessType === "software") {
    next = apply(next, "master-data", { field: "employee" });
  }
  if (businessType === "hotel") {
    next = apply(next, "master-data", { field: "property" });
    next = apply(next, "master-data", { field: "rooms" });
  }
  if (businessType === "restaurant") {
    next = apply(next, "master-data", { field: "outlet" });
    next = apply(next, "master-data", { field: "menu" });
    next = apply(next, "master-data", { field: "storeroom" });
  }
  next = apply(next, "check-readiness");
  next = apply(next, "activate-workspace");
  for (const member of members) next = apply(next, "assign-role", { id: member.id, role: member.role });
  return next;
}

function nameFor(type: BusinessType) {
  if (type === "attendance") return "Northline Attendance Desk";
  if (type === "workforce") return "Northline Leave Office";
  if (type === "hotel") return "Northline Hotel";
  if (type === "restaurant") return "Northline Kitchen";
  return "Northline Software";
}

function locationFor(type: BusinessType) {
  if (type === "hotel") return "Gulshan property";
  if (type === "restaurant") return "Banani outlet";
  if (type === "software") return "Dhaka studio";
  if (type === "workforce") return "Dhaka leave office";
  return "Dhaka desk";
}

export function buildScenario(name: string): SimState {
  let state = initialState();
  state.experience = "explore";
  if (name === "attendance") {
    state = preparePeople(state, "attendance", [
      { id: "sohana", role: "employee" },
      { id: "farhan", role: "approver" },
    ]);
    state.screen = "workspace";
    state.role = "employee";
    return state;
  }
  if (name === "hotel") {
    state = preparePeople(state, "hotel", [
      { id: "laila", role: "frontDesk" },
      { id: "mina", role: "housekeeper" },
      { id: "rahim", role: "inspector" },
    ]);
    const hotel = state.businesses.find((item) => item.type === "hotel");
    if (hotel) hotel.inspectionRequired = true;
    state.screen = "workspace";
    state.role = "frontDesk";
    return state;
  }
  if (name === "restaurant") {
    state = preparePeople(state, "restaurant", [
      { id: "nadia", role: "server" },
      { id: "imran", role: "kitchen" },
      { id: "sabbir", role: "stock" },
      { id: "tania", role: "buyer" },
      { id: "farhan", role: "manager" },
    ]);
    state.screen = "workspace";
    state.role = "server";
    return state;
  }
  if (name === "software") {
    state = preparePeople(state, "software", [
      { id: "farhan", role: "manager" },
      { id: "sohana", role: "employee" },
    ]);
    state.screen = "workspace";
    state.role = "manager";
    return state;
  }
  if (name === "two-attendance") {
    state = preparePeople(state, "attendance", [
      { id: "sohana", role: "employee" },
      { id: "farhan", role: "approver" },
    ]);
    state.role = "tenantAdmin";
    state = apply(state, "create-business", { type: "attendance", name: "Northline Night Desk", location: "Uttara desk" });
    state = apply(state, "invite-employee", { id: "sohana" });
    state = apply(state, "preview-template", { id: "tpl-attendance" });
    state = apply(state, "master-data", { field: "employee" });
    state = apply(state, "check-readiness");
    state = apply(state, "activate-workspace");
    state = apply(state, "assign-role", { id: "sohana", role: "employee" });
    state.screen = "workspace";
    state.role = "employee";
    state.currentBusinessId = state.businesses[0]?.id ?? null;
    return state;
  }
  if (name === "holdings") {
    state = preparePeople(state, "hotel", [
      { id: "laila", role: "frontDesk" },
      { id: "mina", role: "housekeeper" },
      { id: "rahim", role: "inspector" },
    ]);
    state = apply(state, "invite-employee", { id: "farhan" });
    state = apply(state, "accept", { id: "farhan" });
    state = apply(state, "assign-role", { id: "farhan", role: "manager" });
    const hotel = state.businesses.find((item) => item.type === "hotel");
    if (hotel) hotel.inspectionRequired = true;
    state.role = "tenantAdmin";
    state = apply(state, "create-business", { type: "restaurant", name: "Northline Kitchen", location: "Banani outlet" });
    for (const member of [
      { id: "nadia", role: "server" },
      { id: "imran", role: "kitchen" },
      { id: "sabbir", role: "stock" },
      { id: "tania", role: "buyer" },
      { id: "farhan", role: "manager" },
    ] as const) {
      state = apply(state, "invite-employee", { id: member.id });
      state = apply(state, "accept", { id: member.id });
    }
    state = apply(state, "preview-template", { id: "tpl-restaurant" });
    state = apply(state, "master-data", { field: "outlet" });
    state = apply(state, "master-data", { field: "menu" });
    state = apply(state, "master-data", { field: "storeroom" });
    state = apply(state, "check-readiness");
    state = apply(state, "activate-workspace");
    for (const member of [
      { id: "nadia", role: "server" },
      { id: "imran", role: "kitchen" },
      { id: "sabbir", role: "stock" },
      { id: "tania", role: "buyer" },
      { id: "farhan", role: "manager" },
    ] as const) state = apply(state, "assign-role", { id: member.id, role: member.role });
    state = apply(state, "create-business", { type: "software", name: "Northline Software", location: "Dhaka studio" });
    state = apply(state, "invite-employee", { id: "farhan" });
    state = apply(state, "accept", { id: "farhan" });
    state = apply(state, "invite-employee", { id: "sohana" });
    state = apply(state, "accept", { id: "sohana" });
    state = apply(state, "preview-template", { id: "tpl-software" });
    state = apply(state, "master-data", { field: "employee" });
    state = apply(state, "check-readiness");
    state = apply(state, "activate-workspace");
    state = apply(state, "assign-role", { id: "farhan", role: "manager" });
    state = apply(state, "assign-role", { id: "sohana", role: "employee" });
    state = apply(state, "create-business", { type: "attendance", name: "Northline Attendance Desk", location: "Dhaka desk" });
    state = apply(state, "invite-employee", { id: "sohana" });
    state = apply(state, "accept", { id: "sohana" });
    state = apply(state, "invite-employee", { id: "farhan" });
    state = apply(state, "accept", { id: "farhan" });
    state = apply(state, "preview-template", { id: "tpl-attendance" });
    state = apply(state, "master-data", { field: "employee" });
    state = apply(state, "check-readiness");
    state = apply(state, "activate-workspace");
    state = apply(state, "assign-role", { id: "sohana", role: "employee" });
    state = apply(state, "assign-role", { id: "farhan", role: "approver" });
    state.currentBusinessId = hotel?.id ?? state.businesses[0]?.id ?? null;
    state.screen = "workspace";
    state.role = "tenantAdmin";
    state.experience = "explore";
    return state;
  }
  return state;
}

export function currentOps(state: SimState) {
  if (!state.currentBusinessId) return null;
  return state.operations[state.currentBusinessId] ?? emptyOps();
}
