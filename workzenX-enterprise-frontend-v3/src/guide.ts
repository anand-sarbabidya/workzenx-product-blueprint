import type { Business, Role, SimState } from "./sim/types";

export type GuideStep = {
  label: string;
  detail: string;
  view: string;
  role: Role;
  action?: string;
  payload?: Record<string, string>;
};

export function guideStep(state: SimState): GuideStep {
  if (!state.catalogPublished) return { label: "Publish SaaS configuration", detail: "The Platform Superadmin publishes the catalog and the attendance template.", view: "platform", role: "superadmin", action: "publish-catalog" };
  if (!state.customer) return { label: "Register the customer", detail: "Register a customer. Northline Holdings is the sample name and can be replaced.", view: "customers", role: "superadmin" };
  const admin = state.people.find((item) => item.id === "amina");
  if (!admin?.tenantMember) return { label: "Invite the tenant administrator", detail: "Invitation does not activate the account.", view: "customers", role: "superadmin", action: "invite-admin" };
  if (admin.account !== "active") return { label: "Activate the administrator", detail: "The invited administrator must accept before company setup.", view: "people", role: "tenantAdmin", action: "accept", payload: { id: "amina" } };
  if (!state.companyProfile) return { label: "Save the company profile", detail: "Company setup is separate from tenant provisioning.", view: "organization", role: "tenantAdmin", action: "save-company" };
  if (!state.businesses.length) return { label: "Create a business", detail: "Choose a business type and a name. The product is not limited to the sample businesses.", view: "units", role: "tenantAdmin" };
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? state.businesses[0];
  const required = requiredMembers(business);
  if (business.workspace === "draft") return { label: "Select a workspace template", detail: "Preview a published template, or start from a blank configuration.", view: "builder", role: "tenantAdmin" };
  if (!business.selected.length && business.workspace !== "active") return { label: "Select management systems and modules", detail: "Choose the modules and eligible submodules for this business.", view: "builder", role: "tenantAdmin" };
  if (business.workspace !== "active") {
    const missingInvite = required.find((item) => !state.people.find((person) => person.id === item.id)?.businessIds.includes(business.id));
    if (missingInvite) return { label: `Invite ${missingInvite.name}`, detail: "Readiness needs an eligible business member before activation. Invitation does not assign a role.", view: "people", role: "tenantAdmin", action: "invite-employee", payload: { id: missingInvite.id } };
    const pending = required.find((item) => state.people.find((person) => person.id === item.id)?.account !== "active");
    if (pending) return { label: `Activate ${pending.name}`, detail: "An invited account cannot satisfy readiness or operate.", view: "people", role: "tenantAdmin", action: "accept", payload: { id: pending.id } };
  }
  if (business.workspace !== "ready" && business.workspace !== "active") return { label: "Resolve dependencies and check readiness", detail: "Mandatory dependencies, master data, and membership must be present before activation.", view: "builder", role: "tenantAdmin", action: "check-readiness" };
  if (business.workspace === "ready") return { label: "Activate the workspace", detail: "Activation follows a successful readiness check.", view: "builder", role: "tenantAdmin", action: "activate-workspace" };
  const unassigned = required.find((item) => !(state.people.find((person) => person.id === item.id)?.roles[business.id] ?? []).includes(item.role));
  if (unassigned) return { label: `Assign ${unassigned.role} to ${unassigned.name}`, detail: "Role assignment requires active membership and an active workspace.", view: "roles", role: "tenantAdmin", action: "assign-role", payload: { id: unassigned.id, role: unassigned.role } };
  const record = state.operations[business.id];
  const modules = business.modules;
  if (modules.includes("MOD-003") && record?.hotel.reservation === "none") return { label: "Start the first hotel operation", detail: "Reserve a stay. Checkout later creates housekeeping work.", view: "reservations", role: "frontDesk" };
  if (modules.includes("MOD-018") && !(record?.checks.length)) return { label: "Start the first restaurant operation", detail: "Open a check. Payment updates the check and inventory.", view: "orders", role: "server" };
  if (modules.includes("MOD-023") && !(record?.tasks.length)) return { label: "Start the first project operation", detail: "Create a task and assign it to an eligible member.", view: "tasks", role: "manager" };
  if (modules.includes("MOD-031") && !record?.attendance.clockIn) return { label: "Start the first attendance operation", detail: "Clock in on this business only.", view: "attendance", role: "employee" };
  return { label: "Review reporting and audit", detail: "The first business operation is recorded. Open activity history for this business.", view: "reports", role: state.role };
}

function moduleScope(business: Business) {
  if (business.workspace === "active") return business.modules;
  return business.selected.length ? business.selected : business.modules;
}

function requiredMembers(business: Business) {
  const modules = moduleScope(business);
  const members: { id: string; name: string; role: Role }[] = [];
  const add = (member: { id: string; name: string; role: Role }) => {
    if (!members.some((item) => item.id === member.id && item.role === member.role)) members.push(member);
  };
  if (modules.some((id) => id === "MOD-002" || id === "MOD-003" || id === "MOD-004")) add({ id: "laila", name: "Laila Hasan", role: "frontDesk" });
  if (modules.includes("MOD-006")) {
    add({ id: "mina", name: "Mina Sultana", role: "housekeeper" });
    if (business.inspectionRequired || business.selectedSubmodules.includes("SUB-0013") || business.submodules.includes("SUB-0013")) {
      add({ id: "rahim", name: "Rahim Uddin", role: "inspector" });
    }
  }
  if (modules.includes("MOD-018")) add({ id: "nadia", name: "Nadia Karim", role: "server" });
  if (modules.includes("MOD-017")) add({ id: "imran", name: "Imran Hossain", role: "kitchen" });
  if (modules.some((id) => id === "MOD-017" || id === "MOD-018" || id === "MOD-041" || id === "MOD-042")) add({ id: "farhan", name: "Farhan Islam", role: "manager" });
  if (modules.includes("MOD-023") || modules.includes("MOD-024")) {
    add({ id: "farhan", name: "Farhan Islam", role: "manager" });
    add({ id: "sohana", name: "Sohana Akter", role: "employee" });
  }
  if (modules.includes("MOD-031") || modules.includes("MOD-032") || modules.includes("MOD-033")) {
    add({ id: "sohana", name: "Sohana Akter", role: "employee" });
    add({ id: "farhan", name: "Farhan Islam", role: "approver" });
  }
  return members;
}
