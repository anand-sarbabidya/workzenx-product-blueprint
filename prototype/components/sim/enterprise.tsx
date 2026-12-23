"use client";

import { useMemo, useState } from "react";
import {
  Bell,
  Building2,
  ClipboardList,
  LayoutDashboard,
  Menu,
  Search,
  Settings2,
  Users,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { BUNDLES, CANONICAL, MANDATORY_SUBMODULES, MODULE_DEPENDENCIES, MODULES, ROLE_LABEL, TEMPLATES, moduleName, searchCatalog, submodulesFor } from "@/lib/sim/catalog";
import { businessDataset } from "@/lib/sim/connected";
import { FICTIONAL_NOTICE } from "@/lib/sim/dataset";
import { canReadBusiness, currentOps, guidedHandoff, nextStep, visibleAudit } from "@/lib/sim/engine";
import { evidenceFor } from "@/lib/sim/evidence";
import type { Business, Role, SimState } from "@/lib/sim/types";
import { Bars, Board, DataTable, Drawer, EmptyState, Metric, StatusPill, Timeline } from "./kit";
import { useSim } from "./store";

type View =
  | "home" | "group" | "platform" | "customers" | "systems" | "entitlements" | "lifecycle" | "config"
  | "organization" | "entities" | "units" | "branches" | "people" | "membership" | "roles" | "activated" | "policies"
  | "templates" | "catalog" | "builder"
  | "overview" | "rooms" | "reservations" | "arrivals" | "departures" | "housekeeping" | "inspection" | "maintenance"
  | "tables" | "orders" | "kitchen" | "settlement" | "inventory" | "purchasing"
  | "tasks" | "assigned" | "workload" | "workflow"
  | "directory" | "attendance" | "time" | "shifts" | "leave" | "approvals" | "exceptions"
  | "reports";

type Detail = { title: string; lines: string[]; evidence?: string };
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

export function WorkzenApp() {
  const { state, hydrated, run, load } = useSim();
  const [view, setView] = useState<View>(state.experience === "guided" ? "platform" : "home");
  const [query, setQuery] = useState("");
  const [menuOpen, setMenuOpen] = useState(false);
  const [notesOpen, setNotesOpen] = useState(false);
  const [detail, setDetail] = useState<Detail | null>(null);
  const [builderStep, setBuilderStep] = useState(1);
  const [dismissedNotice, setDismissedNotice] = useState("");
  const [selectedPerson, setSelectedPerson] = useState<string | null>(null);
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;

  if (!hydrated) {
    return (
      <main className="flex min-h-screen items-center justify-center bg-[#f4f6f8] text-sm text-[#415066]">
        Loading the workzenX workspace…
      </main>
    );
  }

  const groups = navigationFor(state, business);
  const go = (next: View) => {
    setView(next);
    setMenuOpen(false);
    setNotesOpen(false);
  };
  const openScenario = (name: string) => {
    load(name);
    setQuery("");
    setBuilderStep(1);
    setDismissedNotice("");
    go(name === "holdings" ? "group" : name === "hotel" ? "overview" : name === "restaurant" ? "orders" : name === "software" ? "tasks" : "attendance");
  };

  return (
    <div className="min-h-screen bg-[#f3f5f7] text-[#142033]">
      <header className="sticky top-0 z-30 border-b border-[#d5dee6] bg-white">
        <div className="flex flex-wrap items-center gap-2 px-3 py-2 lg:gap-3 lg:px-4">
          <button className="rounded-md border border-[#d5dee6] p-2 lg:hidden" aria-label="Open navigation" onClick={() => setMenuOpen((open) => !open)}><Menu className="size-4" /></button>
          <div className="min-w-0">
            <p className="text-[11px] font-semibold tracking-[0.18em] text-[#0f4c5c] uppercase">workzenX</p>
            <p className="truncate text-sm font-medium">{state.customer?.name ?? "No customer organization"}</p>
          </div>
          <label className="relative ml-auto hidden min-w-48 flex-1 lg:block">
            <Search className="pointer-events-none absolute top-2 left-2 size-4 text-[#7b8b9a]" />
            <Input aria-label="Search records" className="h-8 pl-8" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search records" />
          </label>
          <label className="hidden items-center gap-2 text-xs text-[#5d6d7e] xl:flex">
            Role
            <select aria-label="Role" className="h-8 rounded-md border border-[#d5dee6] bg-white px-2 text-sm" value={state.role} onChange={(event) => run("role", { role: event.target.value })}>
              {ROLES.map((role) => <option key={role} value={role}>{ROLE_LABEL[role]}</option>)}
            </select>
          </label>
          <div className="relative">
            <button className="rounded-md border border-[#d5dee6] p-2" aria-label="Notifications" onClick={() => setNotesOpen((open) => !open)}><Bell className="size-4" /></button>
            {notesOpen ? (
              <div className="absolute right-0 z-40 mt-2 w-72 rounded-lg border border-[#d5dee6] bg-white p-3 shadow-lg sm:w-80">
                <p className="text-xs font-medium text-[#5d6d7e]">Recent activity</p>
                <ul className="mt-2 max-h-64 space-y-2 overflow-auto text-sm">
                  {visibleAudit(state).slice(0, 6).map((entry) => <li key={entry.id}>{entry.text}</li>)}
                </ul>
              </div>
            ) : null}
          </div>
          <div className="flex flex-wrap gap-2">
            <Button size="sm" variant={state.experience === "guided" ? "default" : "outline"} onClick={() => { run("experience", { experience: "guided" }); setBuilderStep(1); go("platform"); }}>Guided demonstration</Button>
            <Button size="sm" variant={state.experience === "explore" ? "default" : "outline"} onClick={() => { run("experience", { experience: "explore" }); go("home"); }}>Explore software</Button>
            <Button size="sm" variant="outline" onClick={() => { run("reset"); setView("home"); setQuery(""); setBuilderStep(1); }}>Reset</Button>
          </div>
        </div>
        <div className="flex flex-wrap items-center gap-2 border-t border-[#eef2f5] px-3 py-1.5 text-xs text-[#5d6d7e] lg:px-4">
          <label className="flex min-w-0 items-center gap-2">
            <span>Workspace</span>
            <select aria-label="Business" className="h-8 max-w-52 rounded-md border border-[#d5dee6] bg-white px-2 text-sm text-[#142033]" value={state.currentBusinessId ?? ""} onChange={(event) => { run("business", { id: event.target.value }); go(event.target.value ? "overview" : "home"); }}>
              <option value="">No business selected</option>
              {state.businesses.map((item) => <option key={item.id} value={item.id}>{item.name}</option>)}
            </select>
          </label>
          <label className="flex items-center gap-2 xl:hidden">
            <span>Role</span>
            <select aria-label="Role" className="h-8 rounded-md border border-[#d5dee6] bg-white px-2 text-sm" value={state.role} onChange={(event) => run("role", { role: event.target.value })}>
              {ROLES.map((role) => <option key={role} value={role}>{ROLE_LABEL[role]}</option>)}
            </select>
          </label>
          <span className="hidden sm:inline">· {FICTIONAL_NOTICE}</span>
          <span className="hidden md:inline">{ROLE_LABEL[state.role]} · simulation control, not sign-in</span>
        </div>
      </header>

      <div className="flex min-h-[calc(100vh-78px)]">
        <aside className={`${menuOpen ? "block" : "hidden"} w-64 shrink-0 bg-[#102433] text-[#d5e0ea] lg:block`}>
          <nav className="space-y-4 p-3">
            {groups.map((group) => (
              <div key={group.label}>
                <p className="px-2 pb-1 text-[10px] tracking-[0.14em] text-[#8aa0b3] uppercase">{group.label}</p>
                {group.items.map((item) => (
                  <button key={item.view} onClick={() => go(item.view)} className={`mb-0.5 block w-full rounded-md px-2 py-1.5 text-left text-sm ${view === item.view ? "bg-white/10 font-medium text-white" : "hover:bg-white/5"}`}>
                    {item.label}
                  </button>
                ))}
              </div>
            ))}
          </nav>
        </aside>

        <main className="min-w-0 flex-1 space-y-4 p-4">
          {state.notice && state.notice.text !== dismissedNotice ? <div role="status" className={`flex items-start justify-between gap-3 rounded-md border px-3 py-2 text-sm ${state.notice.kind === "block" ? "border-[#e7b2a8] bg-[#fdecea] text-[#7a2e22]" : "border-[#b7ddc6] bg-[#e8f6ee] text-[#145c38]"}`}><span>{state.notice.text}</span><button className="text-xs underline" onClick={() => setDismissedNotice(state.notice?.text ?? "")}>Dismiss</button></div> : null}
          {state.experience === "guided" ? <GuideBar state={state} run={run} onNavigate={go} onStep={setBuilderStep} /> : null}
          {view === "home" ? <ExploreHome onScenario={openScenario} onFresh={() => { run("reset"); run("experience", { experience: "explore" }); go("platform"); }} /> : null}
          {view === "group" ? <GroupOverview state={state} onOpen={(id, type) => { run("business", { id }); go(type === "hotel" ? "overview" : type === "restaurant" ? "orders" : type === "software" ? "tasks" : "attendance"); }} /> : null}
          {["platform", "customers", "systems", "entitlements", "lifecycle", "config", "catalog", "templates"].includes(view) && state.role !== "superadmin" ? <EmptyState title="Platform administration is closed to this role" body="Switch the simulated role to Platform Superadmin to open the platform console." /> : null}
          {state.role === "superadmin" && view === "platform" ? <PlatformConsole state={state} run={run} /> : null}
          {state.role === "superadmin" && view === "customers" ? <CustomerList state={state} /> : null}
          {state.role === "superadmin" && view === "systems" ? <Systems state={state} /> : null}
          {state.role === "superadmin" && view === "entitlements" ? <Entitlements state={state} /> : null}
          {state.role === "superadmin" && view === "lifecycle" ? <Lifecycle state={state} run={run} /> : null}
          {state.role === "superadmin" && view === "config" ? <PlatformConfig state={state} /> : null}
          {state.role === "superadmin" && view === "catalog" ? <Catalog query={query} setQuery={setQuery} /> : null}
          {state.role === "superadmin" || state.role === "tenantAdmin" || state.role === "businessAdmin" ? (
            <>
              {view === "templates" ? <Templates state={state} run={run} /> : null}
              {view === "organization" ? <Organization state={state} run={run} /> : null}
              {view === "entities" ? <Entities state={state} run={run} /> : null}
              {view === "units" ? <Units state={state} run={run} /> : null}
              {view === "branches" ? <Branches state={state} /> : null}
              {view === "people" || view === "membership" || view === "roles" ? <People state={state} run={run} query={query} mode={view} selected={selectedPerson} onSelect={setSelectedPerson} /> : null}
              {view === "activated" ? <Activated state={state} /> : null}
              {view === "policies" ? <Policies state={state} run={run} /> : null}
              {view === "builder" ? <Builder state={state} run={run} step={builderStep} setStep={setBuilderStep} /> : null}
            </>
          ) : null}
          {view === "reports" ? <Reports state={state} run={run} query={query} /> : null}
          {business && canReadBusiness(state, business.id) && isWorkspaceView(view) ? <Workspace state={state} business={business} view={view} run={run} query={query} onOpen={setDetail} /> : null}
          {business && !canReadBusiness(state, business.id) && isWorkspaceView(view) ? <EmptyState title="Records are not visible" body="Workspace membership failed. These records are not visible to the current actor." /> : null}
          {!business && isWorkspaceView(view) ? <EmptyState title="No workspace selected" body="Open a ready workspace or create a business unit." /> : null}
        </main>
      </div>

      {detail ? (
        <Drawer title={detail.title} onClose={() => setDetail(null)}>
          {detail.lines.map((line) => <p key={line}>{line}</p>)}
          <p className="text-xs text-[#5d6d7e]">{FICTIONAL_NOTICE}</p>
          {detail.evidence ? <Button variant="outline" onClick={() => run("evidence", { key: detail.evidence! })}>Open evidence</Button> : null}
        </Drawer>
      ) : null}

      {state.evidenceKey ? (
        <Drawer title="Research evidence" onClose={() => run("evidence", { key: "" })}>
          <EvidenceBody evidenceKey={state.evidenceKey} />
        </Drawer>
      ) : null}
    </div>
  );
}

function navigationFor(state: SimState, business: Business | null) {
  const groups: { label: string; items: { view: View; label: string }[] }[] = [
    { label: "Workspace", items: [{ view: "home", label: "Explore home" }, ...(state.businesses.length > 1 ? [{ view: "group" as View, label: "Holdings overview" }] : [])] },
  ];
  if (state.role === "superadmin") {
    groups.push({
      label: "Platform",
      items: [
        { view: "platform", label: "Platform overview" },
        { view: "customers", label: "Customer organizations" },
        { view: "systems", label: "Management systems" },
        { view: "catalog", label: "Module catalog" },
        { view: "entitlements", label: "Commercial entitlements" },
        { view: "templates", label: "Templates" },
        { view: "lifecycle", label: "Customer lifecycle" },
        { view: "config", label: "Platform configuration" },
      ],
    });
  }
  if (state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") {
    groups.push({
      label: "Organization",
      items: [
        { view: "organization", label: "Company profile" },
        { view: "entities", label: "Legal entities" },
        { view: "units", label: "Business units" },
        { view: "branches", label: "Branches and locations" },
        { view: "people", label: "Employee directory" },
        { view: "membership", label: "Workspace membership" },
        { view: "roles", label: "Roles and permissions" },
        { view: "activated", label: "Activated systems" },
        { view: "policies", label: "Business policies" },
        { view: "builder", label: "Solution builder" },
      ],
    });
  }
  if (business?.workspace === "active") {
    const ops: { view: View; label: string }[] = [];
    if (business.type === "hotel") {
      if (business.modules.includes("MOD-002") || business.modules.includes("MOD-004")) ops.push({ view: "overview", label: "Property overview" });
      if (business.modules.includes("MOD-002")) ops.push({ view: "rooms", label: "Room availability" });
      if (business.modules.includes("MOD-003")) ops.push({ view: "reservations", label: "Reservations" });
      if (business.modules.includes("MOD-004")) ops.push({ view: "arrivals", label: "Arrivals" }, { view: "departures", label: "Departures" });
      if (business.modules.includes("MOD-006")) ops.push({ view: "housekeeping", label: "Housekeeping" }, { view: "inspection", label: "Inspection queue" });
      if (business.modules.includes("MOD-027")) ops.push({ view: "maintenance", label: "Maintenance" });
    } else if (business.type === "restaurant") {
      ops.push({ view: "overview", label: "Service overview" }, { view: "tables", label: "Tables" });
      if (business.modules.includes("MOD-018")) ops.push({ view: "orders", label: "Order queue" }, { view: "settlement", label: "Settlement" });
      if (business.modules.includes("MOD-017")) ops.push({ view: "kitchen", label: "Kitchen display" });
      if (business.modules.includes("MOD-042")) ops.push({ view: "inventory", label: "Inventory" });
      if (business.modules.includes("MOD-041")) ops.push({ view: "purchasing", label: "Purchasing" });
    } else if (business.type === "software") {
      if (business.modules.includes("MOD-023")) ops.push({ view: "tasks", label: "Task board" }, { view: "assigned", label: "Assigned work" }, { view: "workload", label: "Workload" });
      ops.push({ view: "attendance", label: "Attendance" }, { view: "leave", label: "Leave" });
      if (business.modules.includes("MOD-025")) ops.push({ view: "workflow", label: "Workflow instances" });
    } else {
      ops.push(
        { view: "directory", label: "Employee directory" },
        { view: "attendance", label: "Attendance dashboard" },
        { view: "time", label: "Time records" },
        { view: "shifts", label: "Shift calendar" },
        { view: "leave", label: "Leave requests" },
        { view: "approvals", label: "Approval queue" },
        { view: "exceptions", label: "Exceptions" },
      );
    }
    groups.push({ label: business.name, items: ops });
  }
  groups.push({ label: "Insights", items: [{ view: "reports", label: "Reports and audit" }] });
  return groups;
}

function isWorkspaceView(view: View) {
  return ["overview", "rooms", "reservations", "arrivals", "departures", "housekeeping", "inspection", "maintenance", "tables", "orders", "kitchen", "settlement", "inventory", "purchasing", "tasks", "assigned", "workload", "workflow", "directory", "attendance", "time", "shifts", "leave", "approvals", "exceptions"].includes(view);
}

function GuideBar({ state, run, onNavigate, onStep }: { state: SimState; run: Run; onNavigate: (view: View) => void; onStep: (step: number) => void }) {
  const handoff = guidedHandoff(state);
  const stage = GUIDE[Math.min(state.guideStage, 7) - 1] ?? GUIDE[0];
  return (
    <section className="rounded-lg border border-[#d5dee6] bg-white px-4 py-3">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <p className="text-[11px] tracking-[0.12em] text-[#5d6d7e] uppercase">Guided demonstration · {stage.n} of 7 · {stage.title}</p>
          <p className="text-sm font-medium">{handoff?.label ?? "Review the completed cycle"}</p>
          <p className="text-xs text-[#5d6d7e]">{nextStep(state)}</p>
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
          <Button variant="outline" onClick={() => onNavigate(stage.view)}>Open this screen</Button>
          <Button variant="outline" onClick={() => run("evidence", { key: state.guideStage <= 2 ? "saas" : "attendance" })}>Evidence</Button>
        </div>
      </div>
      <ol className="mt-3 flex flex-wrap gap-2">
        {GUIDE.map((item) => (
          <li key={item.n}><button className={`rounded-full px-2 py-0.5 text-xs ${item.n === stage.n ? "bg-[#0f4c5c] text-white" : "bg-[#eef2f5] text-[#415066]"}`} onClick={() => { run("guide-stage", { stage: String(item.n) }); onNavigate(item.view); }}>{item.title}</button></li>
        ))}
      </ol>
    </section>
  );
}

function ExploreHome({ onScenario, onFresh }: { onScenario: (name: string) => void; onFresh: () => void }) {
  const cards = [
    ["holdings", "Northline Holdings", "Hotel, kitchen, and software under one customer"],
    ["attendance", "Standalone attendance", "Attendance desk with clocking and approval"],
    ["hotel", "Northline Hotel", "Rooms, arrivals, housekeeping, inspection"],
    ["restaurant", "Northline Kitchen", "Tables, orders, kitchen, stock, purchasing"],
    ["software", "Northline Software", "Tasks, workload, and workflow instances"],
    ["two-attendance", "Two attendance businesses", "Separate records for the same business type"],
  ] as const;
  return (
    <section className="space-y-4">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-xl font-semibold">Explore software</h1>
          <p className="text-sm text-[#5d6d7e]">Ready workspaces use the same fictional records as the guided journey.</p>
        </div>
        <Button variant="outline" onClick={onFresh}>Fresh onboarding</Button>
      </div>
      <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
        {cards.map(([id, title, text]) => (
          <button key={id} data-testid={`scenario-${id === "two-attendance" ? "two" : id}`} className="rounded-lg border border-[#d5dee6] bg-white p-4 text-left hover:border-[#0f4c5c]" onClick={() => onScenario(id)}>
            <p className="font-semibold">{title}</p>
            <p className="mt-1 text-sm text-[#5d6d7e]">{text}</p>
          </button>
        ))}
      </div>
    </section>
  );
}

function GroupOverview({ state, onOpen }: { state: SimState; onOpen: (id: string, type: string) => void }) {
  if (state.businesses.length === 0) return <EmptyState title="No businesses yet" body="Register the customer and create business units." />;
  return (
    <section className="space-y-4">
      <h1 className="text-xl font-semibold">{state.customer?.name ?? "Customer"} businesses</h1>
      <div className="grid gap-3 md:grid-cols-3">
        {state.businesses.map((business) => (
          <button key={business.id} className="rounded-lg border border-[#d5dee6] bg-white p-4 text-left" onClick={() => onOpen(business.id, business.type)}>
            <div className="flex items-center justify-between"><p className="font-semibold">{business.name}</p><StatusPill value={business.workspace} /></div>
            <p className="mt-2 text-sm text-[#5d6d7e]">{business.id} · {business.type} · {business.location}</p>
            <p className="mt-2 text-xs text-[#415066]">{business.modules.join(", ") || "No active modules"}</p>
          </button>
        ))}
      </div>
    </section>
  );
}

function PageHead({ title, icon }: { title: string; icon?: "platform" | "org" | "ops" }) {
  const Icon = icon === "org" ? Building2 : icon === "ops" ? ClipboardList : icon === "platform" ? Settings2 : LayoutDashboard;
  return <div className="flex items-center gap-2"><Icon className="size-4 text-[#0f4c5c]" /><h1 className="text-xl font-semibold">{title}</h1></div>;
}

function PlatformConsole({ state, run }: { state: SimState; run: Run }) {
  return (
    <section className="space-y-4">
      <PageHead title="Platform overview" icon="platform" />
      <div className="grid gap-3 md:grid-cols-4">
        <Metric label="Customers" value={state.customer ? "1" : "0"} />
        <Metric label="Tenant status" value={state.customer?.tenantStatus ?? "none"} />
        <Metric label="Businesses" value={String(state.businesses.length)} />
        <Metric label="Entitled modules" value={String(state.entitlement.length)} />
      </div>
      <div className="flex flex-wrap gap-2">
        <Button data-testid="publish-catalog" onClick={() => run("publish-catalog")}>Publish catalog</Button>
        <Button variant="outline" onClick={() => run("register-customer")}>Register Northline Holdings</Button>
        <Button variant="outline" onClick={() => run("invite-admin")}>Invite administrator</Button>
        <Button variant="outline" onClick={() => run("evidence", { key: "saas" })}>Evidence</Button>
      </div>
      <DataTable columns={[{ key: "name", label: "Organization" }, { key: "status", label: "Status" }, { key: "tenant", label: "Tenant" }, { key: "contact", label: "Contact" }]} rows={state.customer ? [{ id: "customer", name: state.customer.name, status: state.customer.status, tenant: state.customer.tenantStatus, contact: state.customer.contact }] : []} empty="No customer organization yet" />
    </section>
  );
}

function CustomerList({ state }: { state: SimState }) {
  return (
    <section className="space-y-4">
      <PageHead title="Customer organizations" icon="platform" />
      <DataTable columns={[{ key: "name", label: "Customer" }, { key: "status", label: "Account" }, { key: "tenant", label: "Tenant" }, { key: "businesses", label: "Businesses" }]} rows={state.customer ? [{ id: "c1", name: state.customer.name, status: state.customer.status, tenant: state.customer.tenantStatus, businesses: String(state.businesses.length) }] : []} empty="Register a customer from the platform overview" />
      <DataTable columns={[{ key: "name", label: "Business" }, { key: "id", label: "ID" }, { key: "type", label: "Type" }, { key: "workspace", label: "Workspace" }]} rows={state.businesses.map((item) => ({ id: item.id, name: item.name, type: item.type || "—", workspace: item.workspace }))} empty="No activated businesses" />
    </section>
  );
}

function Systems({ state }: { state: SimState }) {
  return (
    <section className="space-y-4">
      <PageHead title="Available management systems" icon="platform" />
      <div className="grid gap-3 md:grid-cols-2">
        {BUNDLES.map((bundle) => (
          <article key={bundle.id} className="rounded-lg border border-[#d5dee6] bg-white p-4">
            <p className="font-semibold">{bundle.name}</p>
            <p className="mt-1 text-sm text-[#5d6d7e]">{bundle.modules.map(moduleName).join(", ")}</p>
            <p className="mt-2 text-xs text-[#415066]">{bundle.note}</p>
          </article>
        ))}
      </div>
      <p className="text-xs text-[#5d6d7e]">Catalog publication: {state.catalogPublished ? "published" : "draft"}.</p>
    </section>
  );
}

function Entitlements({ state }: { state: SimState }) {
  return (
    <section className="space-y-4">
      <PageHead title="Commercial entitlements" icon="platform" />
      <DataTable columns={[{ key: "id", label: "Module" }, { key: "name", label: "Name" }, { key: "status", label: "Entitlement" }, { key: "coverage", label: "Coverage" }]} rows={MODULES.map((item) => ({ id: item.id, name: item.name, status: state.entitlement.includes(item.id) ? "active" : item.entitled ? "pending" : "blocked", coverage: CANONICAL.modules.find((row) => row.id === item.id)?.coverage ?? "interactive" }))} empty="No modules" />
    </section>
  );
}

function Lifecycle({ state, run }: { state: SimState; run: Run }) {
  const admin = state.people.find((item) => item.id === "amina");
  return (
    <section className="space-y-4">
      <PageHead title="Customer lifecycle" icon="platform" />
      <Timeline items={[
        { label: "Catalog published", done: state.catalogPublished, current: !state.catalogPublished },
        { label: "Customer registered", done: Boolean(state.customer), current: state.catalogPublished && !state.customer },
        { label: "Administrator invited", done: Boolean(admin?.tenantMember), current: Boolean(state.customer) && !admin?.tenantMember },
        { label: "Administrator active", done: admin?.account === "active", current: Boolean(admin?.tenantMember) && admin?.account !== "active" },
        { label: "Tenant active for operations", done: state.businesses.some((item) => item.workspace === "active"), current: admin?.account === "active" && !state.businesses.some((item) => item.workspace === "active") },
      ]} />
      <div className="flex flex-wrap gap-2">
        <Button variant="outline" onClick={() => run("disable-customer")}>Disable customer</Button>
        <Button variant="outline" onClick={() => run("restore-customer")}>Restore customer</Button>
        <Button variant="outline" onClick={() => run("offer-draft")}>Offer draft template</Button>
      </div>
    </section>
  );
}

function PlatformConfig({ state }: { state: SimState }) {
  return (
    <section className="space-y-4">
      <PageHead title="Platform configuration" icon="platform" />
      <div className="grid gap-3 md:grid-cols-2">
        <Metric label="Identity" value="Simulated" hint="No live sign-in service" />
        <Metric label="Payments" value="Simulated" hint="No live payment processor" />
        <Metric label="Channels" value="Documentation only" hint="MOD-007 is not entitled" />
        <Metric label="Payroll" value="Documentation only" hint="MOD-034 is not entitled" />
      </div>
      <p className="text-sm text-[#5d6d7e]">Catalog {state.catalogPublished ? "published" : "unpublished"}. Local simulation state is stored in the browser.</p>
    </section>
  );
}

function Organization({ state, run }: { state: SimState; run: Run }) {
  return (
    <section className="space-y-4">
      <PageHead title="Company profile" icon="org" />
      <div className="grid gap-3 md:grid-cols-2">
        <Metric label="Company" value={state.companyProfile || "Not saved"} />
        <Metric label="Customer status" value={state.customer?.status ?? "none"} />
      </div>
      <div className="flex flex-wrap gap-2">
        <Button onClick={() => run("accept", { id: "amina" })}>Accept administrator invitation</Button>
        <Button variant="outline" onClick={() => run("save-company")}>Save company profile</Button>
        <Button variant="outline" onClick={() => run("evidence", { key: "company" })}>Evidence</Button>
      </div>
    </section>
  );
}

function Entities({ state, run }: { state: SimState; run: Run }) {
  return (
    <section className="space-y-4">
      <PageHead title="Legal entities" icon="org" />
      <DataTable columns={[{ key: "name", label: "Record" }, { key: "kind", label: "Kind" }, { key: "status", label: "Status" }]} rows={[{ id: "le", name: state.legalEntity || "Legal entity not recorded", kind: "Legal entity", status: state.legalEntity ? "open" : "draft" }]} empty="No legal entity" />
      <Button variant="outline" onClick={() => run("create-branch-as-entity")}>Create branch as legal entity</Button>
    </section>
  );
}

function Units({ state, run }: { state: SimState; run: Run }) {
  return (
    <section className="space-y-4">
      <PageHead title="Business units" icon="org" />
      <DataTable columns={[{ key: "name", label: "Business" }, { key: "id", label: "ID" }, { key: "type", label: "Type" }, { key: "location", label: "Location" }, { key: "workspace", label: "Workspace" }]} rows={state.businesses.map((item) => ({ id: item.id, name: item.name, type: item.type || "—", location: item.location, workspace: item.workspace }))} empty="No business unit yet" />
      <div className="flex flex-wrap gap-2">
        <Button variant="outline" onClick={() => run("create-business", { type: "attendance", name: "Northline Attendance Desk", location: "Dhaka desk" })}>Create attendance business</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "attendance", name: "Northline Night Desk", location: "Uttara desk" })}>Create second attendance business</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "hotel", name: "Northline Hotel", location: "Gulshan property" })}>Create hotel business</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "restaurant", name: "Northline Kitchen", location: "Banani outlet" })}>Create restaurant business</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "software", name: "Northline Software", location: "Dhaka studio" })}>Create software business</Button>
        <Button variant="outline" onClick={() => run("create-business", { type: "", name: "Missing type" })}>Create business without type</Button>
      </div>
    </section>
  );
}

