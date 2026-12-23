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
  | "buyer"
  | "outsider";

export type AccountStatus = "invited" | "active" | "suspended" | "deactivated";
export type WorkspaceStatus =
  | "draft"
  | "previewed"
  | "configuring"
  | "blocked"
  | "ready"
  | "active";
export type BusinessType = "attendance" | "workforce" | "hotel" | "restaurant" | "software";
export type Screen =
  | "platform"
  | "customers"
  | "users"
  | "templates"
  | "builder"
  | "workspace"
  | "reports";
export type Experience = "guided" | "explore";
export type Coverage =
  | "interactive"
  | "documentation-only"
  | "future"
  | "research backlog"
  | "decision-blocked";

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
  inactiveModules: string[];
  selected: string[];
  submodules: string[];
  selectedSubmodules: string[];
  templateId: string | null;
  start: "template" | "blank" | null;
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

export type AttendanceRecord = {
  clockIn: string | null;
  clockOut: string | null;
  exception: string | null;
  timesheet: "none" | "needs-review" | "approved" | "returned";
};

export type LeaveRecord = {
  status: "none" | "pending" | "approved" | "declined";
  shiftDecision: "none" | "kept" | "opened" | "covered";
  replacement: string;
};

export type TaskRecord = {
  id: string;
  title: string;
  status: "open" | "assigned" | "complete";
  assignee: string;
};

export type HotelRecord = {
  reservation: "none" | "confirmed" | "checked-in" | "checked-out";
  guest: string;
  room: string;
  roomState: "ready" | "occupied" | "dirty" | "clean" | "inspected" | "not-ready";
  arrivalBlocked: string | null;
};

export type CheckRecord = {
  id: string;
  status: "open" | "sent" | "prepared" | "payment-failed" | "paid" | "closed";
  item: string;
};

export type StockRecord = {
  onHand: number;
  counted: boolean;
  order: "none" | "confirmed" | "received";
};

export type MaintenanceRecord = {
  status: "none" | "open" | "restricted" | "complete" | "verified";
  roomReleased: boolean;
};

export type WorkflowRecord = {
  definitionVersion: number;
  instanceVersion: number | null;
  instanceStatus: "none" | "running" | "complete";
};

export type BusinessOps = {
  attendance: AttendanceRecord;
  leave: LeaveRecord;
  tasks: TaskRecord[];
  hotel: HotelRecord;
  checks: CheckRecord[];
  stock: StockRecord;
  maintenance: MaintenanceRecord;
  workflow: WorkflowRecord;
};

export type AuditEntry = {
  id: string;
  businessId: string | null;
  text: string;
  kind: "ok" | "block" | "info";
};

export type Notice = { kind: "ok" | "block"; text: string };

export type SimState = {
  experience: Experience;
  screen: Screen;
  guideStage: number;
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
  businessSeq: number;
  currentBusinessId: string | null;
  people: Person[];
  operations: Record<string, BusinessOps>;
  audit: AuditEntry[];
  notice: Notice | null;
  evidenceKey: string | null;
};
