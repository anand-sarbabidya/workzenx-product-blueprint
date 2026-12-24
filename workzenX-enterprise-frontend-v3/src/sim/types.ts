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
  status: "open" | "assigned" | "complete" | "review" | "verified";
  assignee: string;
  projectId: string;
};

export type ProjectLive = {
  id: string;
  name: string;
  status: "open" | "active" | "complete";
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
  order: "none" | "requested" | "confirmed" | "received";
  consumedCheckIds: string[];
  settledOrderIds: string[];
};

export type MaintenanceRecord = {
  status: "none" | "requested" | "triaged" | "open" | "assigned" | "restricted" | "complete" | "verified" | "closed";
  roomReleased: boolean;
  title: string;
  assignee: string;
};

export type DayCloseRecord = {
  status: "open" | "closed" | "closed-override";
  sales: number;
  excluded: string[];
  overrideReason: string;
  actor: string;
};

export type PayrollHandoff = {
  status: "none" | "ready";
  employee: string;
  hours: string;
  note: string;
};

export type WorkflowStage = {
  id: string;
  name: string;
  actor: Role;
  checklist: string[];
  requiredInput: string;
  input: string;
  done: boolean;
};

export type WorkflowRecord = {
  definitionVersion: number;
  instanceVersion: number | null;
  instanceStatus: "none" | "running" | "complete";
  templateId: string;
  name: string;
  stages: WorkflowStage[];
  stageIndex: number;
  history: string[];
};

export type BusinessOps = {
  attendance: AttendanceRecord;
  leave: LeaveRecord;
  tasks: TaskRecord[];
  projects: ProjectLive[];
  hotel: HotelRecord;
  checks: CheckRecord[];
  stock: StockRecord;
  maintenance: MaintenanceRecord;
  workflow: WorkflowRecord;
  dayClose: DayCloseRecord;
  payroll: PayrollHandoff;
  reservationOverlay: Record<string, ReservationStatus>;
  roomOverlay: Record<string, RoomState>;
  orderOverlay: Record<string, string>;
  taskOverlay: Record<string, string>;
};

export type ReservationStatus = "confirmed" | "arriving" | "in-house" | "departing" | "checked-out" | "cancelled";
export type RoomState = "ready" | "occupied" | "dirty" | "clean" | "inspected" | "not-ready" | "restricted";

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
