export type Role =
  | "superadmin"
  | "tenantAdmin"
  | "businessAdmin"
  | "manager"
  | "employee"
  | "approver"
  | "frontDesk"
  | "housekeeper"
  | "inspector"
  | "server"
  | "kitchen"
  | "stock"
  | "buyer";

export type AccountStatus = "invited" | "active" | "suspended" | "deactivated";
export type WorkspaceStatus =
  | "draft"
  | "previewed"
  | "configuring"
  | "blocked"
  | "ready"
  | "active";
export type BusinessType = "attendance" | "workforce" | "hotel" | "restaurant" | "software";
export type Area = "platform" | "setup" | "builder" | "workspace" | "catalog" | "audit";

export type Person = {
  id: string;
  name: string;
  title: string;
  account: AccountStatus;
  tenantMember: boolean;
  businessIds: string[];
  workspaceMembership: Record<string, "pending" | "active">;
  roles: Record<string, Role[]>;
};

export type Business = {
  id: string;
  name: string;
  type: BusinessType | "";
  location: string;
  workspace: WorkspaceStatus;
  modules: string[];
  selected: string[];
  submodules: string[];
  templateId: string | null;
  employeeRecord: boolean;
  outlet: boolean;
  menuItem: boolean;
  property: boolean;
  roomsReady: boolean;
  storeroom: boolean;
  scheduling: boolean;
  inspectionRequired: boolean;
  arrivalPolicy: "block" | "continue";
  timesheetApproval: boolean;
};

export type Notice = { kind: "ok" | "block"; text: string };

export type SimState = {
  area: Area;
  role: Role;
  catalogPublished: boolean;
  templates: Record<string, "draft" | "published">;
  customer: null | {
    name: string;
    contact: string;
    status: "active" | "disabled";
    tenantStatus: "provisioning" | "onboarding" | "active";
  };
  entitlement: string[];
  companyProfile: string;
  legalEntity: string;
  businesses: Business[];
  currentBusinessId: string | null;
  people: Person[];
  audit: string[];
  notice: Notice | null;
  attendance: {
    clockIn: string | null;
    clockOut: string | null;
    exception: string | null;
    timesheet: "none" | "needs-review" | "approved" | "returned";
  };
  leave: {
    status: "none" | "pending" | "approved" | "declined";
    shiftDecision: "none" | "kept" | "opened" | "covered";
    replacement: string;
  };
  task: {
    status: "none" | "open" | "assigned" | "complete";
    assignee: string;
  };
  hotel: {
    reservation: "none" | "confirmed" | "checked-in" | "checked-out";
    room: string;
    roomState: "ready" | "occupied" | "dirty" | "clean" | "inspected" | "not-ready";
    arrivalBlocked: string | null;
  };
  check: {
    status: "none" | "open" | "sent" | "prepared" | "payment-failed" | "paid" | "closed";
    item: string;
  };
  stock: {
    onHand: number;
    counted: boolean;
    order: "none" | "confirmed" | "received";
  };
  maintenance: {
    status: "none" | "open" | "restricted" | "complete" | "verified";
    roomReleased: boolean;
  };
  workflow: {
    definitionVersion: number;
    instanceVersion: number | null;
    instanceStatus: "none" | "running" | "complete";
  };
  sourceOpen: boolean;
};
