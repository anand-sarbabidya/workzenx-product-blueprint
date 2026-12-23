"use client";

import { useMemo, useSyncExternalStore } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { CATALOG_BROWSER, MODULES, ROLE_LABEL, TEMPLATES } from "@/lib/sim/catalog";
import { apply, initialState, nextStep } from "@/lib/sim/engine";
import type { Area, Role, SimState } from "@/lib/sim/types";

const STORAGE = "workzenx-prototype-v1";
const AREAS: { id: Area; label: string }[] = [
  { id: "platform", label: "Platform" },
  { id: "setup", label: "Customer setup" },
  { id: "builder", label: "Solution builder" },
  { id: "workspace", label: "Workspace" },
  { id: "catalog", label: "Catalog" },
  { id: "audit", label: "Audit" },
];

const ROLES = Object.keys(ROLE_LABEL) as Role[];
const SERVER_STATE = initialState();
let clientState: SimState | null = null;
const listeners = new Set<() => void>();

function readState() {
  if (!clientState) {
    try {
      const raw = localStorage.getItem(STORAGE);
      clientState = raw ? (JSON.parse(raw) as SimState) : initialState();
    } catch {
      clientState = initialState();
    }
  }
  return clientState;
}

function writeState(next: SimState) {
  clientState = next;
  localStorage.setItem(STORAGE, JSON.stringify(next));
  listeners.forEach((listener) => listener());
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

export function Simulator() {
  const state = useSyncExternalStore(subscribe, readState, () => SERVER_STATE);
  const hydrated = useSyncExternalStore(subscribe, () => true, () => false);

  const business = useMemo(
    () => state?.businesses.find((item) => item.id === state.currentBusinessId) ?? null,
    [state],
  );

  if (!hydrated) {
    return <main className="p-6 text-sm">Restoring the simulated workspace.</main>;
  }

  const run = (action: string, payload?: Record<string, string>) => {
    writeState(apply(readState(), action, payload));
  };

  return (
    <div className="min-h-screen bg-[#f4f1ea] text-[#1c1915]">
      <header className="sticky top-0 z-20 border-b border-[#d9d1c3] bg-[#1f2a24] text-[#f7f4ee]">
        <div className="mx-auto flex max-w-7xl flex-col gap-3 px-4 py-4">
          <div className="flex flex-wrap items-end justify-between gap-3">
            <div>
              <p className="text-xs tracking-[0.18em] uppercase text-[#d7c4a3]">Simulated application</p>
              <h1 className="text-2xl font-semibold">workzenX</h1>
            </div>
            <p className="hidden max-w-xl text-sm text-[#efe7d8] md:block">
              Fictional records only. No live identity, payment, channel, or payroll system is contacted. This is not a production system.
            </p>
            <p className="text-xs text-[#efe7d8] md:hidden">Fictional records. Not a production system.</p>
          </div>
          <div className="grid gap-2 sm:grid-cols-2 md:grid-cols-4">
            <label className="text-xs">
              Role
              <select
                aria-label="Role"
                className="mt-1 h-9 w-full rounded-md border border-[#d9d1c3] bg-white px-2 text-sm text-[#1c1915]"
                value={state.role}
                onChange={(event) => run("role", { role: event.target.value })}
              >
                {ROLES.map((role) => (
                  <option key={role} value={role}>{ROLE_LABEL[role]}</option>
                ))}
              </select>
            </label>
            <label className="text-xs">
              Business
              <select
                aria-label="Business"
                className="mt-1 h-9 w-full rounded-md border border-[#d9d1c3] bg-white px-2 text-sm text-[#1c1915]"
                value={state.currentBusinessId ?? ""}
                onChange={(event) => run("business", { id: event.target.value })}
              >
                <option value="">No business selected</option>
                {state.businesses.map((item) => (
                  <option key={item.id} value={item.id}>{item.name}</option>
                ))}
              </select>
            </label>
            <div className="text-xs sm:col-span-2">
              <p className="hidden sm:block">Tenant: {state.customer ? state.customer.name : "Not registered"}</p>
              <p>Workspace: {business ? `${business.name} · ${business.workspace}` : "None"}</p>
              <p>Next action: {nextStep(state)}</p>
            </div>
          </div>
        </div>
      </header>

      <div className="mx-auto flex max-w-7xl flex-col gap-4 px-4 py-4 lg:flex-row">
        <nav className="flex flex-wrap gap-2 lg:w-48 lg:flex-col">
          {AREAS.map((area) => (
            <Button key={area.id} variant={state.area === area.id ? "default" : "outline"} onClick={() => run("area", { area: area.id })}>
              {area.label}
            </Button>
          ))}
          <Button variant="secondary" onClick={() => run("reset")}>Reset simulation</Button>
          <Button variant="outline" onClick={() => run("source", { open: "yes" })}>Open source note</Button>
        </nav>

        <main className="flex-1 space-y-4">
          {state.notice ? (
            <div role="status" className={`rounded-lg border px-4 py-3 text-sm ${state.notice.kind === "block" ? "border-[#8c3a2f] bg-[#f8e8e4]" : "border-[#3f6b52] bg-[#e7f2ea]"}`}>
              {state.notice.text}
            </div>
          ) : null}

          {state.area === "platform" ? <Platform state={state} run={run} /> : null}
          {state.area === "setup" ? <Setup state={state} run={run} businessName={business?.name ?? ""} /> : null}
          {state.area === "builder" ? <Builder state={state} run={run} /> : null}
          {state.area === "workspace" ? <Workspace state={state} run={run} /> : null}
          {state.area === "catalog" ? <Catalog /> : null}
          {state.area === "audit" ? <Audit state={state} /> : null}
        </main>
      </div>

      <Dialog open={state.sourceOpen} onOpenChange={(open) => run("source", { open: open ? "yes" : "no" })}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Source and decision note</DialogTitle>
          </DialogHeader>
          <div className="space-y-2 text-sm">
            <p>Verified research stays in the historical records. This screen shows proposed workzenX demonstration behavior.</p>
            <p>Open decisions include PX-DEC-008, WFM-DEC-002, WFM-DEC-004, HRS-DEC-001, HRS-DEC-003, HRS-DEC-008, MBD-004, and MBD-009.</p>
            <p>The setup order is a provisional demonstration assumption. An Active administrator can configure a workspace that is not yet Active.</p>
            <Button onClick={() => run("source", { open: "no" })}>Return to the operation</Button>
          </div>
        </DialogContent>
      </Dialog>
    </div>
  );
}

function Platform({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  return (
    <Card>
      <CardHeader><CardTitle>SaaS configuration</CardTitle></CardHeader>
      <CardContent className="space-y-3 text-sm">
        <p>Catalog: {state.catalogPublished ? "Published" : "Draft"}</p>
        <div className="flex flex-wrap gap-2">
          <Button onClick={() => run("publish-catalog")}>Publish catalog and attendance template</Button>
          <Button variant="outline" onClick={() => run("offer-draft")}>Offer a draft template</Button>
        </div>
        <div className="space-y-2">
          {TEMPLATES.map((template) => (
            <div key={template.id} className="flex items-center justify-between gap-2 rounded-md border bg-white px-3 py-2">
              <span>{template.name}</span>
              <Badge variant="outline">{state.templates[template.id]}</Badge>
              {state.templates[template.id] === "draft" ? (
                <Button size="sm" variant="outline" onClick={() => run("publish-template", { id: template.id })}>Publish</Button>
              ) : null}
            </div>
          ))}
        </div>
        <div className="flex flex-wrap gap-2">
          <Button onClick={() => run("register-customer")}>Register Northline Holdings</Button>
          <Button variant="outline" onClick={() => run("invite-admin")}>Invite administrator</Button>
          <Button variant="destructive" onClick={() => run("disable-customer")}>Disable customer</Button>
          <Button variant="outline" onClick={() => run("restore-customer")}>Restore customer</Button>
        </div>
        <p>Customer, tenant, and company stay separate. Payroll and channel modules are not entitled in this demonstration.</p>
      </CardContent>
    </Card>
  );
}

function Setup({ state, run, businessName }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void; businessName: string }) {
  const admin = state.people.find((item) => item.id === "amina");
  return (
    <div className="space-y-4">
      <Card>
        <CardHeader><CardTitle>Company setup and user activation</CardTitle></CardHeader>
        <CardContent className="space-y-3 text-sm">
          <p className="rounded-md bg-[#efe7d8] px-3 py-2">Provisional demonstration assumption: the Active administrator configures a Draft workspace. Workspace activation comes later. PX-DEC-008 and the onboarding order are not approved production rules.</p>
          <p>Administrator account: {admin?.account ?? "missing"}</p>
          <div className="flex flex-wrap gap-2">
            <Button onClick={() => run("accept", { id: "amina" })}>Accept administrator invitation</Button>
            <Button variant="outline" onClick={() => run("save-company")}>Save company profile</Button>
            <Button variant="outline" onClick={() => run("create-branch-as-entity")}>Create branch as legal entity</Button>
          </div>
          <p>Company: {state.companyProfile || "Not saved"}</p>
          <p>Legal entity: {state.legalEntity || "Not recorded"}</p>
          <div className="grid gap-2 md:grid-cols-2">
            <Button onClick={() => run("create-business", { type: "attendance", name: "Northline Attendance Desk", location: "Dhaka desk" })}>Create attendance business</Button>
            <Button variant="outline" onClick={() => run("create-business", { type: "", name: "Missing type" })}>Create business without type</Button>
            <Button variant="outline" onClick={() => run("create-business", { type: "workforce", name: "Northline Leave Office", location: "Dhaka desk" })}>Create leave business</Button>
            <Button variant="outline" onClick={() => run("create-business", { type: "hotel", name: "Northline Hotel", location: "Gulshan property" })}>Create hotel business</Button>
            <Button variant="outline" onClick={() => run("create-business", { type: "restaurant", name: "Northline Kitchen", location: "Banani outlet" })}>Create restaurant business</Button>
            <Button variant="outline" onClick={() => run("create-business", { type: "software", name: "Northline Software", location: "Dhaka studio" })}>Create software business</Button>
          </div>
          <p>Current business: {businessName || "None"}</p>
        </CardContent>
      </Card>
      <Card>
        <CardHeader><CardTitle>People, membership, and roles</CardTitle></CardHeader>
        <CardContent className="space-y-2 text-sm">
          {state.people.filter((person) => person.id !== "nabila").map((person) => (
            <div key={person.id} className="rounded-md border bg-white px-3 py-2">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <span>{person.name} · {person.account}</span>
                <div className="flex flex-wrap gap-2">
                  <Button size="sm" variant="outline" onClick={() => run("invite-employee", { id: person.id })}>Invite to current business</Button>
                  <Button size="sm" variant="outline" onClick={() => run("accept", { id: person.id })}>Activate account</Button>
                  <Button size="sm" variant="outline" onClick={() => run("assign-role", { id: person.id, role: roleFor(person.id) })}>Assign operational role</Button>
                </div>
              </div>
              <p className="text-xs text-muted-foreground">Businesses: {person.businessIds.map((id) => state.businesses.find((item) => item.id === id)?.name ?? id).join(", ") || "none"}. Workspace membership: {state.currentBusinessId ? person.workspaceMembership[state.currentBusinessId] ?? "none" : "none"}.</p>
            </div>
          ))}
          <div className="flex flex-wrap gap-2">
            <Button variant="outline" onClick={() => run("suspend", { id: "sohana" })}>Suspend Sohana</Button>
            <Button variant="outline" onClick={() => run("restore-account", { id: "sohana" })}>Restore Sohana</Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}

function roleFor(id: string): Role {
  const map: Record<string, Role> = {
    sohana: "employee",
    farhan: "approver",
    laila: "frontDesk",
    mina: "housekeeper",
    rahim: "inspector",
    nadia: "server",
    imran: "kitchen",
    sabbir: "stock",
    tania: "buyer",
    amina: "businessAdmin",
    outsider: "employee",
  };
  return map[id] ?? "employee";
}

function Builder({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  if (!business) return <p className="text-sm">Select or create a business before opening the builder.</p>;
  const template = TEMPLATES.find((item) => item.type === business.type);
  return (
    <Card>
      <CardHeader><CardTitle>Workspace template and module configuration</CardTitle></CardHeader>
      <CardContent className="space-y-3 text-sm">
        <p>{business.name} · workspace {business.workspace}. MBD-009 remains open. Activation is shown on this business workspace as a provisional assumption.</p>
        <div className="flex flex-wrap gap-2">
          {template ? <Button onClick={() => run("preview-template", { id: template.id })}>Preview {template.name}</Button> : null}
          <Button variant="outline" onClick={() => run("empty-start")}>Start empty</Button>
          <Button variant="outline" onClick={() => run("master-data", { field: "employee" })}>Add minimum employee record</Button>
          <Button variant="outline" onClick={() => run("master-data", { field: "outlet" })}>Add outlet</Button>
          <Button variant="outline" onClick={() => run("master-data", { field: "menu" })}>Add menu item</Button>
          <Button variant="outline" onClick={() => run("master-data", { field: "property" })}>Add property</Button>
          <Button variant="outline" onClick={() => run("master-data", { field: "rooms" })}>Add room list</Button>
          <Button variant="outline" onClick={() => run("master-data", { field: "storeroom" })}>Add storeroom</Button>
        </div>
        <p>DEP-0005, DEP-0009, DEP-0032, and DEP-0084 are optional. Attendance can use the minimum local employee record. HR is not required. A software workspace needs an active business member before activation. Hotel and restaurant workspaces need their master data.</p>
        <div className="grid gap-2 md:grid-cols-2">
          {MODULES.filter((item) => item.kind === "business").map((mod) => (
            <button key={mod.id} type="button" className="rounded-md border bg-white px-3 py-2 text-left" onClick={() => run("toggle-module", { id: mod.id })}>
              {mod.id} {mod.name} · {business.selected.includes(mod.id) ? "selected" : "off"} · {mod.entitled ? "entitled" : "not entitled"}
            </button>
          ))}
        </div>
        <div className="flex flex-wrap gap-2">
          <Button variant="outline" onClick={() => run("master-data", { field: "inspection", value: business.inspectionRequired ? "no" : "yes" })}>
            Inspection policy: {business.inspectionRequired ? "required" : "not required"}
          </Button>
          <Button variant="outline" onClick={() => run("master-data", { field: "arrival", value: business.arrivalPolicy === "block" ? "continue" : "block" })}>
            Arrival policy: {business.arrivalPolicy}
          </Button>
          <Button variant="outline" onClick={() => run("toggle-module", { id: "MOD-033" })}>Toggle scheduling</Button>
        </div>
        <p className="rounded-md bg-[#efe7d8] px-3 py-2">HRS-DEC-001 and HRS-DEC-003 stay open. The selected alternative is a demonstration policy, not an approved rule.</p>
        <div className="flex flex-wrap gap-2">
          <Button onClick={() => run("check-readiness")}>Run readiness checks</Button>
          <Button onClick={() => run("activate-workspace")}>Activate workspace</Button>
          {business.modules.includes("MOD-031") ? <Button variant="outline" onClick={() => run("deactivate-attendance")}>Deactivate attendance</Button> : null}
        </div>
      </CardContent>
    </Card>
  );
}

function Workspace({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  if (!business) return <p className="text-sm">No business is selected.</p>;
  if (business.workspace !== "active") {
    return <p className="rounded-lg border bg-white p-4 text-sm">This workspace is {business.workspace}. Operating actions appear only after activation.</p>;
  }
  const has = (id: string) => business.modules.includes(id);
  return (
    <div className="space-y-4">
      <Card>
        <CardHeader><CardTitle>{business.name}</CardTitle></CardHeader>
        <CardContent className="text-sm">
          <p>Activated modules: {business.modules.join(", ") || "none"}</p>
          <p>Inactive modules are absent from this workspace. The catalog still lists them as specification.</p>
        </CardContent>
      </Card>
      {has("MOD-031") ? (
        <Card>
          <CardHeader><CardTitle>Attendance</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>Clock in {state.attendance.clockIn ?? "—"} · clock out {state.attendance.clockOut ?? "—"} · timesheet {state.attendance.timesheet}</p>
            <p>Minimum employee record is provisional while WFM-DEC-002 remains open.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("clock-in")}>Clock in</Button>
              <Button onClick={() => run("clock-out")}>Clock out</Button>
              <Button variant="outline" onClick={() => run("correct-exception")}>Correct exception</Button>
              <Button variant="outline" onClick={() => run("approve-time")}>Approve timesheet</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      {has("MOD-032") ? (
        <Card>
          <CardHeader><CardTitle>Leave</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>Leave {state.leave.status}. Scheduling {business.modules.includes("MOD-033") ? "active" : "inactive"}.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("request-leave")}>Request leave</Button>
              <Button onClick={() => run("decide-leave", { decision: "approve" })}>Approve leave</Button>
              <Button variant="outline" onClick={() => run("decide-leave", { decision: "decline" })}>Decline leave</Button>
              <Button variant="outline" onClick={() => run("shift-decision", { replacement: "farhan" })}>Cover shift</Button>
              <Button variant="outline" onClick={() => run("shift-decision", { replacement: "outsider" })}>Choose ineligible replacement</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      {has("MOD-023") ? (
        <Card>
          <CardHeader><CardTitle>Tasks</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>Task {state.task.status}. Assignee {state.task.assignee || "none"}.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("create-task")}>Create task</Button>
              <Button onClick={() => run("assign-task", { assignee: "sohana" })}>Assign Sohana</Button>
              <Button variant="outline" onClick={() => run("assign-task", { assignee: "outsider" })}>Assign other business</Button>
              <Button onClick={() => run("complete-task")}>Complete task</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      {has("MOD-003") || has("MOD-004") || has("MOD-006") ? (
        <Card>
          <CardHeader><CardTitle>Hotel stay</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>Reservation {state.hotel.reservation}. Room {state.hotel.room || "none"} · {state.hotel.roomState}.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("reserve")}>Create reservation</Button>
              <Button onClick={() => run("assign-room", { room: "204", ready: "yes" })}>Assign ready room</Button>
              <Button variant="outline" onClick={() => run("assign-room", { room: "204", ready: "no" })}>Assign not-ready room</Button>
              <Button variant="outline" onClick={() => run("assign-room", { room: "none" })}>Assign with no room</Button>
              <Button onClick={() => run("check-in")}>Check in</Button>
              <Button onClick={() => run("checkout")}>Check out</Button>
              <Button onClick={() => run("clean-room")}>Clean room</Button>
              <Button variant="outline" onClick={() => run("inspect-room", { result: "fail" })}>Fail inspection</Button>
              <Button variant="outline" onClick={() => run("inspect-room", { result: "pass" })}>Pass inspection</Button>
              <Button onClick={() => run("release-room")}>Release room</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      {has("MOD-018") ? (
        <Card>
          <CardHeader><CardTitle>Restaurant check</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>Check {state.check.status}. Item {state.check.item || "none"}.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("open-check")}>Open check</Button>
              <Button onClick={() => run("send-check")}>Send fired item</Button>
              <Button onClick={() => run("prepare-item")}>Kitchen completes item</Button>
              <Button variant="outline" onClick={() => run("fail-payment")}>Record failed payment</Button>
              <Button onClick={() => run("pay-check")}>Record local payment</Button>
              <Button onClick={() => run("close-check")}>Close check</Button>
              <Button variant="outline" onClick={() => run("room-charge")}>Charge hotel room</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      {has("MOD-042") || has("MOD-041") ? (
        <Card>
          <CardHeader><CardTitle>Inventory and purchasing</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>On hand {state.stock.onHand}. Order {state.stock.order}.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("count-stock")}>Record count</Button>
              <Button onClick={() => run("confirm-order")}>Confirm purchase</Button>
              <Button onClick={() => run("receive-order")}>Receive purchase</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      {has("MOD-027") ? (
        <Card>
          <CardHeader><CardTitle>Maintenance</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>Work order {state.maintenance.status}.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("open-maintenance")}>Open restricted work</Button>
              <Button onClick={() => run("complete-maintenance")}>Mark complete</Button>
              <Button variant="outline" onClick={() => run("verify-maintenance", { result: "fail" })}>Fail verification</Button>
              <Button onClick={() => run("verify-maintenance", { result: "pass" })}>Verify restoration</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      {has("MOD-025") ? (
        <Card>
          <CardHeader><CardTitle>Workflow</CardTitle></CardHeader>
          <CardContent className="space-y-2 text-sm">
            <p>Definition v{state.workflow.definitionVersion}. Instance {state.workflow.instanceStatus} on v{state.workflow.instanceVersion ?? "—"}.</p>
            <div className="flex flex-wrap gap-2">
              <Button onClick={() => run("publish-workflow")}>Publish definition</Button>
              <Button onClick={() => run("start-workflow")}>Start instance</Button>
              <Button variant="outline" onClick={() => run("edit-workflow")}>Change definition</Button>
              <Button onClick={() => run("advance-workflow")}>Complete instance</Button>
            </div>
          </CardContent>
        </Card>
      ) : null}
      <Card>
        <CardHeader><CardTitle>Access refusals</CardTitle></CardHeader>
        <CardContent className="flex flex-wrap gap-2">
          <Button variant="outline" onClick={() => run("cross-business")}>Try other business member</Button>
          <Button variant="outline" onClick={() => run("toggle-module", { id: "MOD-034" })}>Select unentitled payroll</Button>
        </CardContent>
      </Card>
    </div>
  );
}

function Catalog() {
  return (
    <Card>
      <CardHeader><CardTitle>Catalog and coverage</CardTitle></CardHeader>
      <CardContent className="space-y-2 text-sm">
        {CATALOG_BROWSER.map((item) => (
          <div key={item.id} className="rounded-md border bg-white px-3 py-2">
            <div className="flex items-center justify-between gap-2">
              <span>{item.id} · {item.name}</span>
              <Badge variant="outline">{item.coverage}</Badge>
            </div>
            <p className="text-muted-foreground">{item.note}</p>
          </div>
        ))}
      </CardContent>
    </Card>
  );
}

function Audit({ state }: { state: SimState }) {
  return (
    <Card>
      <CardHeader><CardTitle>Audit for this simulation</CardTitle></CardHeader>
      <CardContent className="space-y-2 text-sm">
        {state.audit.length === 0 ? <p>No events yet.</p> : state.audit.map((line, index) => <p key={`${index}-${line}`}>{line}</p>)}
      </CardContent>
    </Card>
  );
}
