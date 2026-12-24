"use client";

import { useMemo, useState } from "react";
import {
  BedDouble,
  Bell,
  Building2,
  CalendarDays,
  ChevronLeft,
  ClipboardList,
  Clock3,
  DoorOpen,
  LayoutDashboard,
  Menu,
  PanelLeft,
  Search,
  Settings2,
  Users,
  Utensils,
  Wrench,
  type LucideIcon,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { ACTOR_FOR_ROLE, BUNDLES, CANONICAL, MANDATORY_SUBMODULES, MODULE_DEPENDENCIES, MODULES, ROLE_LABEL, TEMPLATES, moduleName, searchCatalog, submodulesFor } from "@/lib/sim/catalog";
import { businessDataset, liveSoftware, liveWorkforce, restaurantCloseView } from "@/lib/sim/connected";
import { FICTIONAL_NOTICE } from "@/lib/sim/dataset";
import { canReadBusiness, currentOps, guidedHandoff, nextStep, visibleAudit } from "@/lib/sim/engine";
import { evidenceFor } from "@/lib/sim/evidence";
import type { Business, Role, SimState } from "@/lib/sim/types";
import { Avatar, Bars, Board, DataTable, Drawer, EmptyState, FilterBar, Metric, PageHeader, StatusPill, Timeline } from "./kit";
import { useSim } from "./store";

type View =
  | "home" | "group" | "platform" | "customers" | "systems" | "entitlements" | "lifecycle" | "config"
  | "organization" | "entities" | "units" | "branches" | "people" | "membership" | "roles" | "activated" | "policies"
  | "templates" | "catalog" | "builder"
  | "overview" | "rooms" | "reservations" | "arrivals" | "departures" | "housekeeping" | "inspection" | "maintenance"
  | "tables" | "orders" | "kitchen" | "settlement" | "close" | "inventory" | "purchasing"
  | "projects" | "tasks" | "assigned" | "workload" | "workflow"
  | "directory" | "attendance" | "time" | "shifts" | "leave" | "approvals" | "exceptions"
  | "reports";

type Detail = { title: string; lines: string[]; evidence?: string; live?: boolean };
type Run = (action: string, payload?: Record<string, string>) => void;

const ROLES = Object.keys(ROLE_LABEL) as Role[];
const GUIDE = [
  { n: 1, title: "SaaS Configuration", view: "platform" as View },
  { n: 2, title: "Company Setup", view: "organization" as View },
  { n: 3, title: "User Activation", view: "people" as View },
  { n: 4, title: "Workspace Template Setup", view: "templates" as View },
  { n: 5, title: "Workspace Activation", view: "builder" as View },
  { n: 6, title: "Business Operations", view: "attendance" as View },
  { n: 7, title: "Reporting and Audit", view: "reports" as View },
];

const TITLES: Record<View, string> = {
  home: "Workspaces", group: "Holdings", platform: "Platform overview", customers: "Customers", systems: "Management systems",
  entitlements: "Entitlements", lifecycle: "Customer lifecycle", config: "Platform configuration", organization: "Company profile",
  entities: "Legal entities", units: "Business units", branches: "Locations", people: "People", membership: "Membership",
  roles: "Roles", activated: "Activated systems", policies: "Policies", templates: "Templates", catalog: "Catalog", builder: "Solution builder",
  overview: "Overview", rooms: "Room board", reservations: "Reservations", arrivals: "Arrivals", departures: "Departures",
  housekeeping: "Housekeeping", inspection: "Inspection", maintenance: "Maintenance", tables: "Tables", orders: "Orders",
  kitchen: "Kitchen", settlement: "Settlement", close: "Close of day", inventory: "Inventory", purchasing: "Purchasing", projects: "Projects", tasks: "Tasks", assigned: "Assigned work",
  workload: "Workload", workflow: "Workflows", directory: "Employees", attendance: "Attendance", time: "Time records", shifts: "Shift planner",
  leave: "Leave", approvals: "Approvals", exceptions: "Exceptions", reports: "Reports and audit",
};

export function WorkzenApp() {
  const { state, hydrated, run, load } = useSim();
  const [view, setView] = useState<View>("overview");
  const [query, setQuery] = useState("");
  const [statusFilter, setStatusFilter] = useState("all");
  const [menuOpen, setMenuOpen] = useState(false);
  const [collapsed, setCollapsed] = useState(false);
  const [notesOpen, setNotesOpen] = useState(false);
  const [demoOpen, setDemoOpen] = useState(false);
  const [detail, setDetail] = useState<Detail | null>(null);
  const [builderStep, setBuilderStep] = useState(1);
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;
  const actor = state.people.find((person) => person.id === ACTOR_FOR_ROLE[state.role]);

  if (!hydrated) {
    return <main className="flex min-h-screen items-center justify-center bg-[#f3f1eb] text-sm text-[#6d675c]">Opening workzenX…</main>;
  }

  const groups = navigationFor(state, business);
  const go = (next: View) => {
    setView(next);
    setMenuOpen(false);
    setNotesOpen(false);
    setDemoOpen(false);
    setStatusFilter("all");
  };
  const openBusiness = (id: string) => {
    const next = state.businesses.find((item) => item.id === id);
    run("business", { id });
    go(next?.type === "software" ? "tasks" : next?.type === "restaurant" || next?.type === "hotel" ? "overview" : "attendance");
  };
  const attention = attentionCount(state, business);

  return (
    <div className="min-h-screen bg-[#f3f1eb] text-[#1c2430]">
      <div className="flex min-h-screen">
        <aside className={`${menuOpen ? "flex" : "hidden"} ${collapsed ? "lg:w-[76px]" : "lg:w-[248px]"} fixed inset-y-0 left-0 z-30 w-[248px] flex-col border-r border-[#e6e1d6] bg-[#fbfaf7] lg:static lg:flex`}>
          <div className="flex items-center gap-2 px-4 py-4">
            <span className="flex size-8 items-center justify-center rounded-lg bg-[#0f5c56] text-sm font-semibold text-white">W</span>
            {collapsed ? null : <div><p className="text-sm font-semibold">workzenX</p><p className="text-[11px] text-[#6d675c]">Business operations</p></div>}
          </div>
          {collapsed ? null : (
            <div className="mx-3 mb-3 rounded-xl border border-[#e6e1d6] bg-white p-3">
              <p className="text-xs font-medium">{state.customer?.name ?? "No customer"}</p>
              <p className="text-[11px] text-[#6d675c]">{business ? `${business.name} · ${business.location}` : "No workspace selected"}</p>
              <select aria-label="Business" className="mt-2 h-8 w-full rounded-md border border-[#e6e1d6] bg-white px-2 text-sm" value={state.currentBusinessId ?? ""} onChange={(event) => openBusiness(event.target.value)}>
                <option value="">Select workspace</option>
                {state.businesses.map((item) => <option key={item.id} value={item.id}>{item.name}</option>)}
              </select>
            </div>
          )}
          <nav className="flex-1 space-y-4 overflow-auto px-2 pb-3">
            {groups.map((group) => (
              <div key={group.label}>
                {collapsed ? null : <p className="px-2 pb-1 text-[10px] tracking-[0.14em] text-[#8a8376] uppercase">{group.label}</p>}
                {group.items.map((item) => (
                  <button key={item.view} title={item.label} onClick={() => { if (state.notice) run("clear-notice"); go(item.view); }} className={`mb-0.5 flex w-full items-center gap-2 rounded-lg px-2 py-2 text-left text-sm ${view === item.view ? "bg-[#e7f2f0] font-medium text-[#0f5c56]" : "text-[#3d463c] hover:bg-[#f3f1eb]"}`}>
                    <NavIcon view={item.view} />
                    {collapsed ? null : item.label}
                  </button>
                ))}
              </div>
            ))}
          </nav>
          <div className="border-t border-[#e6e1d6] p-3">
            <div className="flex items-center gap-2">
              <Avatar name={actor?.name ?? "workzenX"} />
              {collapsed ? null : <div className="min-w-0"><p className="truncate text-sm font-medium">{actor?.name ?? "No actor"}</p><p className="truncate text-[11px] text-[#6d675c]">{ROLE_LABEL[state.role]}</p></div>}
            </div>
          </div>
        </aside>

        <div className="flex min-w-0 flex-1 flex-col">
          <header className="sticky top-0 z-20 border-b border-[#e6e1d6] bg-[#fbfaf7]/95 backdrop-blur">
            <div className="flex flex-wrap items-center gap-2 px-3 py-2.5 lg:flex-nowrap lg:px-5">
              <button className="rounded-md border border-[#e6e1d6] p-2 lg:hidden" aria-label="Open navigation" onClick={() => setMenuOpen((open) => !open)}><Menu className="size-4" /></button>
              <button className="hidden rounded-md border border-[#e6e1d6] p-2 lg:inline-flex" aria-label="Collapse sidebar" onClick={() => setCollapsed((value) => !value)}>{collapsed ? <PanelLeft className="size-4" /> : <ChevronLeft className="size-4" />}</button>
              <p className="truncate text-sm text-[#6d675c]">{state.customer?.name ?? "workzenX"} <span className="px-1">/</span> <span className="font-medium text-[#1c2430]">{TITLES[view]}</span></p>
              <label className="relative ml-auto hidden min-w-40 max-w-xs flex-1 md:block">
                <Search className="pointer-events-none absolute top-2 left-2 size-4 text-[#8a8376]" />
                <Input aria-label="Search records" className="h-8 bg-white pl-8" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search this workspace" />
              </label>
              <label className="hidden items-center gap-2 text-xs text-[#6d675c] xl:flex">
                Role
                <select aria-label="Role" className="h-8 rounded-md border border-[#e6e1d6] bg-white px-2 text-sm" value={state.role} onChange={(event) => run("role", { role: event.target.value })}>
                  {ROLES.map((role) => <option key={role} value={role}>{ROLE_LABEL[role]}</option>)}
                </select>
              </label>
              <div className="relative">
                <button className="relative rounded-md border border-[#e6e1d6] p-2" aria-label="Notifications" onClick={() => setNotesOpen((open) => !open)}>
                  <Bell className="size-4" />
                  {attention > 0 ? <span className="absolute -top-1 -right-1 rounded-full bg-[#b8612f] px-1 text-[10px] text-white">{attention}</span> : null}
                </button>
                {notesOpen ? (
                  <div className="absolute right-0 z-40 mt-2 w-80 rounded-xl border border-[#e6e1d6] bg-white p-3 shadow-lg">
                    <p className="text-xs font-medium text-[#6d675c]">Needs attention · {attention}</p>
                    <ul className="mt-2 max-h-64 space-y-2 overflow-auto text-sm">{visibleAudit(state).slice(0, 6).map((entry) => <li key={entry.id}>{entry.text}</li>)}</ul>
                  </div>
                ) : null}
              </div>
              <Button size="sm" variant={state.experience === "explore" ? "secondary" : "outline"} onClick={() => { if (state.businesses.length === 0) { load("holdings"); run("role", { role: "frontDesk" }); } else run("experience", { experience: "explore" }); go("overview"); }}>Explore software</Button>
              <Button size="sm" variant={state.experience === "guided" ? "secondary" : "outline"} onClick={() => { run("reset"); run("experience", { experience: "guided" }); setBuilderStep(1); go("platform"); }}>Guided demonstration</Button>
              <div className="relative">
                <Button size="sm" variant="outline" onClick={() => setDemoOpen((open) => !open)}>More</Button>
                {demoOpen ? (
                  <div className="absolute right-0 z-40 mt-2 w-56 rounded-xl border border-[#e6e1d6] bg-white p-2 shadow-lg">
                    <button className="block w-full rounded-md px-2 py-1.5 text-left text-sm hover:bg-[#f3f1eb]" onClick={() => { run("experience", { experience: "explore" }); go("home"); }}>Workspace library</button>
                    <button className="block w-full rounded-md px-2 py-1.5 text-left text-sm hover:bg-[#f3f1eb]" onClick={() => { load("holdings"); run("role", { role: "frontDesk" }); setView("overview"); setDemoOpen(false); }}>Reset sample workspace</button>
                  </div>
                ) : null}
              </div>
            </div>
            <div className="flex flex-wrap items-center gap-2 border-t border-[#efeae0] px-3 py-1.5 text-[11px] text-[#6d675c] lg:hidden">
              <select aria-label="Business" className="h-8 rounded-md border border-[#e6e1d6] bg-white px-2 text-sm" value={state.currentBusinessId ?? ""} onChange={(event) => openBusiness(event.target.value)}>
                {state.businesses.map((item) => <option key={item.id} value={item.id}>{item.name}</option>)}
              </select>
              <select aria-label="Role" className="h-8 rounded-md border border-[#e6e1d6] bg-white px-2 text-sm" value={state.role} onChange={(event) => run("role", { role: event.target.value })}>
                {ROLES.map((role) => <option key={role} value={role}>{ROLE_LABEL[role]}</option>)}
              </select>
            </div>
            <p className="hidden border-t border-[#efeae0] px-5 py-1 text-[11px] text-[#6d675c] md:block">{FICTIONAL_NOTICE} Role switching is a simulation control, not sign-in.</p>
          </header>

          <main className="min-w-0 flex-1 space-y-4 p-4 lg:p-6">
            {state.notice ? <div role="status" className={`rounded-xl border px-3 py-2 text-sm ${state.notice.kind === "block" ? "border-[#e7b2a8] bg-[#fdecea] text-[#7a2e22]" : "border-[#b7ddc6] bg-[#e8f6ee] text-[#145c38]"}`}>{state.notice.text}</div> : null}
            {state.experience === "guided" ? <GuideBar state={state} run={run} onNavigate={go} onStep={setBuilderStep} /> : null}
            {view === "home" ? <ExploreHome load={load} run={run} onNavigate={go} /> : null}
            {view === "group" ? <GroupOverview state={state} onOpen={openBusiness} /> : null}
            {state.role === "superadmin" && view === "platform" ? <PlatformConsole state={state} run={run} /> : null}
            {state.role === "superadmin" && view === "customers" ? <CustomerList state={state} /> : null}
            {state.role === "superadmin" && view === "systems" ? <Systems /> : null}
            {state.role === "superadmin" && view === "entitlements" ? <Entitlements state={state} /> : null}
            {state.role === "superadmin" && view === "lifecycle" ? <Lifecycle state={state} run={run} /> : null}
            {state.role === "superadmin" && view === "config" ? <PlatformConfig state={state} /> : null}
            {state.role === "superadmin" && view === "catalog" ? <Catalog query={query} setQuery={setQuery} /> : null}
            {(state.role === "superadmin" || state.role === "tenantAdmin" || state.role === "businessAdmin") && view === "templates" ? <Templates state={state} run={run} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && view === "organization" ? <Organization state={state} run={run} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && view === "entities" ? <Entities state={state} run={run} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && view === "units" ? <Units state={state} run={run} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && view === "branches" ? <Branches state={state} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && (view === "people" || view === "membership" || view === "roles") ? <People state={state} run={run} query={query} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && view === "activated" ? <Activated state={state} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && view === "policies" ? <Policies state={state} run={run} /> : null}
            {(state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") && view === "builder" ? <Builder state={state} run={run} step={builderStep} setStep={setBuilderStep} /> : null}
            {view === "reports" ? <Reports state={state} run={run} query={query} /> : null}
            {business && canReadBusiness(state, business.id) && isWorkspaceView(view) ? <Workspace state={state} business={business} view={view} run={run} query={query} statusFilter={statusFilter} setStatusFilter={setStatusFilter} onOpen={setDetail} /> : null}
            {business && !canReadBusiness(state, business.id) && isWorkspaceView(view) ? <EmptyState title="Records are not visible" body="This role does not belong to the current business. Switch role or ask a tenant administrator for membership." /> : null}
          </main>
        </div>
      </div>

      {detail ? (
        <Drawer title={detail.title} onClose={() => setDetail(null)}>
          {detail.lines.map((line) => <p key={line}>{line}</p>)}
          {detail.live && business ? <div className="space-y-2"><p className="text-xs font-medium text-[#0f5c56]">Current operating record</p>{business.type === "hotel" ? <div className="flex flex-wrap gap-2"><HotelStayActions state={state} run={run} /><HotelRoomActions state={state} run={run} />{detail.title.startsWith("MNT-") ? <HotelMaintActions state={state} run={run} /> : null}</div> : <LiveActions state={state} business={business} run={run} />}</div> : <p className="text-xs text-[#6d675c]">This fictional history record is read-only. Live actions apply to the current operating record.</p>}
          <p className="text-xs text-[#6d675c]">{FICTIONAL_NOTICE}</p>
          {detail.evidence ? <Button variant="outline" onClick={() => run("evidence", { key: detail.evidence! })}>Evidence</Button> : null}
        </Drawer>
      ) : null}
      {state.evidenceKey ? <Drawer title="Evidence" onClose={() => run("evidence", { key: "" })}><EvidenceBody evidenceKey={state.evidenceKey} /></Drawer> : null}
    </div>
  );
}

function attentionCount(state: SimState, business: Business | null) {
  if (!business) return 0;
  const data = businessDataset(state, business);
  if (data.kind === "hotel") return data.rooms.filter((room) => room.state === "dirty" || room.state === "restricted").length + data.maintenance.filter((item) => item.status !== "verified" && item.status !== "closed").length;
  if (data.kind === "restaurant") return data.orders.filter((item) => item.status === "open" || item.status === "payment-failed").length + data.inventory.filter((item) => item.onHand <= item.reorder).length;
  if (data.kind === "software") return data.tasks.filter((item) => item.status === "open").length;
  return data.attendance.filter((item) => item.status === "exception").length + data.leave.filter((item) => item.status === "pending").length;
}

function navigationFor(state: SimState, business: Business | null) {
  const groups: { label: string; items: { view: View; label: string }[] }[] = [];
  if (business?.workspace === "active" && canReadBusiness(state, business.id)) {
    const ops: { view: View; label: string }[] = [];
    if (business.type === "hotel") {
      ops.push({ view: "overview", label: "Overview" });
      if (business.modules.includes("MOD-002")) ops.push({ view: "rooms", label: "Room board" });
      if (business.modules.includes("MOD-003")) ops.push({ view: "reservations", label: "Reservations" });
      if (business.modules.includes("MOD-004")) ops.push({ view: "arrivals", label: "Arrivals" }, { view: "departures", label: "Departures" });
      if (business.modules.includes("MOD-006")) ops.push({ view: "housekeeping", label: "Housekeeping" }, { view: "inspection", label: "Inspection" });
      if (business.modules.includes("MOD-027")) ops.push({ view: "maintenance", label: "Maintenance" });
    } else if (business.type === "restaurant") {
      ops.push({ view: "overview", label: "Overview" }, { view: "tables", label: "Tables" });
      if (business.modules.includes("MOD-018")) ops.push({ view: "orders", label: "Orders" }, { view: "settlement", label: "Settlement" }, { view: "close", label: "Close of day" });
      if (business.modules.includes("MOD-017")) ops.push({ view: "kitchen", label: "Kitchen" });
      if (business.modules.includes("MOD-042")) ops.push({ view: "inventory", label: "Inventory" });
      if (business.modules.includes("MOD-041")) ops.push({ view: "purchasing", label: "Purchasing" });
    } else if (business.type === "software") {
      if (business.modules.includes("MOD-024")) ops.push({ view: "projects", label: "Projects" });
      if (business.modules.includes("MOD-023")) ops.push({ view: "tasks", label: "Tasks" }, { view: "assigned", label: "Assigned work" }, { view: "workload", label: "Workload" });
      ops.push({ view: "attendance", label: "Attendance" }, { view: "leave", label: "Leave" });
      if (business.modules.includes("MOD-025")) ops.push({ view: "workflow", label: "Workflows" });
    } else {
      ops.push({ view: "directory", label: "Employees" }, { view: "attendance", label: "Attendance" }, { view: "time", label: "Time records" }, { view: "shifts", label: "Shift planner" }, { view: "leave", label: "Leave" }, { view: "approvals", label: "Approvals" }, { view: "exceptions", label: "Exceptions" });
    }
    if (business.type !== "attendance" && business.type !== "workforce" && business.type !== "software" && business.modules.includes("MOD-031")) ops.push({ view: "attendance", label: "Attendance" }, { view: "time", label: "Time records" });
    if (business.type !== "attendance" && business.type !== "workforce" && business.type !== "software" && business.modules.includes("MOD-032")) ops.push({ view: "leave", label: "Leave" }, { view: "approvals", label: "Approvals" });
    if (business.type !== "software" && business.modules.includes("MOD-023")) ops.push({ view: "tasks", label: "Tasks" });
    if (business.type !== "attendance" && business.type !== "workforce" && business.modules.includes("MOD-033")) ops.push({ view: "shifts", label: "Shift planner" });
    groups.push({ label: business.name, items: ops });
  }
  if (state.role === "superadmin") {
    groups.push({ label: "Platform", items: [
      { view: "platform", label: "Platform overview" }, { view: "customers", label: "Customers" }, { view: "systems", label: "Management systems" },
      { view: "catalog", label: "Catalog" }, { view: "entitlements", label: "Entitlements" }, { view: "templates", label: "Templates" },
      { view: "lifecycle", label: "Lifecycle" }, { view: "config", label: "Configuration" },
    ] });
  }
  if (state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") {
    groups.push({ label: "Administration", items: [
      { view: "organization", label: "Company" }, { view: "entities", label: "Legal entities" }, { view: "units", label: "Business units" },
      { view: "branches", label: "Locations" }, { view: "people", label: "People" }, { view: "membership", label: "Membership" },
      { view: "roles", label: "Roles" }, { view: "activated", label: "Activated systems" }, { view: "policies", label: "Policies" },
      { view: "builder", label: "Solution builder" }, { view: "group", label: "All businesses" },
    ] });
  }
  groups.push({ label: "Insights", items: [{ view: "reports", label: "Reports and audit" }, { view: "home", label: "Workspace library" }] });
  return groups;
}

function isWorkspaceView(view: View) {
  return ["overview", "rooms", "reservations", "arrivals", "departures", "housekeeping", "inspection", "maintenance", "tables", "orders", "kitchen", "settlement", "close", "inventory", "purchasing", "projects", "tasks", "assigned", "workload", "workflow", "directory", "attendance", "time", "shifts", "leave", "approvals", "exceptions"].includes(view);
}

function GuideBar({ state, run, onNavigate, onStep }: { state: SimState; run: Run; onNavigate: (view: View) => void; onStep: (step: number) => void }) {
  const handoff = guidedHandoff(state);
  const stage = GUIDE[Math.min(state.guideStage, 7) - 1] ?? GUIDE[0];
  return (
    <section className="rounded-2xl border border-[#e6e1d6] bg-white px-4 py-3">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <p className="text-[11px] tracking-[0.12em] text-[#6d675c] uppercase">Guided demonstration · {stage.n} of 7</p>
          <p className="text-sm font-medium">{handoff?.label ?? "Review reporting"}</p>
          <p className="text-xs text-[#6d675c]">{nextStep(state)}</p>
        </div>
        <div className="flex flex-wrap gap-2">
          <Button data-testid="continue-handoff" onClick={() => {
            if (!handoff) return;
            if (handoff.role) run("role", { role: handoff.role });
            if (handoff.action !== "screen") run(handoff.action, handoff.payload);
            const screen = handoff.screen;
            const nextStage = screen === "reports" ? 7 : screen === "workspace" ? 6 : screen === "builder" ? 5 : screen === "templates" ? 4 : screen === "users" ? 3 : screen === "customers" ? 2 : 1;
            run("guide-stage", { stage: String(nextStage) });
            if (screen === "builder") onStep(handoff.action === "activate-workspace" || handoff.action === "check-readiness" ? 10 : 7);
            onNavigate(screen === "reports" ? "reports" : screen === "workspace" ? "attendance" : screen === "builder" ? "builder" : screen === "templates" ? "templates" : screen === "users" ? "people" : screen === "customers" ? "organization" : "platform");
          }}>{handoff?.label ?? "Open reporting and audit"}</Button>
          <Button variant="outline" onClick={() => onNavigate(stage.view)}>Open screen</Button>
        </div>
      </div>
      <ol className="mt-3 flex flex-wrap gap-1.5">
        {GUIDE.map((item) => <li key={item.n}><button className={`rounded-full px-2 py-0.5 text-xs ${item.n === stage.n ? "bg-[#0f5c56] text-white" : "bg-[#f3f1eb] text-[#4d5648]"}`} onClick={() => onNavigate(item.view)}>{item.title}</button></li>)}
      </ol>
    </section>
  );
}

function ExploreHome({ load, run, onNavigate }: { load: (name: string) => void; run: Run; onNavigate: (view: View) => void }) {
  const cards = [
    ["holdings", "Northline Holdings", "Hotel, kitchen, software, and standalone attendance"],
    ["attendance", "Standalone attendance", "Clocking and approval"],
    ["hotel", "Northline Hotel", "Rooms and stays"],
    ["restaurant", "Northline Kitchen", "Orders and stock"],
    ["software", "Northline Software", "Tasks and workflows"],
    ["two-attendance", "Two attendance businesses", "Separate records"],
  ] as const;
  return (
    <section className="space-y-4">
      <PageHeader title="Workspace library" subtitle="Open a populated fictional workspace, or start a fresh setup." actions={<Button variant="outline" onClick={() => { run("reset"); run("experience", { experience: "explore" }); onNavigate("platform"); }}>Fresh onboarding</Button>} />
      <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
        {cards.map(([id, title, text]) => (
          <button key={id} data-testid={`scenario-${id === "two-attendance" ? "two" : id}`} className="rounded-2xl border border-[#e6e1d6] bg-white p-4 text-left hover:border-[#0f5c56]" onClick={() => { load(id); run("experience", { experience: "explore" }); onNavigate(id === "holdings" || id === "hotel" ? "overview" : id === "restaurant" ? "overview" : id === "software" ? "tasks" : "attendance"); }}>
            <p className="font-semibold">{title}</p>
            <p className="mt-1 text-sm text-[#6d675c]">{text}</p>
          </button>
        ))}
      </div>
    </section>
  );
}

function GroupOverview({ state, onOpen }: { state: SimState; onOpen: (id: string) => void }) {
  return (
    <section className="space-y-4">
      <PageHeader title={state.customer?.name ?? "Customer"} subtitle={`${state.businesses.length} businesses`} />
      <div className="grid gap-3 md:grid-cols-3">
        {state.businesses.map((business) => (
          <button key={business.id} className="rounded-2xl border border-[#e6e1d6] bg-white p-4 text-left" onClick={() => onOpen(business.id)}>
            <div className="flex items-center justify-between"><p className="font-semibold">{business.name}</p><StatusPill value={business.workspace} /></div>
            <p className="mt-2 text-sm text-[#6d675c]">{business.location} · {business.type}</p>
            <p className="mt-2 text-xs text-[#4d5648]">{business.modules.map(moduleName).join(", ")}</p>
          </button>
        ))}
      </div>
    </section>
  );
}

function PlatformConsole({ state, run }: { state: SimState; run: Run }) {
  return (
    <section className="space-y-4">
      <PageHeader title="Platform overview" subtitle={`Catalog ${state.catalogPublished ? "published" : "draft"}`} actions={<><Button data-testid="publish-catalog" onClick={() => run("publish-catalog")}>Publish catalog</Button><Button variant="outline" onClick={() => run("register-customer")}>Register Northline Holdings</Button><Button variant="outline" onClick={() => run("invite-admin")}>Invite administrator</Button><Button variant="outline" onClick={() => run("evidence", { key: "saas" })}>Evidence</Button></>} />
      <div className="grid gap-3 md:grid-cols-4">
        <Metric label="Customers" value={state.customer ? "1" : "0"} />
        <Metric label="Tenant" value={state.customer?.tenantStatus ?? "none"} />
        <Metric label="Businesses" value={String(state.businesses.length)} />
        <Metric label="Entitled modules" value={String(state.entitlement.length)} />
      </div>
      <DataTable columns={[{ key: "name", label: "Organization" }, { key: "status", label: "Status" }, { key: "tenant", label: "Tenant" }, { key: "contact", label: "Contact" }]} rows={state.customer ? [{ id: "customer", name: state.customer.name, status: state.customer.status, tenant: state.customer.tenantStatus, contact: state.customer.contact, subtitle: state.customer.contact }] : []} empty="No customer organization yet" />
    </section>
  );
}

function CustomerList({ state }: { state: SimState }) {
  return <section className="space-y-4"><PageHeader title="Customer organizations" /><DataTable columns={[{ key: "name", label: "Customer" }, { key: "status", label: "Account" }, { key: "tenant", label: "Tenant" }, { key: "businesses", label: "Businesses" }]} rows={state.customer ? [{ id: "c1", name: state.customer.name, status: state.customer.status, tenant: state.customer.tenantStatus, businesses: String(state.businesses.length) }] : []} empty="No customer" /></section>;
}
function Systems() {
  return <section className="space-y-4"><PageHeader title="Management systems" /><div className="grid gap-3 md:grid-cols-2">{BUNDLES.map((bundle) => <article key={bundle.id} className="rounded-2xl border border-[#e6e1d6] bg-white p-4"><p className="font-semibold">{bundle.name}</p><p className="mt-1 text-sm text-[#6d675c]">{bundle.modules.map(moduleName).join(", ")}</p><p className="mt-2 text-xs">{bundle.note}</p></article>)}</div></section>;
}
function Entitlements({ state }: { state: SimState }) {
  return <section className="space-y-4"><PageHeader title="Commercial entitlements" /><DataTable columns={[{ key: "id", label: "Module" }, { key: "name", label: "Name" }, { key: "status", label: "Entitlement" }, { key: "coverage", label: "Coverage" }]} rows={MODULES.map((item) => ({ id: item.id, name: item.name, status: state.entitlement.includes(item.id) ? "active" : "unentitled", coverage: CANONICAL.modules.find((row) => row.id === item.id)?.coverage ?? "interactive" }))} empty="No modules" /></section>;
}
function Lifecycle({ state, run }: { state: SimState; run: Run }) {
  const admin = state.people.find((item) => item.id === "amina");
  return <section className="space-y-4"><PageHeader title="Customer lifecycle" actions={<><Button variant="outline" onClick={() => run("disable-customer")}>Disable customer</Button><Button variant="outline" onClick={() => run("restore-customer")}>Restore customer</Button><Button variant="outline" onClick={() => run("offer-draft")}>Offer draft template</Button></>} /><Timeline items={[{ label: "Catalog published", done: state.catalogPublished }, { label: "Customer registered", done: Boolean(state.customer) }, { label: "Administrator active", done: admin?.account === "active" }, { label: "Workspace active", done: state.businesses.some((item) => item.workspace === "active") }]} /></section>;
}
function PlatformConfig({ state }: { state: SimState }) {
  return <section className="space-y-4"><PageHeader title="Platform configuration" subtitle="Identity, payment, channel, and payroll services are not connected." /><div className="grid gap-3 md:grid-cols-2"><Metric label="Catalog" value={state.catalogPublished ? "Published" : "Draft"} /><Metric label="Payroll" value="Documentation only" hint="MOD-034" /><Metric label="Channels" value="Documentation only" hint="MOD-007" /><Metric label="Storage" value="Browser" hint="Local simulation state" /></div></section>;
}
function Organization({ state, run }: { state: SimState; run: Run }) {
  return <section className="space-y-4"><PageHeader title="Company profile" actions={<><Button onClick={() => run("accept", { id: "amina" })}>Accept administrator invitation</Button><Button variant="outline" onClick={() => run("save-company")}>Save company profile</Button><Button variant="outline" onClick={() => run("evidence", { key: "company" })}>Evidence</Button></>} /><div className="grid gap-3 md:grid-cols-2"><Metric label="Company" value={state.companyProfile || "Not saved"} /><Metric label="Customer" value={state.customer?.status ?? "none"} /></div></section>;
}
function Entities({ state, run }: { state: SimState; run: Run }) {
  return <section className="space-y-4"><PageHeader title="Legal entities" actions={<Button variant="outline" onClick={() => run("create-branch-as-entity")}>Create branch as legal entity</Button>} /><DataTable columns={[{ key: "name", label: "Record" }, { key: "kind", label: "Kind" }, { key: "status", label: "Status" }]} rows={[{ id: "le", name: state.legalEntity || "Not recorded", kind: "Legal entity", status: state.legalEntity ? "open" : "draft" }]} empty="No legal entity" /></section>;
}
function Units({ state, run }: { state: SimState; run: Run }) {
  const [name, setName] = useState("");
  const [type, setType] = useState("hotel");
  const [location, setLocation] = useState("");
  return (
    <section className="space-y-4">
      <PageHeader title="Business units" subtitle="Sample names are examples. A new business can use any name, type, and location." />
      <form className="grid gap-2 rounded-2xl border border-[#e6e1d6] bg-white p-4 md:grid-cols-4" onSubmit={(event) => { event.preventDefault(); run("create-business", { name, type, location }); }}>
        <Input aria-label="Business name" value={name} onChange={(event) => setName(event.target.value)} placeholder="Business name" />
        <select aria-label="Business type" className="h-9 rounded-md border border-[#e6e1d6] bg-white px-2 text-sm" value={type} onChange={(event) => setType(event.target.value)}>
          <option value="hotel">Hotel</option>
          <option value="restaurant">Restaurant</option>
          <option value="software">Software</option>
          <option value="attendance">Attendance</option>
          <option value="workforce">Leave</option>
          <option value="">Missing type</option>
        </select>
        <Input aria-label="Location" value={location} onChange={(event) => setLocation(event.target.value)} placeholder="Location" />
        <Button type="submit">Create business</Button>
      </form>
      <div className="flex flex-wrap gap-2">
        <Button variant="outline" onClick={() => run("create-business", { type: "hotel", name: "Northline Hotel", location: "Gulshan property" })}>Use hotel example</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "restaurant", name: "Northline Kitchen", location: "Banani outlet" })}>Use restaurant example</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "software", name: "Northline Software", location: "Dhaka studio" })}>Use software example</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "attendance", name: "Northline Attendance Desk", location: "Dhaka desk" })}>Use attendance example</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "", name: "Missing type" })}>Create business without type</Button>
      </div>
      <DataTable columns={[{ key: "name", label: "Business" }, { key: "id", label: "ID" }, { key: "type", label: "Type" }, { key: "location", label: "Location" }, { key: "workspace", label: "Workspace" }]} rows={state.businesses.map((item) => ({ id: item.id, name: item.name, type: item.type || "—", location: item.location, workspace: item.workspace }))} empty="No business unit" />
    </section>
  );
}
function Branches({ state }: { state: SimState }) {
  return <section className="space-y-4"><PageHeader title="Locations" subtitle="A location is not a legal entity." /><DataTable columns={[{ key: "name", label: "Location" }, { key: "business", label: "Business" }, { key: "kind", label: "Kind" }]} rows={state.businesses.map((item) => ({ id: item.id, name: item.location, business: item.name, kind: "Operating location" }))} empty="No locations" /></section>;
}
function People({ state, run, query }: { state: SimState; run: Run; query: string }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const [selected, setSelected] = useState<string | null>(null);
  const person = state.people.find((item) => item.id === selected);
  return (
    <section className="space-y-4">
      <PageHeader title="People" subtitle={business ? business.name : "Select a business"} />
      <DataTable filter={query} columns={[{ key: "name", label: "Person" }, { key: "account", label: "Account" }, { key: "membership", label: "Membership" }, { key: "roles", label: "Roles" }]} rows={state.people.filter((item) => item.id !== "nabila").map((item) => ({ id: item.id, name: item.name, subtitle: item.title, account: item.account, membership: business ? item.workspaceMembership[business.id] ?? "none" : "—", roles: business ? (item.roles[business.id] ?? []).join(", ") || "none" : "—" }))} empty="No people" onOpen={(row) => setSelected(row.id)} />
      {person ? <div className="flex flex-wrap gap-2 rounded-2xl border border-[#e6e1d6] bg-white p-3"><Button size="sm" variant="outline" onClick={() => run("invite-employee", { id: person.id })}>Invite to business</Button><Button size="sm" variant="outline" onClick={() => run("accept", { id: person.id })}>Accept invitation</Button><Button size="sm" variant="outline" onClick={() => run("assign-role", { id: person.id, role: roleFor(person.id) })}>Assign operating role</Button><Button size="sm" variant="outline" onClick={() => run("suspend", { id: person.id })}>Suspend</Button><Button size="sm" variant="outline" onClick={() => run("restore-account", { id: person.id })}>Restore account</Button></div> : null}
      <div className="flex flex-wrap gap-2"><Button size="sm" variant="outline" onClick={() => run("cross-business")}>Test Rafi Khan access</Button><Button size="sm" variant="outline" onClick={() => run("grant-membership", { id: "outsider" })}>Grant Rafi Khan membership</Button></div>
    </section>
  );
}
function roleFor(id: string) {
  if (id === "sohana") return "employee";
  if (id === "farhan") return "approver";
  if (id === "laila") return "frontDesk";
  if (id === "mina") return "housekeeper";
  if (id === "rahim") return "inspector";
  if (id === "nadia") return "server";
  if (id === "imran") return "kitchen";
  if (id === "sabbir") return "stock";
  if (id === "tania") return "buyer";
  return "employee";
}
function Activated({ state }: { state: SimState }) {
  return <section className="space-y-4"><PageHeader title="Activated systems" /><DataTable columns={[{ key: "name", label: "Business" }, { key: "modules", label: "Modules" }, { key: "workspace", label: "Workspace" }]} rows={state.businesses.map((item) => ({ id: item.id, name: item.name, modules: item.modules.join(", ") || "none", workspace: item.workspace }))} empty="No businesses" /></section>;
}
function Policies({ state, run }: { state: SimState; run: Run }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  return <section className="space-y-4"><PageHeader title="Business policies" actions={<><Button variant="outline" onClick={() => run("master-data", { field: "inspection", value: "yes" })}>Require inspection</Button><Button variant="outline" onClick={() => run("master-data", { field: "arrival", value: "continue" })}>Allow not-ready arrival</Button><Button variant="outline" onClick={() => run("master-data", { field: "arrival", value: "block" })}>Block not-ready arrival</Button></>} />{business ? <div className="grid gap-3 md:grid-cols-2"><Metric label="Inspection" value={business.inspectionRequired ? "Required" : "Off"} hint="HRS-DEC-003 remains open" /><Metric label="Arrival policy" value={business.arrivalPolicy} hint="HRS-DEC-001 remains open" /></div> : <EmptyState title="No business selected" />}</section>;
}
function Templates({ state, run }: { state: SimState; run: Run }) {
  return <section className="space-y-4"><PageHeader title="Workspace templates" subtitle="A matching template is recommended. Module choice is not limited to that recommendation." /><div className="grid gap-3 md:grid-cols-2">{TEMPLATES.map((template) => <article key={template.id} className="rounded-2xl border border-[#e6e1d6] bg-white p-4"><div className="flex items-center justify-between"><p className="font-semibold">{template.name}</p><StatusPill value={state.templates[template.id]} /></div><p className="mt-2 text-sm text-[#6d675c]">{template.modules.map(moduleName).join(", ")}</p><div className="mt-3 flex gap-2"><Button size="sm" variant="outline" onClick={() => run("publish-template", { id: template.id })}>Publish</Button><Button size="sm" onClick={() => run("preview-template", { id: template.id })}>Preview</Button></div></article>)}</div></section>;
}
function Catalog({ query, setQuery }: { query: string; setQuery: (value: string) => void }) {
  const [coverage, setCoverage] = useState("all");
  const results = useMemo(() => searchCatalog(query, coverage), [query, coverage]);
  return <section className="space-y-4"><PageHeader title="Module catalog" subtitle="59 modules, 86 submodules, 443 features" /><FilterBar><Input aria-label="Catalog search" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search ID or name" /><select aria-label="Coverage" className="h-9 rounded-md border border-[#e6e1d6] bg-white px-2 text-sm" value={coverage} onChange={(event) => setCoverage(event.target.value)}><option value="all">All classes</option><option value="interactive">Interactive</option><option value="documentation-only">Documentation-only</option><option value="future">Future</option><option value="research backlog">Research backlog</option><option value="decision-blocked">Decision-blocked</option></select></FilterBar><DataTable columns={[{ key: "id", label: "ID" }, { key: "name", label: "Name" }, { key: "coverage", label: "Coverage" }]} rows={results.modules.map((row) => ({ id: row.id, name: row.name, coverage: row.coverage }))} empty="No modules match" /><DataTable columns={[{ key: "id", label: "Submodule" }, { key: "name", label: "Name" }, { key: "coverage", label: "Coverage" }]} rows={results.submodules.map((row) => ({ id: row.id, name: row.name, coverage: row.coverage }))} empty="No submodules match" /></section>;
}
function Builder({ state, run, step, setStep }: { state: SimState; run: Run; step: number; setStep: (step: number) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const steps = ["Business", "Template", "Systems", "Modules", "Submodules", "Dependencies", "Master data", "Users", "Review", "Activation"];
  return (
    <section className="space-y-4">
      <PageHeader title="Solution builder" subtitle="Business type recommends a template. It does not block other entitled modules." />
      <ol className="grid gap-2 sm:grid-cols-2 xl:grid-cols-5">{steps.map((label, index) => <li key={label}><button className={`w-full rounded-xl border px-2 py-2 text-left text-xs ${step === index + 1 ? "border-[#0f5c56] bg-[#e7f2f0]" : "border-[#e6e1d6] bg-white"}`} onClick={() => setStep(index + 1)}>{index + 1}. {label}</button></li>)}</ol>
      {!business ? <EmptyState title="Select a business" /> : (
        <div className="rounded-2xl border border-[#e6e1d6] bg-white p-4">
          <div className="flex items-center justify-between"><p className="font-medium">{business.name}</p><StatusPill value={business.workspace} /></div>
          {step === 1 ? <p className="mt-3 text-sm">{business.id} · {business.type} · {business.location}</p> : null}
          {step === 2 ? <div className="mt-3 grid gap-2 md:grid-cols-2"><button className="rounded-xl border p-3 text-left" onClick={() => run("empty-start")}>Blank configuration</button>{TEMPLATES.map((item) => <button key={item.id} className="rounded-xl border p-3 text-left" onClick={() => run("preview-template", { id: item.id })}><span className="font-medium">{item.name}</span><span className="block text-xs text-[#6d675c]">{item.type === business.type ? "Recommended" : "Different type"}</span></button>)}</div> : null}
          {step === 3 ? <div className="mt-3 grid gap-2 md:grid-cols-2">{BUNDLES.map((bundle) => <button key={bundle.id} className="rounded-xl border p-3 text-left" onClick={() => run("apply-bundle", { modules: bundle.modules.join(",") })}>{bundle.name}</button>)}</div> : null}
          {step === 4 ? <div className="mt-3 grid gap-2 md:grid-cols-2">{MODULES.filter((item) => item.kind === "business").map((mod) => <button key={mod.id} className={`rounded-xl border px-3 py-2 text-left ${business.selected.includes(mod.id) ? "border-[#0f5c56] bg-[#e7f2f0]" : ""}`} onClick={() => run("toggle-module", { id: mod.id })}><span className="font-medium">{mod.name}</span><span className="block text-xs">{state.entitlement.includes(mod.id) ? "Entitled" : "Unentitled"} · {CANONICAL.modules.find((item) => item.id === mod.id)?.coverage}</span></button>)}</div> : null}
          {step === 5 ? <div className="mt-3 space-y-3">{business.selected.map((moduleId) => <div key={moduleId}><p className="text-sm font-medium">{moduleName(moduleId)}</p><div className="mt-2 flex flex-wrap gap-2">{submodulesFor(moduleId).map((sub) => <Button key={sub.id} size="sm" variant={business.selectedSubmodules.includes(sub.id) ? "default" : "outline"} onClick={() => run("toggle-submodule", { id: sub.id })}>{sub.name} · {(MANDATORY_SUBMODULES[moduleId] ?? []).includes(sub.id) ? "required" : "optional"} · {sub.coverage}</Button>)}</div></div>)}</div> : null}
          {step === 6 ? <ul className="mt-3 space-y-2 text-sm">{business.selected.map((moduleId) => { const needs = MODULE_DEPENDENCIES[moduleId] ?? []; const missing = needs.filter((id) => !business.selected.includes(id)); return <li key={moduleId}>{moduleName(moduleId)} · {needs.length ? (missing.length ? `missing ${missing.join(", ")}` : "dependencies resolved") : "no recorded dependency"}</li>; })}</ul> : null}
          {step === 7 ? <div className="mt-3 flex flex-wrap gap-2">{["employee", "property", "rooms", "outlet", "menu", "storeroom"].map((field) => <Button key={field} variant="outline" onClick={() => run("master-data", { field })}>Add {field}</Button>)}</div> : null}
          {step === 8 ? <DataTable columns={[{ key: "name", label: "Person" }, { key: "account", label: "Account" }, { key: "membership", label: "Membership" }]} rows={state.people.filter((person) => person.id !== "nabila").map((person) => ({ id: person.id, name: person.name, account: person.account, membership: person.workspaceMembership[business.id] ?? "none" }))} empty="No people" /> : null}
          {step === 9 ? <p className="mt-3 text-sm">Modules {business.selected.join(", ") || "none"}. Submodules {business.selectedSubmodules.join(", ") || "none"}.</p> : null}
          {step === 10 ? <div className="mt-3 flex flex-wrap gap-2"><Button variant="outline" onClick={() => run("check-readiness")}>Check readiness</Button><Button onClick={() => run("activate-workspace")}>Activate workspace</Button><Button variant="outline" onClick={() => run("add-module", { id: "MOD-032" })}>Add Leave</Button></div> : null}
        </div>
      )}
      <div className="flex gap-2"><Button variant="outline" disabled={step === 1} onClick={() => setStep(step - 1)}>Back</Button><Button disabled={step === 10} onClick={() => setStep(step + 1)}>Continue</Button></div>
    </section>
  );
}

function Workspace({ state, business, view, run, query, statusFilter, setStatusFilter, onOpen }: { state: SimState; business: Business; view: View; run: Run; query: string; statusFilter: string; setStatusFilter: (value: string) => void; onOpen: (detail: Detail) => void }) {
  if (business.workspace !== "active") return <EmptyState title="Workspace is not active" body="Operational records appear after this business is configured and activated. Draft setup does not copy another business." />;
  const data = businessDataset(state, business);
  const workforce = liveWorkforce(business, state.operations[business.id]);
  const software = liveSoftware(business, state.operations[business.id]);
  if ((view === "attendance" || view === "time") && !business.modules.includes("MOD-031")) return <EmptyState title="Attendance is not activated" body="This workspace does not include Attendance. No clock action is offered." />;
  if ((view === "leave" || view === "approvals") && !business.modules.includes("MOD-032")) return <EmptyState title="Leave is not activated" body="This workspace does not include Leave. No leave action is offered." />;
  if (view === "attendance" || view === "time" || view === "leave" || view === "approvals" || view === "exceptions" || view === "directory" || view === "shifts") {
    return <WorkforcePages view={view} data={workforce} state={state} business={business} run={run} query={query} statusFilter={statusFilter} setStatusFilter={setStatusFilter} onOpen={onOpen} />;
  }
  if ((view === "tasks" || view === "assigned" || view === "workload" || view === "workflow") && data.kind !== "software") {
    return <SoftwarePages view={view === "tasks" ? "tasks" : view} data={software} state={state} run={run} query={query} onOpen={onOpen} />;
  }
  if (data.kind === "hotel") return <HotelPages view={view} data={data} state={state} business={business} run={run} query={query} statusFilter={statusFilter} setStatusFilter={setStatusFilter} onOpen={onOpen} />;
  if (data.kind === "restaurant") return <RestaurantPages view={view} data={data} state={state} run={run} query={query} statusFilter={statusFilter} setStatusFilter={setStatusFilter} onOpen={onOpen} />;
  if (data.kind === "software") return <SoftwarePages view={view} data={data} state={state} run={run} query={query} onOpen={onOpen} />;
  return <WorkforcePages view={view} data={data} state={state} business={business} run={run} query={query} statusFilter={statusFilter} setStatusFilter={setStatusFilter} onOpen={onOpen} />;
}

function HotelPages({ view, data, state, business, run, query, statusFilter, setStatusFilter, onOpen }: { view: View; data: Extract<ReturnType<typeof businessDataset>, { kind: "hotel" }>; state: SimState; business: Business; run: Run; query: string; statusFilter: string; setStatusFilter: (value: string) => void; onOpen: (detail: Detail) => void }) {
  const ops = currentOps(state);
  const ready = data.rooms.filter((room) => room.state === "ready").length;
  const occupied = data.rooms.filter((room) => room.state === "occupied").length;
  const dirty = data.rooms.filter((room) => room.state === "dirty").length;
  const arrivals = data.reservations.filter((item) => item.status === "arriving");
  const departures = data.reservations.filter((item) => item.status === "departing");
  if (view === "overview") {
    const attention = [
      ...data.rooms.filter((room) => room.state === "dirty").slice(0, 4).map((room) => ({ id: room.id, subject: `Room ${room.number}`, detail: "Dirty", team: "Housekeeping", status: room.state })),
      ...data.maintenance.filter((item) => item.status !== "verified").map((item) => ({ id: item.id, subject: item.title, detail: `Room ${item.room}`, team: "Engineering", status: item.status })),
      ...arrivals.slice(0, 3).map((item) => ({ id: item.id, subject: item.guest, detail: `Arrival ${item.arrival}`, team: "Front desk", status: item.status })),
    ];
    return (
      <section className="space-y-4">
        <PageHeader title="Property overview" subtitle={`${business.location} · ${data.rooms.length} rooms · fictional operating day`} actions={<><HotelStayActions state={state} run={run} /><Button variant="outline" onClick={() => run("evidence", { key: "hotel" })}>Evidence</Button></>} />
        <div className="grid gap-3 md:grid-cols-4">
          <Metric label="Arrivals" value={String(arrivals.length)} hint="Marked arriving" icon={<DoorOpen className="size-4" />} />
          <Metric label="Departures" value={String(departures.length)} hint="Due to leave" icon={<CalendarDays className="size-4" />} />
          <Metric label="Rooms ready" value={String(ready)} hint={`${occupied} occupied`} icon={<BedDouble className="size-4" />} />
          <Metric label="Needs attention" value={String(dirty + data.maintenance.filter((item) => item.status !== "verified").length)} hint={`${dirty} dirty rooms`} icon={<Wrench className="size-4" />} />
        </div>
        <div className="grid gap-3 lg:grid-cols-[1.2fr_0.8fr]">
          <section className="rounded-2xl border border-[#e6e1d6] bg-white p-4">
            <div className="mb-3 flex items-center justify-between"><p className="text-sm font-semibold">Arriving reservations</p><span className="text-xs text-[#6d675c]">{arrivals.length} reservations</span></div>
            <ul className="divide-y divide-[#f0ece3]">
              {arrivals.slice(0, 6).map((item) => (
                <li key={item.id}>
                  <button className="flex w-full items-center gap-3 py-2.5 text-left" onClick={() => onOpen({ title: item.guest, lines: [item.id, `Room ${item.room}`, item.arrival, item.status], evidence: "hotel", live: item.live })}>
                    <Avatar name={item.guest} />
                    <span className="min-w-0 flex-1"><span className="block truncate text-sm font-medium">{item.guest}</span><span className="block text-xs text-[#6d675c]">{item.id} · Room {item.room} · {item.arrival}</span></span>
                    <StatusPill value={item.status} />
                  </button>
                </li>
              ))}
            </ul>
          </section>
          <section className="space-y-3">
            <Bars rows={[{ label: "Occupied", value: occupied, max: data.rooms.length }, { label: "Ready", value: ready, max: data.rooms.length }, { label: "Dirty", value: dirty, max: data.rooms.length }]} />
            <div className="rounded-2xl border border-[#e6e1d6] bg-white p-4">
              <p className="text-sm font-semibold">Current stay</p>
              <p className="mt-1 text-sm text-[#6d675c]">{ops?.hotel.guest || "No live guest"} · Room {ops?.hotel.room || "unassigned"} · {ops?.hotel.roomState}</p>
              <div className="mt-3"><Timeline items={staySteps(ops?.hotel.reservation ?? "none", ops?.hotel.room ?? "", ops?.hotel.roomState ?? "ready")} /></div>
              <p className="mt-3 text-xs text-[#6d675c]">{business.inspectionRequired ? "Inspection is required before release." : "Inspection is off."} HRS-DEC-003 remains open. Folio billing is documentation-only.</p>
            </div>
          </section>
        </div>
        <div>
          <p className="mb-2 text-sm font-semibold">Needs attention</p>
          <DataTable columns={[{ key: "subject", label: "Item" }, { key: "detail", label: "Detail" }, { key: "team", label: "Team" }, { key: "status", label: "Status" }]} rows={attention} empty="Nothing needs attention" onOpen={(row) => onOpen({ title: row.subject, lines: [row.detail, row.team, row.status], evidence: "hotel" })} />
        </div>
      </section>
    );
  }
  if (view === "rooms") {
    const rooms = data.rooms.filter((room) => (statusFilter === "all" || room.state === statusFilter) && `${room.number} ${room.type}`.toLowerCase().includes(query.toLowerCase()));
    return (
      <section className="space-y-4">
        <PageHeader title="Room board" subtitle={`${rooms.length} rooms shown`} />
        <FilterBar>{["all", "ready", "occupied", "dirty", "clean", "inspected"].map((item) => <button key={item} className={`rounded-full px-3 py-1 text-sm ${statusFilter === item ? "bg-[#0f5c56] text-white" : "bg-white ring-1 ring-[#e6e1d6]"}`} onClick={() => setStatusFilter(item)}>{item}</button>)}</FilterBar>
        <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
          {rooms.map((room) => (
            <button key={room.id} className="rounded-2xl border border-[#e6e1d6] bg-white p-4 text-left" onClick={() => onOpen({ title: `Room ${room.number}`, lines: [room.type, `Floor ${room.floor}`, `State ${room.state}`, room.number === "204" ? "Current demonstration room" : "Fictional room record"], evidence: "hotel", live: room.number === ops?.hotel.room })}>
              <div className="flex items-center justify-between"><p className="font-semibold">Room {room.number}</p><StatusPill value={room.state} /></div>
              <p className="mt-2 text-sm text-[#6d675c]">{room.type} · Floor {room.floor}</p>
              <p className="mt-2 text-xs text-[#4d5648]">{roomGuest(data.reservations, room)}</p>
            </button>
          ))}
        </div>
      </section>
    );
  }
  const list = view === "arrivals" ? arrivals : view === "departures" ? data.reservations.filter((item) => item.status === "departing" || item.status === "in-house") : data.reservations;
  if (view === "reservations" || view === "arrivals" || view === "departures") {
    const rows = list.filter((item) => statusFilter === "all" || item.status === statusFilter);
    return (
      <section className="space-y-4">
        <PageHeader title={view === "arrivals" ? "Arrivals" : view === "departures" ? "Departures" : "Reservations"} subtitle={`${rows.length} records`} actions={<HotelStayActions state={state} run={run} />} />
        <FilterBar>{["all", "arriving", "in-house", "departing", "checked-out"].map((item) => <button key={item} className={`rounded-full px-3 py-1 text-sm capitalize ${statusFilter === item ? "bg-[#0f5c56] text-white" : "bg-white ring-1 ring-[#e6e1d6]"}`} onClick={() => setStatusFilter(item)}>{item.replace("-", " ")}</button>)}</FilterBar>
        <DataTable filter={query} columns={[{ key: "guest", label: "Guest" }, { key: "id", label: "Reservation" }, { key: "room", label: "Room" }, { key: "arrival", label: "Arrival" }, { key: "departure", label: "Departure" }, { key: "status", label: "Status" }]} rows={rows.map((item) => ({ id: item.id, guest: item.guest, subtitle: item.id, room: item.room, arrival: item.arrival, departure: item.departure, status: item.status, live: item.live ? "yes" : "no" }))} empty="No reservations" onOpen={(row) => onOpen({ title: row.guest, lines: [row.id, `Room ${row.room}`, `${row.arrival} to ${row.departure}`, `Status ${row.status}`], evidence: "hotel", live: row.live === "yes" })} />
      </section>
    );
  }
  if (view === "housekeeping") return <section className="space-y-4"><PageHeader title="Housekeeping" subtitle={`${data.housekeeping.length} tasks`} actions={<HotelRoomActions state={state} run={run} />} /><Board columns={["queued", "cleaning", "inspection", "released"]} items={data.housekeeping.map((item) => ({ id: item.id, title: `Room ${item.room}`, meta: `${item.assignee} · ${item.id}`, column: item.status }))} onOpen={(id) => { const task = data.housekeeping.find((item) => item.id === id); if (task) onOpen({ title: task.id, lines: [`Room ${task.room}`, task.assignee, task.status], evidence: "hotel", live: task.id.endsWith("-LIVE") }); }} /></section>;
  if (view === "inspection") return <section className="space-y-4"><PageHeader title="Inspection queue" actions={<HotelRoomActions state={state} run={run} />} /><DataTable columns={[{ key: "id", label: "Task" }, { key: "room", label: "Room" }, { key: "assignee", label: "Assignee" }, { key: "status", label: "Status" }]} rows={data.housekeeping.filter((item) => item.status === "inspection" || item.status === "released").map((item) => ({ ...item }))} empty="No rooms waiting" /></section>;
  if (view === "maintenance") return <section className="space-y-4"><PageHeader title="Maintenance" actions={<HotelMaintActions state={state} run={run} />} /><DataTable filter={query} columns={[{ key: "id", label: "Request" }, { key: "room", label: "Room" }, { key: "work", label: "Work" }, { key: "priority", label: "Priority" }, { key: "status", label: "Status" }]} rows={data.maintenance.map((item) => ({ id: item.id, room: item.room, work: item.title, priority: item.priority, status: item.status }))} empty="No maintenance requests" onOpen={(row) => onOpen({ title: row.id, lines: [`Room ${row.room}`, row.work, row.priority, row.status], evidence: "hotel", live: row.id.endsWith("-LIVE") })} /></section>;
  return null;
}

function roomGuest(reservations: { room: string; guest: string; status: string }[], room: { number: string; state: string }) {
  const stay = reservations.find((item) => item.room === room.number && item.status !== "checked-out" && item.status !== "cancelled");
  if (!stay) return room.state === "occupied" ? "In-house stay" : "Vacant";
  if (stay.status === "arriving" || stay.status === "confirmed") return `Arriving · ${stay.guest}`;
  return stay.guest;
}

function staySteps(reservation: string, room: string, roomState: string) {
  return [
    { label: "Reservation", done: reservation !== "none", current: reservation === "none" },
    { label: "Room assignment", done: Boolean(room), current: reservation === "confirmed" && !room },
    { label: "In house", done: reservation === "checked-in" || reservation === "checked-out", current: reservation === "confirmed" && Boolean(room) },
    { label: "Checkout", done: reservation === "checked-out", current: reservation === "checked-in" },
    { label: "Room release", done: reservation === "checked-out" && roomState === "ready", current: reservation === "checked-out" && roomState !== "ready" },
  ];
}

function HotelStayActions({ state, run }: { state: SimState; run: Run }) {
  const hotel = currentOps(state)?.hotel;
  if (!hotel) return null;
  return (
    <>
      {state.role === "frontDesk" && hotel.reservation === "none" ? <Button onClick={() => run("reserve")}>Create reservation</Button> : null}
      {state.role === "frontDesk" && hotel.reservation === "confirmed" && !hotel.room ? <Button onClick={() => run("assign-room")}>Assign room 204</Button> : null}
      {state.role === "frontDesk" && hotel.reservation === "confirmed" && hotel.room ? <Button onClick={() => run("check-in")}>Check in</Button> : null}
      {state.role === "frontDesk" && hotel.reservation === "checked-in" ? <Button onClick={() => run("checkout")}>Check out</Button> : null}
    </>
  );
}

function opsMaintenanceReady(state: SimState) {
  const maintenance = currentOps(state)?.maintenance;
  return Boolean(maintenance && (maintenance.status === "verified" || maintenance.status === "closed") && !maintenance.roomReleased);
}

function HotelRoomActions({ state, run }: { state: SimState; run: Run }) {
  const hotel = currentOps(state)?.hotel;
  if (!hotel) return null;
  return (
    <>
      {state.role === "housekeeper" && hotel.roomState === "dirty" ? <Button onClick={() => run("clean-room")}>Mark room cleaned</Button> : null}
      {state.role === "inspector" ? <Button onClick={() => run("inspect-room", { result: "pass" })}>Pass inspection</Button> : null}
      {state.role === "inspector" ? <Button variant="outline" onClick={() => run("inspect-room", { result: "fail" })}>Fail inspection</Button> : null}
      {(state.role === "housekeeper" || state.role === "frontDesk" || state.role === "inspector") && (hotel.roomState === "clean" || hotel.roomState === "inspected" || ((opsMaintenanceReady(state)) && hotel.roomState === "ready")) ? <Button onClick={() => run("release-room")}>Release room</Button> : null}
    </>
  );
}

function HotelMaintActions({ state, run }: { state: SimState; run: Run }) {
  const ops = currentOps(state);
  if (!ops) return null;
  return (
    <>
      {(state.role === "frontDesk" || state.role === "manager") && ops.maintenance.status === "none" ? <Button variant="outline" onClick={() => run("request-service")}>Submit service request</Button> : null}
      {(state.role === "frontDesk" || state.role === "manager") && ops.maintenance.status === "requested" ? <Button variant="outline" onClick={() => run("triage-service")}>Triage request</Button> : null}
      {(state.role === "frontDesk" || state.role === "manager") && (ops.maintenance.status === "triaged" || ops.maintenance.status === "requested") ? <Button variant="outline" onClick={() => run("assign-work")}>Assign work order</Button> : null}
      {state.role === "frontDesk" ? <Button variant="outline" onClick={() => run("open-maintenance")}>Open room restriction</Button> : null}
      {(state.role === "frontDesk" || state.role === "manager") && (ops.maintenance.status === "restricted" || ops.maintenance.status === "assigned") ? <Button variant="outline" onClick={() => run("complete-maintenance")}>Mark work complete</Button> : null}
      {(state.role === "frontDesk" || state.role === "manager") && ops.maintenance.status === "complete" ? <Button variant="outline" onClick={() => run("verify-maintenance")}>Verify restoration</Button> : null}
      {(state.role === "frontDesk" || state.role === "manager") && ops.maintenance.status === "complete" ? <Button variant="outline" onClick={() => run("verify-maintenance", { result: "fail" })}>Fail verification</Button> : null}
      {(state.role === "frontDesk" || state.role === "manager") && ops.maintenance.status === "verified" ? <Button variant="outline" onClick={() => run("close-work")}>Close work order</Button> : null}
      {(state.role === "frontDesk" || state.role === "housekeeper" || state.role === "inspector") && opsMaintenanceReady(state) ? <Button onClick={() => run("release-room")}>Release room 204</Button> : null}
    </>
  );
}

function LiveActions({ state, business, run }: { state: SimState; business: Business; run: Run }) {
  const ops = currentOps(state);
  if (!ops) return null;
  if (business.type === "hotel") {
    return (
      <div className="flex flex-wrap gap-2">
        <HotelStayActions state={state} run={run} />
        <HotelRoomActions state={state} run={run} />
        <HotelMaintActions state={state} run={run} />
      </div>
    );
  }
  if (business.type === "restaurant") return <RestaurantToolbar state={state} run={run} check={ops.checks.at(-1)} />;
  if (business.type === "software" || business.modules.includes("MOD-023")) return <SoftwareToolbar state={state} run={run} />;
  return null;
}

function RestaurantPages({ view, data, state, run, query, statusFilter, setStatusFilter, onOpen }: { view: View; data: Extract<ReturnType<typeof businessDataset>, { kind: "restaurant" }>; state: SimState; run: Run; query: string; statusFilter: string; setStatusFilter: (value: string) => void; onOpen: (detail: Detail) => void }) {
  const ops = currentOps(state);
  const check = ops?.checks.at(-1);
  if (view === "overview") {
    const business = state.businesses.find((item) => item.id === state.currentBusinessId);
    const service = business ? restaurantCloseView(business, ops ?? undefined) : { sales: 0 };
    return <section className="space-y-4"><PageHeader title="Service overview" subtitle={`${data.tables.length} tables · ${data.orders.length} orders`} /><RestaurantToolbar state={state} run={run} check={check} /><div className="grid gap-3 md:grid-cols-4"><Metric label="Seated tables" value={String(data.tables.filter((item) => item.status === "seated").length)} hint={`${data.tables.filter((item) => item.status === "free").length} free`} /><Metric label="Open orders" value={String(data.orders.filter((item) => item.status !== "closed" && item.status !== "paid").length)} /><Metric label="Simulated sales" value={String(service.sales)} hint="Paid and closed checks" /><Metric label="Low stock" value={String(data.inventory.filter((item) => item.onHand <= item.reorder).length)} hint="At or below reorder" /></div><div className="grid gap-3 lg:grid-cols-[0.8fr_1.2fr]"><Bars rows={["sent", "prepared", "paid", "closed"].map((status) => ({ label: status, value: data.orders.filter((item) => item.status === status).length, max: data.orders.length }))} /><DataTable columns={[{ key: "id", label: "Order" }, { key: "table", label: "Table" }, { key: "dish", label: "Item" }, { key: "status", label: "Status" }]} rows={data.orders.slice(0, 6).map((item) => ({ id: item.id, table: item.table, dish: item.item, status: item.status }))} empty="No orders" onOpen={(row) => onOpen({ title: row.id, lines: [row.table, row.dish, row.status], evidence: "restaurant", live: row.id.startsWith("chk-") })} /></div></section>;
  }
  if (view === "tables") return <section className="space-y-4"><PageHeader title="Tables" subtitle={`${data.tables.length} tables`} /><div className="grid grid-cols-2 gap-3 md:grid-cols-4 xl:grid-cols-6">{data.tables.map((table) => <button key={table.id} className="rounded-2xl border border-[#e6e1d6] bg-white p-4 text-left" onClick={() => onOpen({ title: table.name, lines: [`${table.seats} seats`, table.status] })}><p className="font-semibold">{table.name}</p><div className="mt-2"><StatusPill value={table.status} /></div></button>)}</div></section>;
  if (view === "close") {
    const close = ops?.dayClose;
    const business = state.businesses.find((item) => item.id === state.currentBusinessId);
    const service = business ? restaurantCloseView(business, ops ?? undefined) : { open: [], settled: [], sales: 0 };
    return <section className="space-y-4"><PageHeader title="Close of day" subtitle="RM-JRN-007. Open checks stay visible. HRS-DEC-005 remains open." /><div className="grid gap-3 md:grid-cols-4"><Metric label="Close status" value={close?.status ?? "open"} /><Metric label="Open checks" value={String(service.open.length)} /><Metric label="Simulated sales" value={String(close?.status === "open" ? service.sales : close?.sales ?? 0)} hint="Settled checks on this business" /><Metric label="Excluded" value={String(close?.excluded.length ?? 0)} /></div><RestaurantToolbar state={state} run={run} check={check} /><DataTable columns={[{ key: "id", label: "Check" }, { key: "dish", label: "Item" }, { key: "status", label: "Status" }]} rows={service.open.map((item) => ({ id: item.id, dish: item.item, status: item.status }))} empty="No open checks" /><div className="space-y-2">{service.open.filter((item) => !item.id.startsWith("chk-")).map((item) => (state.role === "manager" || state.role === "server") ? <div key={item.id} className="flex items-center justify-between rounded-xl border border-[#e6e1d6] bg-white px-3 py-2 text-sm"><span>{item.id} · {item.item}</span><Button size="sm" variant="outline" onClick={() => run("settle-open-check", { id: item.id })}>Settle this check</Button></div> : null)}</div>{close?.overrideReason ? <p className="text-sm text-[#6d675c]">Demonstration override by {close.actor}: {close.overrideReason}. This does not approve HRS-DEC-005.</p> : null}</section>;
  }
  if (view === "orders" || view === "settlement") {
    const scoped = view === "settlement" ? data.orders.filter((item) => item.status === "open" || item.status === "prepared" || item.status === "payment-failed" || item.status === "paid" || item.status === "closed") : data.orders;
    const rows = scoped.filter((item) => statusFilter === "all" || item.status === statusFilter);
    return <section className="space-y-4"><PageHeader title={view === "settlement" ? "Settlement" : "Orders"} subtitle={`${rows.length} checks`} /><RestaurantToolbar state={state} run={run} check={check} /><FilterBar>{["all", "open", "sent", "prepared", "paid", "closed", "payment-failed"].map((item) => <button key={item} className={`rounded-full px-3 py-1 text-sm ${statusFilter === item ? "bg-[#0f5c56] text-white" : "bg-white ring-1 ring-[#e6e1d6]"}`} onClick={() => setStatusFilter(item)}>{item}</button>)}</FilterBar><DataTable filter={query} columns={[{ key: "id", label: "Order" }, { key: "table", label: "Table" }, { key: "dish", label: "Item" }, { key: "server", label: "Server" }, { key: "status", label: "Status" }]} rows={rows.map((item) => ({ id: item.id, table: item.table, dish: item.item, server: item.server, status: item.status }))} empty="No orders" onOpen={(row) => onOpen({ title: row.id, lines: [row.table, row.dish, row.status], evidence: "restaurant", live: row.id.startsWith("chk-") })} /></section>;
  }
  if (view === "kitchen") return <section className="space-y-4"><PageHeader title="Kitchen display" /><RestaurantToolbar state={state} run={run} check={check} /><Board columns={["sent", "prepared"]} items={data.orders.filter((item) => item.status === "sent" || item.status === "prepared").map((item) => ({ id: item.id, title: item.item, meta: `${item.table} · ${item.id}`, column: item.status }))} /></section>;
  if (view === "inventory") return <section className="space-y-4"><PageHeader title="Inventory" /><RestaurantToolbar state={state} run={run} check={check} /><DataTable filter={query} columns={[{ key: "name", label: "Item" }, { key: "onHand", label: "On hand" }, { key: "unit", label: "Unit" }, { key: "reorder", label: "Reorder" }]} rows={data.inventory.map((item) => ({ id: item.id, name: item.name, onHand: String(item.onHand), unit: item.unit, reorder: String(item.reorder) }))} empty="No stock" /></section>;
  if (view === "purchasing") return <section className="space-y-4"><PageHeader title="Purchasing" /><RestaurantToolbar state={state} run={run} check={check} /><DataTable filter={query} columns={[{ key: "id", label: "Order" }, { key: "supplier", label: "Supplier" }, { key: "item", label: "Item" }, { key: "qty", label: "Qty" }, { key: "status", label: "Status" }]} rows={data.purchases.map((item) => ({ id: item.id, supplier: item.supplier, item: item.item, qty: String(item.qty), status: item.status }))} empty="No purchase orders" /></section>;
  return null;
}

function RestaurantToolbar({ state, run, check }: { state: SimState; run: Run; check?: { id: string; status: string; item: string } }) {
  return (
    <div className="flex flex-wrap items-center gap-2 rounded-2xl border border-[#e6e1d6] bg-white p-3">
      <p className="mr-2 text-sm">{check ? `${check.id} · ${check.item} · ${check.status}` : "No live check"}</p>
      {state.role === "server" && (!check || check.status === "closed") ? <Button size="sm" onClick={() => run("open-check")}>Open check</Button> : null}
      {state.role === "server" && check?.status === "open" ? <Button size="sm" onClick={() => run("send-check")}>Send to kitchen</Button> : null}
      {state.role === "kitchen" && check?.status === "sent" ? <Button size="sm" onClick={() => run("prepare-item")}>Mark prepared</Button> : null}
      {state.role === "server" && check && check.status !== "closed" && check.status !== "paid" ? <Button size="sm" onClick={() => run("pay-check")}>Take payment</Button> : null}
      {state.role === "server" && check && check.status !== "closed" && check.status !== "paid" ? <Button size="sm" variant="outline" onClick={() => run("fail-payment")}>Record failed payment</Button> : null}
      {state.role === "server" && check?.status === "paid" ? <Button size="sm" onClick={() => run("close-check")}>Close check</Button> : null}
      {state.role === "stock" ? <Button size="sm" variant="outline" onClick={() => run("count-stock")}>Count stock</Button> : null}
      {state.role === "buyer" ? <Button size="sm" variant="outline" onClick={() => run("request-purchase")}>Request purchase</Button> : null}
      {state.role === "buyer" ? <Button size="sm" variant="outline" onClick={() => run("confirm-order")}>Confirm purchase</Button> : null}
      {state.role === "buyer" || state.role === "stock" ? <Button size="sm" variant="outline" onClick={() => run("receive-order")}>Receive goods</Button> : null}
      {state.role === "manager" ? <Button size="sm" onClick={() => run("close-day")}>Close day</Button> : null}
      {state.role === "manager" ? <Button size="sm" variant="outline" onClick={() => run("close-day", { override: "yes", reason: "Manager recorded unfinished checks for the demonstration" })}>Close with demonstration override</Button> : null}
      {state.role === "manager" ? <Button size="sm" variant="outline" onClick={() => run("close-day", { offline: "yes" })}>Attempt offline close</Button> : null}
      <Button size="sm" variant="outline" onClick={() => run("evidence", { key: "restaurant" })}>Evidence</Button>
    </div>
  );
}

function SoftwarePages({ view, data, state, run, query, onOpen }: { view: View; data: ReturnType<typeof liveSoftware>; state: SimState; run: Run; query: string; onOpen: (detail: Detail) => void }) {
  if (view === "projects") return <section className="space-y-4"><PageHeader title="Projects" subtitle={`${data.projects.length} projects`} actions={<SoftwareToolbar state={state} run={run} />} /><DataTable filter={query} columns={[{ key: "name", label: "Project" }, { key: "status", label: "Status" }, { key: "tasks", label: "Open tasks" }]} rows={data.projects.map((project) => ({ id: project.id, name: project.name, status: project.status, tasks: String(data.tasks.filter((task) => task.projectId === project.id && task.status !== "complete" && task.status !== "verified").length) }))} empty="No projects" /></section>;
  if (view === "tasks" || view === "overview") return <section className="space-y-4"><PageHeader title="Task board" subtitle={`${data.tasks.length} tasks`} actions={<SoftwareToolbar state={state} run={run} />} /><div className="flex flex-wrap gap-2">{data.projects.map((project) => <span key={project.id} className="rounded-full bg-white px-2 py-1 text-xs ring-1 ring-[#e6e1d6]">{project.name} · {project.status}</span>)}</div><Board columns={["open", "assigned", "complete", "review", "verified"]} items={data.tasks.filter((item) => `${item.title} ${item.assignee}`.toLowerCase().includes(query.toLowerCase())).map((item) => ({ id: item.id, title: item.title, meta: `${item.assignee || "Unassigned"} · ${item.priority}`, column: item.status }))} onOpen={(id) => { const task = data.tasks.find((item) => item.id === id); if (task) onOpen({ title: task.title, lines: [task.id, task.status, task.assignee || "Unassigned", task.projectId], evidence: "task", live: task.live }); }} /></section>;
  if (view === "assigned") return <section className="space-y-4"><PageHeader title="Assigned work" /><DataTable filter={query} columns={[{ key: "title", label: "Task" }, { key: "assignee", label: "Assignee" }, { key: "priority", label: "Priority" }, { key: "status", label: "Status" }]} rows={data.tasks.filter((item) => item.status === "assigned").map((item) => ({ id: item.id, title: item.title, assignee: item.assignee, priority: item.priority, status: item.status }))} empty="No assigned work" /></section>;
  if (view === "workload") return <section className="space-y-4"><PageHeader title="Workload" subtitle={`${data.employees.length} employees`} /><DataTable filter={query} columns={[{ key: "name", label: "Employee" }, { key: "department", label: "Department" }, { key: "load", label: "Open tasks" }]} rows={data.employees.map((employee) => ({ id: employee.id, name: employee.name, subtitle: employee.title, department: employee.department, load: String(data.tasks.filter((task) => task.assignee === employee.name && task.status !== "complete").length) }))} empty="No employees" /></section>;
  if (view === "workflow") return <section className="space-y-4"><PageHeader title="Workflow instances" subtitle={`Definition version ${data.definitionVersion}`} actions={<SoftwareToolbar state={state} run={run} />} /><DataTable columns={[{ key: "name", label: "Instance" }, { key: "version", label: "Version" }, { key: "status", label: "Status" }]} rows={data.workflows.map((item) => ({ id: item.id, name: item.name, subtitle: item.id, version: String(item.version), status: item.status }))} empty="No instances" /></section>;
  return null;
}

function SoftwareToolbar({ state, run }: { state: SimState; run: Run }) {
  const [projectName, setProjectName] = useState("Harbor billing follow-up");
  const [taskTitle, setTaskTitle] = useState("Confirm the billing owner");
  return <div className="flex flex-wrap items-center gap-2">{state.role === "manager" || state.role === "approver" ? <Input aria-label="Project name" className="h-8 w-48" value={projectName} onChange={(event) => setProjectName(event.target.value)} /> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("create-project", { name: projectName })}>Create project</Button> : null}{state.role === "manager" || state.role === "approver" ? <Input aria-label="Task title" className="h-8 w-48" value={taskTitle} onChange={(event) => setTaskTitle(event.target.value)} /> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" onClick={() => run("create-task", { title: taskTitle })}>Create task</Button> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("assign-task", { assignee: "sohana" })}>Assign to Sohana Akter</Button> : null}{state.role === "employee" ? <Button size="sm" onClick={() => run("complete-task")}>Complete assigned task</Button> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("review-task")}>Send to review</Button> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("verify-task")}>Verify task</Button> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("complete-project")}>Complete project</Button> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("publish-workflow")}>Publish workflow</Button> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("start-workflow")}>Start workflow</Button> : null}{state.role === "manager" || state.role === "approver" ? <Button size="sm" variant="outline" onClick={() => run("edit-workflow")}>Change definition</Button> : null}{state.role === "employee" || state.role === "manager" ? <Button size="sm" variant="outline" onClick={() => run("advance-workflow")}>Complete instance</Button> : null}<Button size="sm" variant="outline" onClick={() => run("evidence", { key: "task" })}>Evidence</Button></div>;
}

function WorkforcePages({ view, data, state, business, run, query, statusFilter, setStatusFilter, onOpen }: { view: View; data: ReturnType<typeof liveWorkforce>; state: SimState; business: Business; run: Run; query: string; statusFilter: string; setStatusFilter: (value: string) => void; onOpen: (detail: Detail) => void }) {
  const ops = currentOps(state);
  const nameOf = (id: string) => data.employees.find((employee) => employee.id === id)?.name ?? id;
  if (view === "directory") return <section className="space-y-4"><PageHeader title="Employees" subtitle={`${data.employees.length} people`} /><DataTable filter={query} columns={[{ key: "name", label: "Employee" }, { key: "department", label: "Department" }, { key: "title", label: "Title" }, { key: "shift", label: "Shift" }]} rows={data.employees.map((item) => ({ id: item.id, name: item.name, subtitle: item.id, department: item.department, title: item.title, shift: item.shift }))} empty="No employees" /></section>;
  if (view === "shifts") {
    const days = ["Mon", "Tue", "Wed", "Thu", "Fri"];
    return <section className="space-y-4"><PageHeader title="Shift planner" subtitle="Fictional weekday roster" /><div className="overflow-x-auto rounded-2xl border border-[#e6e1d6] bg-white"><table className="w-full min-w-[720px] text-left text-sm"><thead className="bg-[#faf8f4]"><tr><th className="px-3 py-3">Employee</th>{days.map((day) => <th key={day} className="px-3 py-3">{day}</th>)}</tr></thead><tbody>{data.employees.slice(0, 10).map((employee) => <tr key={employee.id} className="border-t border-[#f0ece3]"><td className="px-3 py-2"><span className="flex items-center gap-2"><Avatar name={employee.name} />{employee.name}</span></td>{days.map((day) => { const shift = data.shifts.find((item) => item.day === day && item.employee === employee.name); return <td key={day} className="px-3 py-2">{shift ? <span className="rounded-lg bg-[#e7f2f0] px-2 py-1 text-xs text-[#0f5c56]">{shift.window}</span> : "—"}</td>; })}</tr>)}</tbody></table></div></section>;
  }
  if (view === "leave" || view === "approvals") return <section className="space-y-4"><PageHeader title={view === "approvals" ? "Approval queue" : "Leave"} /><div className="flex flex-wrap gap-2">{state.role === "employee" ? <Button onClick={() => run("request-leave")}>Request leave</Button> : null}{state.role === "approver" ? <Button onClick={() => run("decide-leave", { decision: "approve" })}>Approve leave</Button> : null}{state.role === "approver" ? <Button variant="outline" onClick={() => run("decide-leave", { decision: "decline" })}>Decline leave</Button> : null}{state.role === "approver" ? <Button variant="outline" onClick={() => run("shift-decision", { replacement: "farhan" })}>Cover shift</Button> : null}{state.role === "approver" && ops?.attendance.timesheet === "needs-review" ? <Button onClick={() => run("approve-time")}>Approve timesheet</Button> : null}<Button variant="outline" onClick={() => run("evidence", { key: "leave" })}>Evidence</Button></div><DataTable filter={query} columns={[{ key: "employee", label: "Employee" }, { key: "dates", label: "Dates" }, { key: "status", label: "Status" }]} rows={(view === "approvals" ? data.leave.filter((item) => item.status === "pending") : data.leave).map((item) => ({ id: item.id, employee: item.employee, subtitle: item.id, dates: item.dates, status: item.status }))} empty="No leave requests" /></section>;
  if (view === "exceptions") return <section className="space-y-4"><PageHeader title="Exceptions" /><DataTable columns={[{ key: "employee", label: "Employee" }, { key: "date", label: "Date" }, { key: "status", label: "Status" }]} rows={data.attendance.filter((item) => item.status === "exception").map((item) => ({ id: item.id, employee: nameOf(item.employeeId), date: item.date, status: item.status }))} empty="No exceptions" /></section>;
  const rows = data.attendance.filter((item) => statusFilter === "all" || item.status === statusFilter);
  return (
    <section className="space-y-4">
      <PageHeader title={view === "time" ? "Time records" : "Attendance"} subtitle={`${rows.length} records`} actions={<><Button variant="outline" onClick={() => run("evidence", { key: "attendance" })}>Evidence</Button></>} />
      <div className="grid gap-3 md:grid-cols-4">
        <Metric label="Clock in" value={ops?.attendance.clockIn ?? "—"} />
        <Metric label="Clock out" value={ops?.attendance.clockOut ?? "—"} />
        <Metric label="Timesheet" value={ops?.attendance.timesheet ?? "none"} />
        <Metric label="Exceptions" value={String(data.attendance.filter((item) => item.status === "exception").length)} />
      </div>
      <div className="flex flex-wrap gap-2">
        {state.role === "employee" && business.modules.includes("MOD-031") ? <Button data-testid="clock-in" onClick={() => run("clock-in")}>Clock in</Button> : null}
        {state.role === "employee" && business.modules.includes("MOD-031") ? <Button variant="outline" onClick={() => run("clock-out")}>Clock out</Button> : null}
        {state.role === "employee" && ops?.attendance.exception ? <Button variant="outline" onClick={() => run("correct-exception")}>Correct exception</Button> : null}
        {state.role === "approver" && ops?.attendance.timesheet === "needs-review" ? <Button onClick={() => run("approve-time")}>Approve timesheet</Button> : null}
        {state.role === "approver" && ops?.attendance.timesheet === "approved" ? <Button variant="outline" onClick={() => run("payroll-handoff")}>Prepare payroll handoff</Button> : null}
        {ops?.payroll.status === "ready" ? <p className="w-full text-sm text-[#6d675c]">{ops.payroll.employee} · {ops.payroll.hours}. {ops.payroll.note}</p> : null}
      </div>
      <FilterBar>{["all", "approved", "needs-review", "exception"].map((item) => <button key={item} className={`rounded-full px-3 py-1 text-sm ${statusFilter === item ? "bg-[#0f5c56] text-white" : "bg-white ring-1 ring-[#e6e1d6]"}`} onClick={() => setStatusFilter(item)}>{item}</button>)}</FilterBar>
      <DataTable filter={query} columns={[{ key: "employee", label: "Employee" }, { key: "date", label: "Date" }, { key: "clockIn", label: "In" }, { key: "clockOut", label: "Out" }, { key: "status", label: "Status" }]} rows={rows.map((item) => ({ id: item.id, employee: nameOf(item.employeeId), subtitle: item.id, date: item.date, clockIn: item.clockIn, clockOut: item.clockOut, status: item.status }))} empty="No time records" onOpen={(row) => onOpen({ title: row.employee, lines: [row.id, row.date, `${row.clockIn}–${row.clockOut}`, row.status], evidence: "attendance", live: row.id.endsWith("-LIVE") })} />
    </section>
  );
}

function reportRecords(data: ReturnType<typeof businessDataset>) {
  if (data.kind === "hotel") return data.reservations.length;
  if (data.kind === "restaurant") return data.orders.length;
  if (data.kind === "software") return data.tasks.length;
  return data.attendance.length;
}

function reportMetricLabel(data: ReturnType<typeof businessDataset>) {
  if (data.kind === "restaurant") return "Simulated sales";
  if (data.kind === "hotel") return "Ready rooms";
  if (data.kind === "software") return "Open tasks";
  return "Exceptions";
}

function reportMetricValue(data: ReturnType<typeof businessDataset>, state: SimState, business: Business | undefined) {
  if (data.kind === "restaurant" && business) return restaurantCloseView(business, state.operations[business.id]).sales;
  if (data.kind === "hotel") return data.rooms.filter((room) => room.state === "ready").length;
  if (data.kind === "software") return data.tasks.filter((task) => task.status !== "complete" && task.status !== "verified").length;
  if (data.kind === "workforce") return data.attendance.filter((item) => item.status === "exception").length;
  return 0;
}

function Reports({ state, run, query }: { state: SimState; run: Run; query: string }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const data = business ? businessDataset(state, business) : null;
  const audit = visibleAudit(state).filter((entry) => !business || entry.businessId === business.id);
  return (
    <section className="space-y-4">
      <PageHeader title="Reports and audit" subtitle={business ? business.name : "Select a business"} actions={<Button variant="outline" onClick={() => run("evidence", { key: business?.type === "hotel" ? "hotel" : business?.type === "restaurant" ? "restaurant" : business?.type === "software" ? "task" : "attendance" })}>Evidence</Button>} />
      {data ? <div className="grid gap-3 md:grid-cols-4"><Metric label="Records" value={String(reportRecords(data))} /><Metric label={reportMetricLabel(data)} value={String(reportMetricValue(data, state, business))} /><Metric label="Audit events" value={String(audit.length)} /><Metric label="Workspace" value={business?.workspace ?? "none"} /></div> : null}
      <DataTable filter={query} columns={[{ key: "id", label: "Event" }, { key: "scope", label: "Scope" }, { key: "text", label: "Record" }]} rows={audit.map((entry) => ({ id: entry.id, scope: entry.businessId ?? "Platform", text: entry.text }))} empty="No audit events" />
    </section>
  );
}

function NavIcon({ view }: { view: View }) {
  const Icon = NAV_ICONS[view] ?? LayoutDashboard;
  return <Icon className="size-4 shrink-0" />;
}

const NAV_ICONS: Partial<Record<View, LucideIcon>> = {
  overview: LayoutDashboard,
  rooms: BedDouble,
  reservations: CalendarDays,
  arrivals: DoorOpen,
  departures: DoorOpen,
  housekeeping: ClipboardList,
  inspection: ClipboardList,
  maintenance: Wrench,
  tables: Utensils,
  orders: Utensils,
  kitchen: Utensils,
  settlement: Utensils,
  inventory: ClipboardList,
  purchasing: ClipboardList,
  close: CalendarDays,
  projects: ClipboardList,
  tasks: ClipboardList,
  assigned: ClipboardList,
  workload: Users,
  workflow: Settings2,
  directory: Users,
  attendance: Clock3,
  time: Clock3,
  shifts: CalendarDays,
  leave: CalendarDays,
  approvals: ClipboardList,
  exceptions: Bell,
  reports: ClipboardList,
  platform: LayoutDashboard,
  customers: Building2,
  organization: Building2,
  people: Users,
  builder: Settings2,
  home: LayoutDashboard,
  group: Building2,
};

function EvidenceBody({ evidenceKey }: { evidenceKey: string | null }) {
  const record = evidenceKey ? evidenceFor(evidenceKey) : null;
  if (!record) return <p>No evidence record is selected.</p>;
  return <div className="space-y-2"><p className="font-medium">{record.workflow}</p><p>{record.competitor}. {record.sourceTitle}</p>{record.sourceUrl ? <a className="underline" href={record.sourceUrl} target="_blank" rel="noreferrer">{record.sourceUrl}</a> : null}<p>{record.claim}</p><p>Modules {record.modules.join(", ") || "—"}. Submodules {record.submodules.join(", ") || "—"}. Features {record.features.join(", ") || "—"}.</p><p>{record.proposal}</p><p>Open decisions: {record.decisions.join(", ") || "None named"}.</p></div>;
}