function Branches({ state }: { state: SimState }) {
  return (
    <section className="space-y-4">
      <PageHead title="Branches and locations" icon="org" />
      <DataTable columns={[{ key: "name", label: "Location" }, { key: "business", label: "Business" }, { key: "kind", label: "Kind" }]} rows={state.businesses.map((item) => ({ id: item.id, name: item.location, business: item.name, kind: "Operating location" }))} empty="No locations" />
      <p className="text-sm text-[#5d6d7e]">A branch or location is not a legal entity.</p>
    </section>
  );
}

function People({ state, run, query, mode, selected, onSelect }: { state: SimState; run: Run; query: string; mode: View; selected: string | null; onSelect: (id: string) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const people = state.people.filter((person) => person.id !== "nabila");
  const person = people.find((item) => item.id === selected) ?? null;
  const title = mode === "membership" ? "Workspace membership" : mode === "roles" ? "Roles and permissions" : "Employee directory";
  return (
    <section className="space-y-4">
      <PageHead title={title} icon="org" />
      <div className="flex items-center gap-2 text-sm text-[#5d6d7e]"><Users className="size-4" /><span>{business ? business.name : "Select a business before inviting a member"}</span></div>
      <DataTable
        filter={query}
        columns={[{ key: "name", label: "Person" }, { key: "title", label: "Title" }, { key: "account", label: "Account" }, { key: "membership", label: "Membership" }, { key: "roles", label: "Roles" }]}
        rows={people.map((item) => ({ id: item.id, name: item.name, title: item.title, account: item.account, membership: business ? item.workspaceMembership[business.id] ?? "none" : "—", roles: business ? (item.roles[business.id] ?? []).join(", ") || "none" : "—" }))}
        empty="No people"
        onOpen={(row) => onSelect(row.id)}
      />
      {person ? (
        <div className="flex flex-wrap items-center gap-2 rounded-lg border border-[#d5dee6] bg-white p-3">
          <p className="mr-2 text-sm font-medium">{person.name}</p>
          <Button size="sm" variant="outline" onClick={() => run("invite-employee", { id: person.id })}>Invite to business</Button>
          <Button size="sm" variant="outline" onClick={() => run("accept", { id: person.id })}>Accept invitation</Button>
          <Button size="sm" variant="outline" onClick={() => run("assign-role", { id: person.id, role: roleFor(person.id) })}>Assign operating role</Button>
          <Button size="sm" variant="outline" onClick={() => run("suspend", { id: person.id })}>Suspend</Button>
          <Button size="sm" variant="outline" onClick={() => run("restore-account", { id: person.id })}>Restore account</Button>
        </div>
      ) : <p className="text-sm text-[#5d6d7e]">Select a person to invite, activate, assign a role, suspend, or restore.</p>}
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
  return (
    <section className="space-y-4">
      <PageHead title="Activated management systems" icon="org" />
      <DataTable columns={[{ key: "name", label: "Business" }, { key: "modules", label: "Active modules" }, { key: "inactive", label: "Inactive" }, { key: "workspace", label: "Workspace" }]} rows={state.businesses.map((item) => ({ id: item.id, name: item.name, modules: item.modules.join(", ") || "none", inactive: item.inactiveModules.join(", ") || "none", workspace: item.workspace }))} empty="No businesses" />
    </section>
  );
}

function Policies({ state, run }: { state: SimState; run: Run }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  return (
    <section className="space-y-4">
      <PageHead title="Business-specific policies" icon="org" />
      {!business ? <EmptyState title="No business selected" body="Select a business to review its policies." /> : (
        <div className="grid gap-3 md:grid-cols-2">
          <Metric label="Inspection required" value={business.inspectionRequired ? "Yes" : "No"} hint="HRS-DEC-003 remains open" />
          <Metric label="Not-ready arrival" value={business.arrivalPolicy} hint="HRS-DEC-001 remains open" />
          <Metric label="Timesheet approval" value={business.timesheetApproval ? "Required" : "Off"} />
          <Metric label="Scheduling module" value={business.scheduling ? "Selected" : "Optional"} hint="WFM-DEC-004 remains open" />
        </div>
      )}
      <div className="flex flex-wrap gap-2">
        <Button variant="outline" onClick={() => run("master-data", { field: "inspection", value: "yes" })}>Require inspection</Button>
        <Button variant="outline" onClick={() => run("master-data", { field: "arrival", value: "continue" })}>Allow not-ready arrival</Button>
        <Button variant="outline" onClick={() => run("master-data", { field: "arrival", value: "block" })}>Block not-ready arrival</Button>
      </div>
    </section>
  );
}

function Templates({ state, run }: { state: SimState; run: Run }) {
  return (
    <section className="space-y-4">
      <PageHead title="Workspace templates" />
      <div className="grid gap-3 md:grid-cols-2">
        {TEMPLATES.map((template) => (
          <article key={template.id} className="rounded-lg border border-[#d5dee6] bg-white p-4">
            <div className="flex items-center justify-between gap-2"><p className="font-semibold">{template.name}</p><StatusPill value={state.templates[template.id]} /></div>
            <p className="mt-2 text-sm text-[#5d6d7e]">{template.type} · {template.modules.map(moduleName).join(", ")}</p>
            <div className="mt-3 flex gap-2">
              <Button size="sm" variant="outline" onClick={() => run("publish-template", { id: template.id })}>Publish</Button>
              <Button size="sm" onClick={() => run("preview-template", { id: template.id })}>Preview on current business</Button>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}

function Catalog({ query, setQuery }: { query: string; setQuery: (value: string) => void }) {
  const [coverage, setCoverage] = useState("all");
  const results = useMemo(() => searchCatalog(query, coverage), [query, coverage]);
  return (
    <section className="space-y-4">
      <PageHead title="Module and submodule catalog" />
      <div className="flex flex-wrap gap-2">
        <Input aria-label="Catalog search" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search ID or name" />
        <select aria-label="Coverage" className="h-9 rounded-md border px-2 text-sm" value={coverage} onChange={(event) => setCoverage(event.target.value)}>
          <option value="all">All classes</option>
          <option value="interactive">Interactive</option>
          <option value="documentation-only">Documentation-only</option>
          <option value="future">Future</option>
          <option value="research backlog">Research backlog</option>
          <option value="decision-blocked">Decision-blocked</option>
        </select>
      </div>
      <DataTable filter={query} columns={[{ key: "id", label: "ID" }, { key: "name", label: "Name" }, { key: "coverage", label: "Coverage" }]} rows={results.modules.map((row) => ({ id: row.id, name: row.name, coverage: row.coverage }))} empty="No modules match" />
      <DataTable columns={[{ key: "id", label: "Submodule" }, { key: "name", label: "Name" }, { key: "coverage", label: "Coverage" }]} rows={results.submodules.map((row) => ({ id: row.id, name: row.name, coverage: row.coverage }))} empty="No submodules match" />
    </section>
  );
}

function Builder({ state, run, step, setStep }: { state: SimState; run: Run; step: number; setStep: (step: number) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const steps = ["Business information", "Template or custom", "Management systems", "Modules", "Submodules", "Dependencies", "Master data and policies", "Users and permissions", "Review", "Readiness and activation"];
  return (
    <section className="space-y-4">
      <PageHead title="Solution builder" />
      <ol className="grid gap-2 sm:grid-cols-2 xl:grid-cols-5">
        {steps.map((label, index) => (
          <li key={label}><button className={`w-full rounded-md border px-2 py-2 text-left text-xs ${step === index + 1 ? "border-[#0f4c5c] bg-[#e7f1f3]" : "border-[#d5dee6] bg-white"}`} onClick={() => setStep(index + 1)}>{index + 1}. {label}</button></li>
        ))}
      </ol>
      {!business ? <EmptyState title="Select or create a business" body="The builder configures one business workspace at a time." /> : (
        <div className="rounded-lg border border-[#d5dee6] bg-white p-4">
          <div className="flex flex-wrap items-center justify-between gap-2"><p className="font-medium">{business.name}</p><StatusPill value={business.workspace} /></div>
          {step === 1 ? <dl className="mt-3 grid gap-2 text-sm md:grid-cols-2"><div><dt className="text-[#5d6d7e]">Business ID</dt><dd>{business.id}</dd></div><div><dt className="text-[#5d6d7e]">Type</dt><dd>{business.type || "Missing"}</dd></div><div><dt className="text-[#5d6d7e]">Location</dt><dd>{business.location || "Missing"}</dd></div><div><dt className="text-[#5d6d7e]">Start</dt><dd>{business.start ?? "Not chosen"}</dd></div></dl> : null}
          {step === 2 ? (
            <div className="mt-3 grid gap-2 md:grid-cols-2">
              <button className="rounded-md border border-[#d5dee6] p-3 text-left" onClick={() => run("empty-start")}><p className="font-medium">Custom configuration</p><p className="text-xs text-[#5d6d7e]">Blank start. Modules are chosen later.</p></button>
              {TEMPLATES.map((item) => (
                <button key={item.id} className="rounded-md border border-[#d5dee6] p-3 text-left" onClick={() => run("preview-template", { id: item.id })}>
                  <p className="font-medium">{item.name}</p>
                  <p className="text-xs text-[#5d6d7e]">{item.type === business.type ? "Recommended for this business type" : "Different business type. Preview is refused; module choice stays open."} · {state.templates[item.id]}</p>
                </button>
              ))}
            </div>
          ) : null}
          {step === 3 ? <div className="mt-3 grid gap-2 md:grid-cols-2">{BUNDLES.map((bundle) => <button key={bundle.id} className="rounded-md border border-[#d5dee6] p-3 text-left" onClick={() => run("apply-bundle", { modules: bundle.modules.join(",") })}><p className="font-medium">{bundle.name}</p><p className="text-xs text-[#5d6d7e]">{bundle.note}</p></button>)}</div> : null}
          {step === 4 ? <div className="mt-3 grid gap-2 md:grid-cols-2">{MODULES.filter((item) => item.kind === "business").map((mod) => {
            const entitled = mod.entitled && state.entitlement.includes(mod.id);
            const coverage = CANONICAL.modules.find((item) => item.id === mod.id)?.coverage ?? "interactive";
            return <button key={mod.id} className={`rounded-md border px-3 py-2 text-left ${business.selected.includes(mod.id) ? "border-[#0f4c5c] bg-[#e7f1f3]" : "border-[#d5dee6]"}`} onClick={() => run("toggle-module", { id: mod.id })}><span className="font-medium">{mod.id} {mod.name}</span><span className="mt-1 block text-xs">{entitled ? "Entitled" : "Unentitled"} · {coverage}{business.selected.includes(mod.id) ? " · included" : " · optional"}</span></button>;
          })}</div> : null}
          {step === 5 ? (
            <div className="mt-3 space-y-3">
              {business.selected.map((moduleId) => (
                <div key={moduleId}>
                  <p className="text-sm font-medium">{moduleId} {moduleName(moduleId)}</p>
                  <div className="mt-2 flex flex-wrap gap-2">
                    {submodulesFor(moduleId).map((sub) => {
                      const required = (MANDATORY_SUBMODULES[moduleId] ?? []).includes(sub.id);
                      const usable = sub.coverage === "interactive";
                      return <Button key={sub.id} size="sm" variant={business.selectedSubmodules.includes(sub.id) ? "default" : "outline"} onClick={() => run("toggle-submodule", { id: sub.id })}>{sub.id} {sub.name} · {required ? "required" : "optional"} · {usable ? sub.coverage : `${sub.coverage}, unavailable`}</Button>;
                    })}
                  </div>
                </div>
              ))}
            </div>
          ) : null}
          {step === 6 ? (
            <ul className="mt-3 space-y-2 text-sm">
              {business.selected.map((moduleId) => {
                const needs = MODULE_DEPENDENCIES[moduleId] ?? [];
                const missing = needs.filter((id) => !business.selected.includes(id));
                return <li key={moduleId} className="rounded-md border border-[#e2e8ee] px-3 py-2">{moduleId} {needs.length ? `depends on ${needs.join(", ")}` : "has no recorded module dependency"}{missing.length ? ` · missing ${missing.join(", ")}` : needs.length ? " · resolved" : ""}</li>;
              })}
              <li className="text-[#5d6d7e]">Leave needs the employee record. Scheduling is optional for leave. WFM-DEC-004 remains open.</li>
            </ul>
          ) : null}
          {step === 7 ? <div className="mt-3 flex flex-wrap gap-2">
            <Button variant="outline" onClick={() => run("master-data", { field: "employee" })}>Add minimum employee record</Button>
            <Button variant="outline" onClick={() => run("master-data", { field: "property" })}>Add property</Button>
            <Button variant="outline" onClick={() => run("master-data", { field: "rooms" })}>Add room list</Button>
            <Button variant="outline" onClick={() => run("master-data", { field: "outlet" })}>Add outlet</Button>
            <Button variant="outline" onClick={() => run("master-data", { field: "menu" })}>Add menu item</Button>
            <Button variant="outline" onClick={() => run("master-data", { field: "storeroom" })}>Add storeroom</Button>
            <Button variant="outline" onClick={() => run("master-data", { field: "inspection", value: "yes" })}>Require inspection</Button>
          </div> : null}
          {step === 8 ? <DataTable columns={[{ key: "name", label: "Person" }, { key: "account", label: "Account" }, { key: "membership", label: "Membership" }, { key: "roles", label: "Roles" }]} rows={state.people.filter((person) => person.id !== "nabila").map((person) => ({ id: person.id, name: person.name, account: person.account, membership: person.workspaceMembership[business.id] ?? "none", roles: (person.roles[business.id] ?? []).join(", ") || "none" }))} empty="No people" /> : null}
          {step === 9 ? <div className="mt-3 space-y-1 text-sm"><p>Modules: {business.selected.join(", ") || "none"}</p><p>Submodules: {business.selectedSubmodules.join(", ") || "none"}</p><p>Template: {business.templateId ?? "custom"}</p><p>Employee record: {business.employeeRecord ? "present" : "missing"}</p></div> : null}
          {step === 10 ? <div className="mt-3 space-y-3"><p className="text-sm">Workspace {business.workspace}. Active modules: {business.modules.join(", ") || "none"}. Employee record {business.employeeRecord ? "present" : "not required or missing"}.</p><div className="flex flex-wrap gap-2"><Button variant="outline" onClick={() => run("check-readiness")}>Check readiness</Button><Button onClick={() => run("activate-workspace")}>Activate workspace</Button><Button variant="outline" onClick={() => run("add-module", { id: "MOD-032" })}>Add Leave to attendance business</Button><Button variant="outline" onClick={() => run("deactivate-attendance")}>Deactivate attendance</Button></div></div> : null}
        </div>
      )}
      <div className="flex gap-2">
        <Button variant="outline" disabled={step === 1} onClick={() => setStep(step - 1)}>Back</Button>
        <Button disabled={step === 10} onClick={() => setStep(step + 1)}>Next step</Button>
      </div>
    </section>
  );
}

function Workspace({ state, business, view, run, query, onOpen }: { state: SimState; business: Business; view: View; run: Run; query: string; onOpen: (detail: Detail) => void }) {
  const data = businessDataset(state, business);
  if (business.workspace !== "active") return <EmptyState title="Workspace is not active" body="Finish the solution builder before operational screens open." />;
  return (
    <section className="space-y-4">
      <div className="flex flex-wrap items-end justify-between gap-2">
        <div>
          <p className="text-xs text-[#5d6d7e]">{business.id} · {business.location}</p>
          <h1 className="text-xl font-semibold">{business.name}</h1>
        </div>
        <StatusPill value={business.workspace} />
      </div>
      {data.kind === "hotel" ? <HotelViews view={view} data={data} state={state} business={business} run={run} query={query} onOpen={onOpen} /> : null}
      {data.kind === "restaurant" ? <RestaurantViews view={view} data={data} state={state} run={run} query={query} onOpen={onOpen} /> : null}
      {data.kind === "software" ? <SoftwareViews view={view} data={data} state={state} business={business} run={run} query={query} onOpen={onOpen} /> : null}
      {data.kind === "workforce" ? <WorkforceViews view={view} data={data} state={state} business={business} run={run} query={query} onOpen={onOpen} /> : null}
    </section>
  );
}

function HotelViews({ view, data, state, business, run, query, onOpen }: { view: View; data: Extract<ReturnType<typeof businessDataset>, { kind: "hotel" }>; state: SimState; business: Business; run: Run; query: string; onOpen: (detail: Detail) => void }) {
  const ops = currentOps(state);
  const live = ops?.hotel;
  const rooms = data.rooms;
  if (view === "overview") {
    const occupied = rooms.filter((room) => room.state === "occupied").length;
    return (
      <div className="space-y-4">
        <div className="grid gap-3 md:grid-cols-4">
          <Metric label="Rooms" value={String(rooms.length)} />
          <Metric label="Arrivals" value={String(data.reservations.filter((item) => item.status === "arriving").length)} />
          <Metric label="Departures" value={String(data.reservations.filter((item) => item.status === "departing").length)} />
          <Metric label="Open maintenance" value={String(data.maintenance.filter((item) => item.status !== "verified").length)} />
        </div>
        <Bars rows={[
          { label: "Occupied", value: occupied, max: rooms.length },
          { label: "Ready", value: rooms.filter((room) => room.state === "ready").length, max: rooms.length },
          { label: "Dirty or in service", value: rooms.filter((room) => ["dirty", "clean", "inspected", "restricted", "not-ready"].includes(room.state)).length, max: rooms.length },
        ]} />
        <StayPanel state={state} business={business} run={run} />
      </div>
    );
  }
  if (view === "rooms") {
    return (
      <div className="space-y-3">
        <StayPanel state={state} business={business} run={run} compact />
        <div className="grid grid-cols-4 gap-2 sm:grid-cols-8 lg:grid-cols-10">
          {rooms.filter((room) => `${room.number} ${room.type} ${room.state}`.toLowerCase().includes(query.toLowerCase())).map((room) => (
            <button key={room.id} className="rounded-md border border-[#d5dee6] bg-white px-2 py-2 text-left" onClick={() => onOpen({ title: `Room ${room.number}`, lines: [room.type, `Floor ${room.floor}`, `State ${room.state}`, room.id], evidence: "hotel" })}>
              <p className="text-sm font-semibold">{room.number}</p>
              <StatusPill value={room.state} />
            </button>
          ))}
        </div>
      </div>
    );
  }
  if (view === "reservations" || view === "arrivals" || view === "departures") {
    const rows = data.reservations.filter((item) => view === "reservations" || (view === "arrivals" ? item.status === "arriving" || item.status === "confirmed" : item.status === "departing" || item.status === "in-house" || item.status === "checked-out"));
    return (
      <div className="space-y-3">
        <StayPanel state={state} business={business} run={run} compact />
        <DataTable filter={query} columns={[{ key: "id", label: "Reservation" }, { key: "guest", label: "Guest" }, { key: "room", label: "Room" }, { key: "arrival", label: "Arrival" }, { key: "departure", label: "Departure" }, { key: "status", label: "Status" }]} rows={rows.map((item) => ({ id: item.id, guest: item.guest, room: item.room, arrival: item.arrival, departure: item.departure, status: item.status, live: item.live ? "true" : "false" }))} empty="No reservations" onOpen={(row) => onOpen({ title: row.id, lines: [`Guest ${row.guest}`, `Room ${row.room}`, `Arrival ${row.arrival}`, `Departure ${row.departure}`, `Status ${row.status}`, row.live === "true" ? "Live demonstration stay" : "Contextual fictional reservation"], evidence: "hotel" })} />
      </div>
    );
  }
  if (view === "housekeeping") return <div className="space-y-3"><StayPanel state={state} business={business} run={run} compact /><Board columns={["queued", "cleaning", "inspection", "released"]} items={data.housekeeping.map((item) => ({ id: item.id, title: `Room ${item.room}`, meta: item.assignee, column: item.status }))} onOpen={(id) => { const task = data.housekeeping.find((item) => item.id === id); if (task) onOpen({ title: task.id, lines: [`Room ${task.room}`, `Assignee ${task.assignee}`, `Status ${task.status}`], evidence: "hotel" }); }} /></div>;
  if (view === "inspection") return <div className="space-y-3"><StayPanel state={state} business={business} run={run} compact /><DataTable filter={query} columns={[{ key: "id", label: "Task" }, { key: "room", label: "Room" }, { key: "status", label: "Status" }, { key: "assignee", label: "Assignee" }]} rows={data.housekeeping.filter((item) => item.status === "inspection" || item.status === "released").map((item) => ({ ...item }))} empty="No rooms waiting for inspection" /></div>;
  if (view === "maintenance") return <div className="space-y-3"><StayPanel state={state} business={business} run={run} compact /><DataTable filter={query} columns={[{ key: "id", label: "Request" }, { key: "room", label: "Room" }, { key: "title", label: "Title" }, { key: "priority", label: "Priority" }, { key: "status", label: "Status" }]} rows={data.maintenance.map((item) => ({ ...item }))} empty="No maintenance requests" onOpen={(row) => onOpen({ title: row.id, lines: [`Room ${row.room}`, row.title, `Priority ${row.priority}`, `Status ${row.status}`], evidence: "hotel" })} /></div>;
  void live;
  return null;
}

function StayPanel({ state, business, run, compact }: { state: SimState; business: Business; run: Run; compact?: boolean }) {
  const ops = currentOps(state);
  if (!ops) return null;
  const hotel = ops.hotel;
  const task = hotel.reservation === "checked-out" ? `HK-${business.id}-LIVE` : "No housekeeping task yet";
  return (
    <div className="rounded-lg border border-[#d5dee6] bg-white p-4">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <p className="text-sm font-semibold">Current stay · {hotel.guest || "No live guest"}</p>
          <p className="text-xs text-[#5d6d7e]">Reservation {hotel.reservation} · Room {hotel.room || "unassigned"} · {hotel.roomState} · Task {task}</p>
        </div>
        <Button size="sm" variant="outline" onClick={() => run("evidence", { key: "hotel" })}>Evidence</Button>
      </div>
      {compact ? null : <div className="mt-3"><Timeline items={[
        { label: "Reservation", done: hotel.reservation !== "none", current: hotel.reservation === "none" },
        { label: "Room assignment", done: Boolean(hotel.room), current: hotel.reservation === "confirmed" && !hotel.room },
        { label: "Check-in", done: hotel.reservation === "checked-in" || hotel.reservation === "checked-out", current: hotel.reservation === "confirmed" && Boolean(hotel.room) },
        { label: "Checkout", done: hotel.reservation === "checked-out", current: hotel.reservation === "checked-in" },
        { label: "Housekeeping and inspection", done: hotel.roomState === "ready" && hotel.reservation === "checked-out", current: hotel.reservation === "checked-out" && hotel.roomState !== "ready" },
      ]} /></div>}
      <p className="mt-2 text-xs text-[#5d6d7e]">{business.inspectionRequired ? "Inspection is required before release. HRS-DEC-003 remains open." : "Inspection is off. HRS-DEC-003 remains open."} Folio billing is documentation-only. Night audit is not simulated.</p>
      {hotel.arrivalBlocked ? <p className="mt-2 text-sm text-[#7a2e22]">{hotel.arrivalBlocked}</p> : null}
      <div className="mt-3 flex flex-wrap gap-2">
        {state.role === "frontDesk" && hotel.reservation === "none" ? <Button onClick={() => run("reserve")}>Create reservation</Button> : null}
        {state.role === "frontDesk" && hotel.reservation === "confirmed" && !hotel.room ? <Button onClick={() => run("assign-room")}>Assign room 204</Button> : null}
        {state.role === "frontDesk" && hotel.reservation === "confirmed" && hotel.room ? <Button onClick={() => run("check-in")}>Check in</Button> : null}
        {state.role === "frontDesk" && hotel.reservation === "checked-in" ? <Button onClick={() => run("checkout")}>Check out</Button> : null}
        {state.role === "housekeeper" && hotel.roomState === "dirty" ? <Button onClick={() => run("clean-room")}>Mark room cleaned</Button> : null}
        {state.role === "inspector" ? <Button onClick={() => run("inspect-room", { result: "pass" })}>Pass inspection</Button> : null}
        {state.role === "inspector" ? <Button variant="outline" onClick={() => run("inspect-room", { result: "fail" })}>Fail inspection</Button> : null}
        {(state.role === "housekeeper" || state.role === "frontDesk" || state.role === "inspector") && (hotel.roomState === "clean" || hotel.roomState === "inspected") ? <Button onClick={() => run("release-room")}>Release room</Button> : null}
        {state.role === "frontDesk" ? <Button variant="outline" onClick={() => run("open-maintenance")}>Open room restriction</Button> : null}
        {state.role === "frontDesk" && ops.maintenance.status === "restricted" ? <Button variant="outline" onClick={() => run("complete-maintenance")}>Mark work complete</Button> : null}
        {state.role === "frontDesk" && ops.maintenance.status === "complete" ? <Button variant="outline" onClick={() => run("verify-maintenance")}>Verify restoration</Button> : null}
        {state.role === "frontDesk" && ops.maintenance.status === "complete" ? <Button variant="outline" onClick={() => run("verify-maintenance", { result: "fail" })}>Fail verification</Button> : null}
      </div>
    </div>
  );
}

function RestaurantViews({ view, data, state, run, query, onOpen }: { view: View; data: Extract<ReturnType<typeof businessDataset>, { kind: "restaurant" }>; state: SimState; run: Run; query: string; onOpen: (detail: Detail) => void }) {
  if (view === "overview") return <div className="space-y-4"><div className="grid gap-3 md:grid-cols-4"><Metric label="Tables" value={String(data.tables.length)} /><Metric label="Menu items" value={String(data.menu.length)} /><Metric label="Orders" value={String(data.orders.length)} /><Metric label="Purchase orders" value={String(data.purchases.length)} /></div><Bars rows={["open", "sent", "prepared", "paid", "closed"].map((status) => ({ label: status, value: data.orders.filter((item) => item.status === status).length, max: data.orders.length }))} /><RestaurantActions state={state} run={run} /></div>;
  if (view === "tables") return <div className="grid grid-cols-3 gap-2 sm:grid-cols-6">{data.tables.map((table) => <button key={table.id} className="rounded-md border border-[#d5dee6] bg-white p-3 text-left" onClick={() => onOpen({ title: table.name, lines: [`${table.seats} seats`, `Status ${table.status}`, table.id] })}><p className="font-semibold">{table.name}</p><StatusPill value={table.status} /></button>)}</div>;
  if (view === "orders") return <div className="space-y-3"><RestaurantActions state={state} run={run} /><DataTable filter={query} columns={[{ key: "id", label: "Order" }, { key: "table", label: "Table" }, { key: "item", label: "Item" }, { key: "status", label: "Status" }, { key: "server", label: "Server" }]} rows={data.orders.map((item) => ({ ...item }))} empty="No orders" onOpen={(row) => onOpen({ title: row.id, lines: [`Table ${row.table}`, row.item, `Status ${row.status}`, `Server ${row.server}`], evidence: "restaurant" })} /></div>;
  if (view === "kitchen") return <div className="space-y-3"><RestaurantActions state={state} run={run} /><Board columns={["sent", "prepared"]} items={data.orders.filter((item) => item.status === "sent" || item.status === "prepared").map((item) => ({ id: item.id, title: item.item, meta: item.table, column: item.status }))} /></div>;
  if (view === "settlement") return <div className="space-y-3"><RestaurantActions state={state} run={run} /><DataTable filter={query} columns={[{ key: "id", label: "Check" }, { key: "table", label: "Table" }, { key: "item", label: "Item" }, { key: "status", label: "Status" }]} rows={data.orders.filter((item) => ["prepared", "payment-failed", "paid", "closed", "sent", "open"].includes(item.status)).map((item) => ({ ...item }))} empty="No checks" /></div>;
  if (view === "inventory") return <div className="space-y-3"><RestaurantActions state={state} run={run} /><DataTable filter={query} columns={[{ key: "id", label: "Item" }, { key: "name", label: "Name" }, { key: "onHand", label: "On hand" }, { key: "unit", label: "Unit" }, { key: "reorder", label: "Reorder" }]} rows={data.inventory.map((item) => ({ id: item.id, name: item.name, onHand: String(item.onHand), unit: item.unit, reorder: String(item.reorder) }))} empty="No inventory" /></div>;
  if (view === "purchasing") return <div className="space-y-3"><RestaurantActions state={state} run={run} /><DataTable filter={query} columns={[{ key: "id", label: "Order" }, { key: "supplier", label: "Supplier" }, { key: "item", label: "Item" }, { key: "qty", label: "Qty" }, { key: "status", label: "Status" }]} rows={data.purchases.map((item) => ({ id: item.id, supplier: item.supplier, item: item.item, qty: String(item.qty), status: item.status }))} empty="No purchase orders" /></div>;
  return null;
}

function RestaurantActions({ state, run }: { state: SimState; run: Run }) {
  const ops = currentOps(state);
  const check = ops?.checks.at(-1);
  return (
    <div className="rounded-lg border border-[#d5dee6] bg-white p-4">
      <div className="flex justify-between gap-2"><p className="font-medium">Live check · {check ? `${check.id} · ${check.item} · ${check.status}` : "No open check"}</p><Button size="sm" variant="outline" onClick={() => run("evidence", { key: "restaurant" })}>Evidence</Button></div>
      <p className="mt-1 text-xs text-[#5d6d7e]">Payment waits until kitchen preparation when the kitchen module is active. Close of day is not simulated.</p>
      <div className="mt-3 flex flex-wrap gap-2">
        {state.role === "server" && (!check || check.status === "closed") ? <Button onClick={() => run("open-check")}>Open check</Button> : null}
        {state.role === "server" && check?.status === "open" ? <Button onClick={() => run("send-check")}>Send to kitchen</Button> : null}
        {state.role === "kitchen" && check?.status === "sent" ? <Button onClick={() => run("prepare-item")}>Mark prepared</Button> : null}
        {state.role === "server" && check && check.status !== "closed" && check.status !== "paid" ? <Button onClick={() => run("pay-check")}>Take payment</Button> : null}
        {state.role === "server" && check && check.status !== "closed" ? <Button variant="outline" onClick={() => run("fail-payment")}>Record failed payment</Button> : null}
        {state.role === "server" && check?.status === "paid" ? <Button onClick={() => run("close-check")}>Close check</Button> : null}
        {state.role === "stock" ? <Button variant="outline" onClick={() => run("count-stock")}>Count stock</Button> : null}
        {state.role === "buyer" ? <Button variant="outline" onClick={() => run("confirm-order")}>Confirm purchase</Button> : null}
        {state.role === "buyer" || state.role === "stock" ? <Button variant="outline" onClick={() => run("receive-order")}>Receive goods</Button> : null}
      </div>
    </div>
  );
}

function SoftwareViews({ view, data, state, business, run, query, onOpen }: { view: View; data: Extract<ReturnType<typeof businessDataset>, { kind: "software" }>; state: SimState; business: Business; run: Run; query: string; onOpen: (detail: Detail) => void }) {
  if ((view === "attendance" || view === "leave") && !business.modules.includes(view === "leave" ? "MOD-032" : "MOD-031")) {
    return <EmptyState title={view === "leave" ? "Leave is not activated" : "Attendance is not activated"} body="This software workspace does not include that module. No clock or leave action is offered." />;
  }
  if (view === "attendance" || view === "leave") {
    const workforce = businessDataset(state, { ...business, type: "attendance" });
    if (workforce.kind !== "workforce") return null;
    return <WorkforceViews view={view} data={workforce} state={state} business={business} run={run} query={query} onOpen={onOpen} />;
  }
  if (view === "tasks") return <div className="space-y-3"><p className="text-sm text-[#5d6d7e]">Projects are contextual. The project delivery cycle is deferred.</p><div className="flex flex-wrap gap-2">{data.projects.map((project) => <span key={project.id} className="rounded-full bg-white px-2 py-1 text-xs ring-1 ring-[#d5dee6]">{project.id} {project.name}</span>)}</div><Board columns={["open", "assigned", "complete"]} items={data.tasks.filter((item) => `${item.title} ${item.assignee} ${item.id}`.toLowerCase().includes(query.toLowerCase())).map((item) => ({ id: item.id, title: item.title, meta: `${item.assignee || "Unassigned"} · ${item.priority}`, column: item.status }))} onOpen={(id) => { const task = data.tasks.find((item) => item.id === id); if (task) onOpen({ title: task.id, lines: [task.title, `Status ${task.status}`, `Assignee ${task.assignee || "Unassigned"}`, `Project ${task.projectId}`], evidence: "task" }); }} /><SoftwareActions state={state} run={run} /></div>;
  if (view === "assigned") return <DataTable filter={query} columns={[{ key: "id", label: "Task" }, { key: "title", label: "Title" }, { key: "assignee", label: "Assignee" }, { key: "status", label: "Status" }, { key: "priority", label: "Priority" }]} rows={data.tasks.filter((item) => item.status === "assigned").map((item) => ({ id: item.id, title: item.title, assignee: item.assignee, status: item.status, priority: item.priority }))} empty="No assigned work" />;
  if (view === "workload") return <DataTable filter={query} columns={[{ key: "id", label: "Employee" }, { key: "name", label: "Name" }, { key: "department", label: "Department" }, { key: "load", label: "Open tasks" }]} rows={data.employees.map((employee) => ({ id: employee.id, name: employee.name, department: employee.department, load: String(data.tasks.filter((task) => task.assignee === employee.name && task.status !== "complete").length) }))} empty="No employees" />;
  if (view === "workflow") return <div className="space-y-3"><DataTable columns={[{ key: "id", label: "Instance" }, { key: "name", label: "Name" }, { key: "version", label: "Version" }, { key: "status", label: "Status" }]} rows={data.workflows.map((item) => ({ id: item.id, name: item.name, version: String(item.version), status: item.status }))} empty="No workflow instances" /><p className="text-sm text-[#5d6d7e]">Definition version {data.definitionVersion}. A running instance keeps the version it started on.</p><SoftwareActions state={state} run={run} /></div>;
  return null;
}

function SoftwareActions({ state, run }: { state: SimState; run: Run }) {
  return (
    <div className="flex flex-wrap gap-2 rounded-lg border border-[#d5dee6] bg-white p-4">
      {state.role === "manager" || state.role === "approver" ? <Button onClick={() => run("create-task")}>Create task</Button> : null}
      {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("assign-task", { assignee: "sohana" })}>Assign to Sohana Akter</Button> : null}
      {state.role === "employee" ? <Button onClick={() => run("complete-task")}>Complete assigned task</Button> : null}
      {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("publish-workflow")}>Publish workflow</Button> : null}
      {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("start-workflow")}>Start workflow</Button> : null}
      {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("edit-workflow")}>Change definition</Button> : null}
      {state.role === "employee" || state.role === "manager" ? <Button variant="outline" onClick={() => run("advance-workflow")}>Complete instance</Button> : null}
      <Button variant="outline" onClick={() => run("evidence", { key: "task" })}>Evidence</Button>
    </div>
  );
}

function WorkforceViews({ view, data, state, business, run, query, onOpen }: { view: View; data: Extract<ReturnType<typeof businessDataset>, { kind: "workforce" }>; state: SimState; business: Business; run: Run; query: string; onOpen: (detail: Detail) => void }) {
  const ops = currentOps(state);
  if (view === "directory") return <DataTable filter={query} columns={[{ key: "id", label: "Employee" }, { key: "name", label: "Name" }, { key: "department", label: "Department" }, { key: "title", label: "Title" }, { key: "shift", label: "Shift" }]} rows={data.employees.map((item) => ({ ...item }))} empty="No employees" onOpen={(row) => onOpen({ title: row.name, lines: [row.id, row.department, row.title, row.shift, `Business ${business.id}`] })} />;
  if (view === "shifts") {
    const days = ["Mon", "Tue", "Wed", "Thu", "Fri"];
    return <div className="overflow-x-auto rounded-lg border border-[#d5dee6] bg-white"><table className="w-full min-w-[640px] text-left text-sm"><thead className="bg-[#f7f9fb]"><tr><th className="px-3 py-2">Employee</th>{days.map((day) => <th key={day} className="px-3 py-2">{day}</th>)}</tr></thead><tbody>{data.employees.slice(0, 8).map((employee) => <tr key={employee.id} className="border-t"><td className="px-3 py-2">{employee.name}</td>{days.map((day) => <td key={day} className="px-3 py-2 text-xs">{data.shifts.find((shift) => shift.day === day && shift.employee === employee.name)?.window ?? "—"}</td>)}</tr>)}</tbody></table></div>;
  }
  if (view === "leave") return <div className="space-y-3"><DataTable filter={query} columns={[{ key: "id", label: "Request" }, { key: "employee", label: "Employee" }, { key: "dates", label: "Dates" }, { key: "status", label: "Status" }]} rows={data.leave.map((item) => ({ ...item }))} empty="No leave requests" /><LeaveActions state={state} run={run} /></div>;
  if (view === "approvals") return <div className="space-y-3"><DataTable columns={[{ key: "id", label: "Item" }, { key: "employee", label: "Employee" }, { key: "kind", label: "Kind" }, { key: "status", label: "Status" }]} rows={[...data.leave.filter((item) => item.status === "pending").map((item) => ({ id: item.id, employee: item.employee, kind: "Leave", status: item.status })), ...(ops?.attendance.timesheet === "needs-review" ? [{ id: "timesheet-live", employee: "Sohana Akter", kind: "Timesheet", status: "needs-review" }] : [])]} empty="No approvals waiting" /><LeaveActions state={state} run={run} />{state.role === "approver" && ops?.attendance.timesheet === "needs-review" ? <Button onClick={() => run("approve-time")}>Approve timesheet</Button> : null}</div>;
  if (view === "exceptions") return <DataTable filter={query} columns={[{ key: "id", label: "Record" }, { key: "employee", label: "Employee" }, { key: "date", label: "Date" }, { key: "status", label: "Status" }]} rows={data.attendance.filter((item) => item.status === "exception").map((item) => ({ id: item.id, employee: data.employees.find((employee) => employee.id === item.employeeId)?.name ?? item.employeeId, date: item.date, status: item.status }))} empty="No attendance exceptions" />;
  if (view === "attendance" || view === "time" || view === "overview") {
    return (
      <div className="space-y-3">
        <div className="grid gap-3 md:grid-cols-4">
          <Metric label="Clock in" value={ops?.attendance.clockIn ?? "—"} />
          <Metric label="Clock out" value={ops?.attendance.clockOut ?? "—"} />
          <Metric label="Timesheet" value={ops?.attendance.timesheet ?? "none"} />
          <Metric label="Exceptions" value={String(data.attendance.filter((item) => item.status === "exception").length)} />
        </div>
        <Bars rows={[{ label: "Approved records", value: data.attendance.filter((item) => item.status === "approved").length, max: data.attendance.length }, { label: "Needs review", value: data.attendance.filter((item) => item.status === "needs-review").length, max: data.attendance.length }, { label: "Exceptions", value: data.attendance.filter((item) => item.status === "exception").length, max: data.attendance.length }]} />
        {ops?.attendance.exception ? <p className="text-sm text-[#7a2e22]">{ops.attendance.exception}</p> : null}
        <div className="flex flex-wrap gap-2">
          {state.role === "employee" && business.modules.includes("MOD-031") ? <Button data-testid="clock-in" onClick={() => run("clock-in")}>Clock in</Button> : null}
          {state.role === "employee" && business.modules.includes("MOD-031") ? <Button variant="outline" onClick={() => run("clock-out")}>Clock out</Button> : null}
          {state.role === "employee" && ops?.attendance.exception ? <Button variant="outline" onClick={() => run("correct-exception")}>Correct exception</Button> : null}
          {state.role === "approver" && ops?.attendance.timesheet === "needs-review" ? <Button onClick={() => run("approve-time")}>Approve timesheet</Button> : null}
          <Button variant="outline" onClick={() => run("evidence", { key: "attendance" })}>Evidence</Button>
        </div>
        <DataTable filter={query} columns={[{ key: "id", label: "Record" }, { key: "employee", label: "Employee" }, { key: "date", label: "Date" }, { key: "clockIn", label: "In" }, { key: "clockOut", label: "Out" }, { key: "status", label: "Status" }]} rows={data.attendance.map((item) => ({ id: item.id, employee: data.employees.find((employee) => employee.id === item.employeeId)?.name ?? item.employeeId, date: item.date, clockIn: item.clockIn, clockOut: item.clockOut, status: item.status }))} empty="No time records" />
      </div>
    );
  }
  return null;
}

function LeaveActions({ state, run }: { state: SimState; run: Run }) {
  const ops = currentOps(state);
  return (
    <div className="flex flex-wrap gap-2 rounded-lg border border-[#d5dee6] bg-white p-4">
      <p className="w-full text-sm">Live leave status: {ops?.leave.status ?? "none"}. Shift decision: {ops?.leave.shiftDecision ?? "none"}. WFM-DEC-004 remains open.</p>
      {state.role === "employee" ? <Button onClick={() => run("request-leave")}>Request leave</Button> : null}
      {state.role === "approver" ? <Button onClick={() => run("decide-leave", { decision: "approve" })}>Approve leave</Button> : null}
      {state.role === "approver" ? <Button variant="outline" onClick={() => run("decide-leave", { decision: "decline" })}>Decline leave</Button> : null}
      {state.role === "approver" ? <Button variant="outline" onClick={() => run("shift-decision", { replacement: "farhan" })}>Cover shift</Button> : null}
      <Button variant="outline" onClick={() => run("evidence", { key: "leave" })}>Evidence</Button>
    </div>
  );
}

function Reports({ state, run, query }: { state: SimState; run: Run; query: string }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const data = business ? businessDataset(state, business) : null;
  const audit = visibleAudit(state).filter((entry) => entry.text.toLowerCase().includes(query.toLowerCase()));
  return (
    <section className="space-y-4">
      <PageHead title="Reports and audit" />
      {!business ? <EmptyState title="Select a business" body="Reports use the fictional records of the selected business." /> : !canReadBusiness(state, business.id) ? <EmptyState title="Records are not visible" body="The current actor cannot read this business." /> : (
        <div className="grid gap-3 md:grid-cols-4">
          {data?.kind === "hotel" ? <Metric label="Reservations" value={String(data.reservations.length)} /> : null}
          {data?.kind === "restaurant" ? <Metric label="Orders" value={String(data.orders.length)} /> : null}
          {data?.kind === "software" ? <Metric label="Tasks" value={String(data.tasks.length)} /> : null}
          {data?.kind === "workforce" ? <Metric label="Time records" value={String(data.attendance.length)} /> : null}
          <Metric label="Audit events" value={String(audit.length)} />
        </div>
      )}
      <Button variant="outline" onClick={() => run("evidence", { key: business?.type === "hotel" ? "hotel" : business?.type === "restaurant" ? "restaurant" : business?.type === "software" ? "task" : "attendance" })}>Evidence</Button>
      <DataTable filter={query} columns={[{ key: "id", label: "Event" }, { key: "scope", label: "Scope" }, { key: "text", label: "Record" }]} rows={audit.map((entry) => ({ id: entry.id, scope: entry.businessId ?? "Platform", text: entry.text }))} empty="No audit events" />
    </section>
  );
}

function EvidenceBody({ evidenceKey }: { evidenceKey: string | null }) {
  const record = evidenceKey ? evidenceFor(evidenceKey) : null;
  if (!record) return <p>No evidence record is selected.</p>;
  return (
    <div className="space-y-2">
      <p className="font-medium">{record.workflow}</p>
      <p>{record.competitor}. {record.sourceTitle}</p>
      {record.sourceUrl ? <a className="underline" href={record.sourceUrl} target="_blank" rel="noreferrer">{record.sourceUrl}</a> : null}
      <p>{record.claim}</p>
      <p>{record.verification === "verified official source" ? "Supported by the recorded official source." : "This workzenX response is a proposal. It is not claimed as competitor-verified."}</p>
      <p>Modules {record.modules.join(", ") || "—"}. Submodules {record.submodules.join(", ") || "—"}. Features {record.features.join(", ") || "—"}.</p>
      <p>{record.proposal}</p>
      <p>Open decisions: {record.decisions.join(", ") || "None named for this step"}.</p>
    </div>
  );
}
