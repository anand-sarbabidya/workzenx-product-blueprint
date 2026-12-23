"use client";

import { useMemo, useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Input } from "@/components/ui/input";
import {
  BUNDLES,
  CANONICAL,
  MANDATORY_SUBMODULES,
  MODULES,
  ROLE_LABEL,
  TEMPLATES,
  moduleName,
  searchCatalog,
  submodulesFor,
} from "@/lib/sim/catalog";
import { canReadBusiness, currentOps, guidedHandoff, nextStep, visibleAudit } from "@/lib/sim/engine";
import { EVIDENCE, evidenceFor } from "@/lib/sim/evidence";
import type { Role, Screen, SimState } from "@/lib/sim/types";
import { useSim } from "./store";

const SCREENS: { id: Screen; label: string }[] = [
  { id: "platform", label: "Platform console" },
  { id: "customers", label: "Customers and companies" },
  { id: "users", label: "Users and activation" },
  { id: "templates", label: "Workspace templates" },
  { id: "builder", label: "Solution builder" },
  { id: "workspace", label: "Business workspace" },
  { id: "reports", label: "Reporting and audit" },
];

const STAGES = [
  { n: 1, title: "SaaS Configuration", start: "Catalog is unpublished.", actor: "Platform Superadmin", next: "Publish the catalog, then register the customer.", decision: "PX-DEC-008 attendance-only is a provisional first operation.", recovery: "A draft template cannot be offered.", end: "Published catalog and registered customer." },
  { n: 2, title: "Company Setup", start: "Administrator invitation is pending.", actor: "Tenant administrator", next: "Accept the invitation, then save the company profile.", decision: "MBD-002 legal entity remains open.", recovery: "An invited administrator cannot configure.", end: "Company profile saved. Workspace still inactive." },
  { n: 3, title: "User Activation", start: "Employees are invited.", actor: "Tenant administrator and invited person", next: "Invite the required member and accept the invitation.", decision: "Account activation does not create a role.", recovery: "Activate the account before operation.", end: "Account Active. Membership may still be Pending." },
  { n: 4, title: "Workspace Template Setup", start: "Business is Draft.", actor: "Tenant administrator", next: "Publish the matching template, then preview it or start blank.", decision: "Template choice is a configuration start, not activation.", recovery: "Withdraw a draft by refusing it.", end: "Previewed or configuring workspace. No operational records." },
  { n: 5, title: "Workspace Activation", start: "Modules are selected.", actor: "Tenant administrator", next: "Select submodules, enter master data, check readiness, then activate.", decision: "Activation requires Ready. MBD-009 stays open.", recovery: "Resolve the named missing item and check readiness again.", end: "Workspace Active with only selected modules." },
  { n: 6, title: "Business Operations", start: "Workspace is Active.", actor: "Assigned operator", next: "Complete the current business cycle.", decision: "Open policies stay labeled on the operation.", recovery: "Use the exception on the record, then continue.", end: "The business record reaches its completed state." },
  { n: 7, title: "Reporting & Audit", start: "A cycle has produced records.", actor: "Authorized reviewer", next: "Open records and audit for the selected business.", decision: "Audit visibility follows membership.", recovery: "Switch to an authorized member if access is refused.", end: "Historical records remain visible after module deactivation." },
];

const ROLES = Object.keys(ROLE_LABEL) as Role[];

export function WorkzenApp() {
  const { state, hydrated, run, load } = useSim();
  const [query, setQuery] = useState("");
  const [coverage, setCoverage] = useState("all");
  const [checksOpen, setChecksOpen] = useState(false);
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;
  const stage = STAGES[state.guideStage - 1] ?? STAGES[0];

  if (!hydrated) {
    return <main className="p-8 text-sm">Opening the workzenX demonstration.</main>;
  }

  return (
    <div className="min-h-screen bg-[#f3f6f4] text-[#14211c]">
      <header className="border-b border-[#d5e0db] bg-[#102820] text-[#f4f7f5]">
        <div className="mx-auto flex max-w-7xl flex-col gap-4 px-4 py-4">
          <div className="flex flex-wrap items-end justify-between gap-3">
            <div>
              <p className="text-xs tracking-[0.16em] text-[#b7d4c8] uppercase">Simulated enterprise software</p>
              <h1 className="text-2xl font-semibold">workzenX</h1>
            </div>
            <p className="max-w-xl text-sm text-[#d5e6de]">Fictional records only. This demonstration does not contact identity, payment, channel, or payroll systems.</p>
          </div>
          <div className="flex flex-wrap gap-2">
            <button data-testid="mode-guided" className={`rounded-md px-3 py-2 text-sm ${state.experience === "guided" ? "bg-[#e7f4ef] text-[#102820]" : "border border-[#d5e6de] bg-transparent text-[#f4f7f5]"}`} onClick={() => run("experience", { experience: "guided" })}>Guided demonstration</button>
            <button data-testid="mode-explore" className={`rounded-md px-3 py-2 text-sm ${state.experience === "explore" ? "bg-[#e7f4ef] text-[#102820]" : "border border-[#d5e6de] bg-transparent text-[#f4f7f5]"}`} onClick={() => run("experience", { experience: "explore" })}>Explore software</button>
            <button className="rounded-md border border-[#d5e6de] px-3 py-2 text-sm text-[#f4f7f5]" onClick={() => run("reset")}>Reset</button>
          </div>
          <div className="grid gap-3 md:grid-cols-4">
            <label className="text-xs">Acting as
              <select aria-label="Role" className="mt-1 h-9 w-full rounded-md border border-[#d5e0db] bg-white px-2 text-sm text-[#14211c]" value={state.role} onChange={(event) => run("role", { role: event.target.value })}>
                {ROLES.map((role) => <option key={role} value={role}>{ROLE_LABEL[role]}</option>)}
              </select>
            </label>
            <label className="text-xs">Business
              <select aria-label="Business" className="mt-1 h-9 w-full rounded-md border border-[#d5e0db] bg-white px-2 text-sm text-[#14211c]" value={state.currentBusinessId ?? ""} onChange={(event) => run("business", { id: event.target.value })}>
                <option value="">No business selected</option>
                {state.businesses.map((item) => <option key={item.id} value={item.id}>{item.name} · {item.id}</option>)}
              </select>
            </label>
            <div className="text-xs md:col-span-2">
              <p>Customer: {state.customer ? `${state.customer.name} · ${state.customer.status}` : "Not registered"}</p>
              <p>Workspace: {business ? `${business.name} · ${business.id} · ${business.workspace}` : "None"}</p>
              <p className="mt-1 font-medium text-white">Next: {nextStep(state)}</p>
            </div>
          </div>
        </div>
      </header>

      <div className="mx-auto flex max-w-7xl flex-col gap-4 px-4 py-4 lg:flex-row">
        <nav className="flex flex-wrap gap-2 lg:w-56 lg:flex-col">
          {SCREENS.map((screen) => (
            <Button key={screen.id} variant={state.screen === screen.id ? "default" : "outline"} onClick={() => run("screen", { screen: screen.id })}>{screen.label}</Button>
          ))}
        </nav>

        <main className="min-w-0 flex-1 space-y-4">
          {state.notice ? (
            <div role="status" className={`rounded-lg border px-4 py-3 text-sm ${state.notice.kind === "block" ? "border-[#8c3a2f] bg-[#f8e8e4]" : "border-[#2f6b4f] bg-[#e7f2ea]"}`}>{state.notice.text}</div>
          ) : null}

          {state.experience === "guided" ? <Guided state={state} stage={stage} run={run} load={load} /> : <QuickStart load={load} />}

          {state.screen === "platform" ? <Platform state={state} run={run} /> : null}
          {state.screen === "customers" ? <Customers state={state} run={run} /> : null}
          {state.screen === "users" ? <Users state={state} run={run} /> : null}
          {state.screen === "templates" ? <Templates state={state} run={run} /> : null}
          {state.screen === "builder" ? <Builder state={state} run={run} query={query} setQuery={setQuery} coverage={coverage} setCoverage={setCoverage} /> : null}
          {state.screen === "workspace" ? <Workspace state={state} run={run} /> : null}
          {state.screen === "reports" ? <Reports state={state} run={run} /> : null}

          <section className="rounded-xl border border-[#d5e0db] bg-white p-4">
            <button className="text-sm font-medium" onClick={() => setChecksOpen((open) => !open)}>{checksOpen ? "Hide" : "Show"} exception checks</button>
            {checksOpen ? <ExceptionChecks state={state} run={run} /> : null}
          </section>
        </main>
      </div>

      <Dialog open={Boolean(state.evidenceKey)} onOpenChange={(open) => { if (!open) run("evidence", { key: "" }); }}>
        <DialogContent>
          <DialogHeader><DialogTitle>Evidence for this workflow</DialogTitle></DialogHeader>
          <EvidenceBody evidenceKey={state.evidenceKey} />
        </DialogContent>
      </Dialog>
    </div>
  );
}

function Guided({ state, stage, run, load }: { state: SimState; stage: (typeof STAGES)[number]; run: (action: string, payload?: Record<string, string>) => void; load: (name: string) => void }) {
  return (
    <section className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="text-lg font-semibold">Guided demonstration</h2>
        <Badge variant="outline">Stage {state.guideStage} of 7</Badge>
      </div>
      <ol className="mt-3 grid gap-2 md:grid-cols-7">
        {STAGES.map((item) => (
          <li key={item.n}>
            <button className={`w-full rounded-lg border px-2 py-2 text-left text-xs ${item.n === state.guideStage ? "border-[#0e7c66] bg-[#e7f4ef]" : "border-[#d5e0db]"}`} onClick={() => run("guide-stage", { stage: String(item.n) })}>
              <span className="block font-medium">{item.n}</span>
              {item.title}
            </button>
          </li>
        ))}
      </ol>
      <div className="mt-4 grid gap-2 text-sm md:grid-cols-2">
        <p><span className="font-medium">Start.</span> {stage.start}</p>
        <p><span className="font-medium">Current actor.</span> {ROLE_LABEL[state.role]}. Stage owner: {stage.actor}.</p>
        <p><span className="font-medium">Next handoff.</span> {stage.next}</p>
        <p><span className="font-medium">Decision.</span> {stage.decision}</p>
        <p><span className="font-medium">Recovery.</span> {stage.recovery}</p>
        <p><span className="font-medium">Successful end.</span> {stage.end}</p>
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        <Button data-testid="continue-handoff" onClick={() => {
          const handoff = guidedHandoff(state);
          if (!handoff) return;
          if (handoff.role) run("role", { role: handoff.role });
          if (handoff.screen) run("screen", { screen: handoff.screen });
          if (handoff.action !== "screen") run(handoff.action, handoff.payload);
          const nextStage = handoff.screen === "reports" ? 7 : handoff.screen === "workspace" ? 6 : handoff.screen === "builder" ? 5 : handoff.screen === "templates" ? 4 : handoff.screen === "users" ? 3 : handoff.screen === "customers" ? 2 : 1;
          run("guide-stage", { stage: String(nextStage) });
        }}>Continue: {guidedHandoff(state)?.label ?? "Journey complete"}</Button>
        <Button variant="outline" onClick={() => run("guide-stage", { stage: String(Math.min(7, state.guideStage + 1)) })}>Next stage</Button>
        <Button variant="outline" onClick={() => run("evidence", { key: stage.n <= 2 ? "saas" : stage.n === 3 ? "membership" : "attendance" })}>Open evidence</Button>
      </div>
      <QuickStart load={load} />
    </section>
  );
}

function QuickStart({ load }: { load: (name: string) => void }) {
  return (
    <div className="mt-3 flex flex-wrap gap-2">
      <Button variant="outline" data-testid="scenario-attendance" onClick={() => load("attendance")}>Attendance desk</Button>
      <Button variant="outline" data-testid="scenario-hotel" onClick={() => load("hotel")}>Hotel stay</Button>
      <Button variant="outline" data-testid="scenario-restaurant" onClick={() => load("restaurant")}>Restaurant service</Button>
      <Button variant="outline" data-testid="scenario-software" onClick={() => load("software")}>Software work</Button>
      <Button variant="outline" data-testid="scenario-two" onClick={() => load("two-attendance")}>Two attendance businesses</Button>
    </div>
  );
}

function Platform({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  return (
    <section className="space-y-4">
      <div className="rounded-xl border border-[#d5e0db] bg-white p-4">
        <h2 className="text-lg font-semibold">Platform Superadmin console</h2>
        <p className="mt-1 text-sm">Catalog {state.catalogPublished ? "Published" : "Draft"}. Customer administration cannot disable or restore a customer.</p>
        <div className="mt-3 flex flex-wrap gap-2">
          <Button data-testid="publish-catalog" onClick={() => run("publish-catalog")}>Publish catalog</Button>
          <Button variant="outline" onClick={() => run("offer-draft")}>Offer draft template</Button>
          <Button variant="outline" onClick={() => run("register-customer")}>Register Northline Holdings</Button>
          <Button variant="outline" onClick={() => run("invite-admin")}>Invite administrator</Button>
          <Button variant="destructive" onClick={() => run("disable-customer")}>Disable customer</Button>
          <Button variant="outline" onClick={() => run("restore-customer")}>Restore customer</Button>
          <Button variant="outline" onClick={() => run("evidence", { key: "saas" })}>Evidence</Button>
        </div>
      </div>
    </section>
  );
}

function Customers({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  return (
    <section className="space-y-4">
      <div className="rounded-xl border border-[#d5e0db] bg-white p-4 text-sm">
        <h2 className="text-lg font-semibold">Customer and company management</h2>
        <p className="mt-2">Customer: {state.customer?.name ?? "None"} · {state.customer?.status ?? "—"}</p>
        <p>Tenant: {state.customer?.tenantStatus ?? "—"}</p>
        <p>Company: {state.companyProfile || "Not saved"}</p>
        <p>Legal entity: {state.legalEntity || "Not recorded"}</p>
        <p>Branch: not a legal entity. A location belongs to a business unit.</p>
        <p>Location: {state.businesses.find((item) => item.id === state.currentBusinessId)?.location || "No business location yet"}</p>
        <p>Entitled modules: {state.entitlement.length}</p>
        <div className="mt-3 flex flex-wrap gap-2">
          <Button onClick={() => run("accept", { id: "amina" })}>Accept administrator invitation</Button>
          <Button variant="outline" onClick={() => run("save-company")}>Save company profile</Button>
          <Button variant="outline" onClick={() => run("create-branch-as-entity")}>Create branch as legal entity</Button>
          <Button variant="outline" onClick={() => run("evidence", { key: "company" })}>Evidence</Button>
        </div>
      </div>
      <div className="rounded-xl border border-[#d5e0db] bg-white p-4">
        <h3 className="font-semibold">Businesses</h3>
        <div className="mt-3 overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead><tr className="border-b"><th className="py-2">Business</th><th>ID</th><th>Type</th><th>Workspace</th></tr></thead>
            <tbody>
              {state.businesses.length === 0 ? <tr><td className="py-3" colSpan={4}>No business unit yet.</td></tr> : state.businesses.map((item) => (
                <tr key={item.id} className="border-b border-[#eef3f1]"><td className="py-2">{item.name}</td><td>{item.id}</td><td>{item.type}</td><td>{item.workspace}</td></tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="mt-3 grid gap-2 md:grid-cols-2">
          <Button onClick={() => run("create-business", { type: "attendance", name: "Northline Attendance Desk", location: "Dhaka desk" })}>Create attendance business</Button>
          <Button variant="outline" onClick={() => run("create-business", { type: "attendance", name: "Northline Night Desk", location: "Uttara desk" })}>Create second attendance business</Button>
          <Button variant="outline" onClick={() => run("create-business", { type: "hotel", name: "Northline Hotel", location: "Gulshan property" })}>Create hotel business</Button>
          <Button variant="outline" onClick={() => run("create-business", { type: "restaurant", name: "Northline Kitchen", location: "Banani outlet" })}>Create restaurant business</Button>
          <Button variant="outline" onClick={() => run("create-business", { type: "software", name: "Northline Software", location: "Dhaka studio" })}>Create software business</Button>
          <Button variant="outline" onClick={() => run("create-business", { type: "workforce", name: "Northline Leave Office", location: "Dhaka desk" })}>Create leave business</Button>
          <Button variant="outline" onClick={() => run("create-business", { type: "", name: "Missing type" })}>Create business without type</Button>
        </div>
      </div>
    </section>
  );
}

function Users({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  return (
    <section className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <h2 className="text-lg font-semibold">User invitation and activation</h2>
      <p className="mt-1 text-sm">Invitation creates membership. Role assignment does not. Current business: {business?.name ?? "None"}.</p>
      <div className="mt-3 space-y-2">
        {state.people.filter((person) => person.id !== "nabila").map((person) => (
          <article key={person.id} className="rounded-lg border border-[#e4eeea] p-3 text-sm">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <p className="font-medium">{person.name}</p>
                <p>{person.title} · Account {person.account} · Tenant {person.tenantMember ? "member" : "not a member"}</p>
                <p>Businesses: {person.businessIds.join(", ") || "None"} · Workspace: {business ? person.workspaceMembership[business.id] ?? "none" : "—"} · Roles: {business ? (person.roles[business.id] ?? []).join(", ") || "none" : "—"}</p>
              </div>
              <div className="flex flex-wrap gap-2">
                <Button size="sm" variant="outline" onClick={() => run("invite-employee", { id: person.id })}>Invite to business</Button>
                <Button size="sm" variant="outline" onClick={() => run("accept", { id: person.id })}>Accept invitation</Button>
                <Button size="sm" variant="outline" onClick={() => run("assign-role", { id: person.id, role: roleFor(person.id) })}>Assign operating role</Button>
                <Button size="sm" variant="outline" onClick={() => run("suspend", { id: person.id })}>Suspend</Button>
                <Button size="sm" variant="outline" onClick={() => run("restore-account", { id: person.id })}>Restore account</Button>
              </div>
            </div>
          </article>
        ))}
      </div>
      <Button className="mt-3" variant="outline" onClick={() => run("evidence", { key: "membership" })}>Evidence</Button>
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

function Templates({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  return (
    <section className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <h2 className="text-lg font-semibold">Workspace template management</h2>
      <div className="mt-3 grid gap-3 md:grid-cols-2">
        {TEMPLATES.map((template) => (
          <article key={template.id} className="rounded-lg border border-[#e4eeea] p-3 text-sm">
            <div className="flex items-center justify-between gap-2">
              <p className="font-medium">{template.name}</p>
              <Badge variant="outline">{state.templates[template.id]}</Badge>
            </div>
            <p className="mt-1">{template.modules.map(moduleName).join(", ")}</p>
            <div className="mt-2 flex flex-wrap gap-2">
              <Button size="sm" variant="outline" onClick={() => run("publish-template", { id: template.id })}>Publish</Button>
              <Button size="sm" onClick={() => run("preview-template", { id: template.id })}>Preview on current business</Button>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}

function Builder({ state, run, query, setQuery, coverage, setCoverage }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void; query: string; setQuery: (value: string) => void; coverage: string; setCoverage: (value: string) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const results = useMemo(() => searchCatalog(query, coverage), [query, coverage]);
  return (
    <section className="space-y-4">
      <div className="rounded-xl border border-[#d5e0db] bg-white p-4 text-sm">
        <h2 className="text-lg font-semibold">Configurable management solution builder</h2>
        <p className="mt-1">Industry template or blank start, then solution bundle, modules, eligible submodules, dependencies, master data, policies, roles, readiness, and activation.</p>
        <p className="mt-2">Commercial entitlement: {state.entitlement.length} modules. Business activation: {business?.workspace ?? "none"}. Submodule activation: {business?.submodules.length ?? 0}. These are separate from membership and employee permission.</p>
        {!business ? <p className="mt-2">Select or create a business first.</p> : (
          <div className="mt-3 space-y-3">
            <p>{business.name} · {business.id} · {business.workspace}</p>
            <div className="flex flex-wrap gap-2">
              <Button variant="outline" onClick={() => run("empty-start")}>Blank start</Button>
              {BUNDLES.map((bundle) => (
                <Button key={bundle.id} variant="outline" onClick={() => run("apply-bundle", { modules: bundle.modules.join(",") })}>{bundle.name}</Button>
              ))}
            </div>
            <div className="grid gap-2 md:grid-cols-2">
              {MODULES.filter((item) => item.kind === "business").map((mod) => (
                <button key={mod.id} className={`rounded-lg border px-3 py-2 text-left ${business.selected.includes(mod.id) ? "border-[#0e7c66] bg-[#e7f4ef]" : "border-[#d5e0db]"}`} onClick={() => run("toggle-module", { id: mod.id })}>
                  <span className="font-medium">{mod.id} {mod.name}</span>
                  <span className="block text-xs">{mod.entitled && state.entitlement.includes(mod.id) ? "Entitled" : "Not entitled"} · {CANONICAL.modules.find((item) => item.id === mod.id)?.coverage}</span>
                </button>
              ))}
            </div>
            <div>
              <p className="font-medium">Eligible submodules</p>
              <div className="mt-2 flex flex-wrap gap-2">
                {business.selected.flatMap((moduleId) => submodulesFor(moduleId).filter((item) => item.coverage === "interactive" || item.coverage === "future")).map((sub) => (
                  <Button key={sub.id} size="sm" variant={business.selectedSubmodules.includes(sub.id) ? "default" : "outline"} onClick={() => run("toggle-submodule", { id: sub.id })}>
                    {sub.id} {sub.name}{(MANDATORY_SUBMODULES[sub.moduleId] ?? []).includes(sub.id) ? " · mandatory" : ""}
                  </Button>
                ))}
              </div>
            </div>
            <div className="flex flex-wrap gap-2">
              <Button variant="outline" onClick={() => run("master-data", { field: "employee" })}>Add minimum employee record</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "property" })}>Add property</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "rooms" })}>Add room list</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "outlet" })}>Add outlet</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "menu" })}>Add menu item</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "storeroom" })}>Add storeroom</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "inspection", value: "yes" })}>Require inspection</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "arrival", value: "continue" })}>Allow not-ready arrival</Button>
              <Button variant="outline" onClick={() => run("master-data", { field: "arrival", value: "block" })}>Block not-ready arrival</Button>
              <Button variant="outline" onClick={() => run("check-readiness")}>Check readiness</Button>
              <Button onClick={() => run("activate-workspace")}>Activate workspace</Button>
              <Button variant="outline" onClick={() => run("add-module", { id: "MOD-032" })}>Add Leave to attendance business</Button>
              <Button variant="outline" onClick={() => run("deactivate-attendance")}>Deactivate attendance</Button>
            </div>
            <p>Dependencies are checked at readiness. Front desk needs reservations and rooms. Leave needs the employee record. Policies remain provisional where a decision is open.</p>
          </div>
        )}
      </div>
      <div className="rounded-xl border border-[#d5e0db] bg-white p-4">
        <h3 className="font-semibold">Canonical catalog</h3>
        <p className="text-sm">59 modules, 86 submodules, and 443 features. Search loads records from the existing canonical identifiers.</p>
        <div className="mt-3 flex flex-wrap gap-2">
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
        <CatalogList title="Modules" rows={results.modules} />
        <CatalogList title="Submodules" rows={results.submodules} />
        <CatalogList title="Features" rows={results.features} />
      </div>
    </section>
  );
}

function CatalogList({ title, rows }: { title: string; rows: { id: string; name: string; coverage: string }[] }) {
  return (
    <div className="mt-3">
      <p className="text-sm font-medium">{title}</p>
      <ul className="mt-1 max-h-40 overflow-auto text-sm">
        {rows.map((row) => <li key={row.id}>{row.id} · {row.name} · {row.coverage}</li>)}
      </ul>
    </div>
  );
}

function Workspace({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  if (!business) return <p className="rounded-xl border bg-white p-4 text-sm">No business is selected.</p>;
  if (!canReadBusiness(state, business.id)) {
    return <p className="rounded-xl border border-[#8c3a2f] bg-[#f8e8e4] p-4 text-sm">Workspace membership failed. These records are not visible to the current actor.</p>;
  }
  const ops = currentOps(state);
  if (!ops) return null;
  return (
    <section className="space-y-4">
      <div className="rounded-xl border border-[#d5e0db] bg-[#102820] p-4 text-white">
        <p className="text-xs uppercase tracking-[0.14em] text-[#b7d4c8]">Business workspace</p>
        <h2 className="text-xl font-semibold">{business.name}</h2>
        <p className="text-sm">{business.id} · {business.type} · {business.location} · {business.workspace}</p>
        <p className="text-sm">Active modules: {business.modules.join(", ") || "None"}</p>
        {business.inactiveModules.length ? <p className="text-sm">Deactivated, history retained: {business.inactiveModules.join(", ")}</p> : null}
      </div>
      {business.type === "attendance" || business.modules.includes("MOD-031") || business.inactiveModules.includes("MOD-031") ? <AttendanceBoard state={state} run={run} /> : null}
      {business.type === "workforce" || business.modules.includes("MOD-032") ? <LeaveBoard state={state} run={run} /> : null}
      {business.type === "hotel" ? <HotelBoard state={state} run={run} /> : null}
      {business.type === "restaurant" ? <RestaurantBoard state={state} run={run} /> : null}
      {business.type === "software" ? <SoftwareBoard state={state} run={run} /> : null}
    </section>
  );
}

function AttendanceBoard({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const ops = currentOps(state);
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  if (!ops || !business) return null;
  const historical = business.inactiveModules.includes("MOD-031");
  return (
    <article className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h3 className="font-semibold">Attendance</h3>
        <Button size="sm" variant="outline" onClick={() => run("evidence", { key: "attendance" })}>Evidence</Button>
      </div>
      <div className="mt-3 grid gap-2 sm:grid-cols-3">
        <div className="rounded-lg bg-[#f3f6f4] p-3 text-sm"><p className="text-xs text-[#4d635b]">Clock in</p><p className="text-lg font-semibold">{ops.attendance.clockIn ?? "—"}</p></div>
        <div className="rounded-lg bg-[#f3f6f4] p-3 text-sm"><p className="text-xs text-[#4d635b]">Clock out</p><p className="text-lg font-semibold">{ops.attendance.clockOut ?? "—"}</p></div>
        <div className="rounded-lg bg-[#f3f6f4] p-3 text-sm"><p className="text-xs text-[#4d635b]">Timesheet</p><p className="text-lg font-semibold">{ops.attendance.timesheet}</p></div>
      </div>
      <p className="mt-2 text-sm">{historical ? "Historical record. New clocking is stopped." : "Today’s time card for this business only."}</p>
      {ops.attendance.exception ? <p className="mt-2 text-sm text-[#8c3a2f]">{ops.attendance.exception}</p> : null}
      {state.role === "employee" && !historical ? (
        <div className="mt-3 flex flex-wrap gap-2">
          <Button data-testid="clock-in" onClick={() => run("clock-in")}>Clock in</Button>
          <Button variant="outline" onClick={() => run("clock-out")}>Clock out</Button>
          {ops.attendance.exception ? <Button variant="outline" onClick={() => run("correct-exception")}>Correct exception</Button> : null}
        </div>
      ) : null}
      {state.role === "approver" && ops.attendance.timesheet === "needs-review" ? <Button className="mt-3" onClick={() => run("approve-time")}>Approve timesheet</Button> : null}
    </article>
  );
}

function LeaveBoard({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const ops = currentOps(state);
  if (!ops) return null;
  return (
    <article className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <div className="flex justify-between"><h3 className="font-semibold">Leave</h3><Button size="sm" variant="outline" onClick={() => run("evidence", { key: "leave" })}>Evidence</Button></div>
      <p className="mt-2 text-sm">Request status: {ops.leave.status}. Shift decision: {ops.leave.shiftDecision}. WFM-DEC-004 remains open.</p>
      {state.role === "employee" ? <Button className="mt-3" onClick={() => run("request-leave")}>Request leave</Button> : null}
      {state.role === "approver" ? (
        <div className="mt-3 flex flex-wrap gap-2">
          <Button onClick={() => run("decide-leave", { decision: "approve" })}>Approve leave</Button>
          <Button variant="outline" onClick={() => run("decide-leave", { decision: "decline" })}>Decline leave</Button>
          <Button variant="outline" onClick={() => run("shift-decision", { replacement: "farhan" })}>Cover shift</Button>
        </div>
      ) : null}
    </article>
  );
}

function HotelBoard({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const ops = currentOps(state);
  if (!ops) return null;
  const hotel = ops.hotel;
  return (
    <article className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <div className="flex justify-between"><h3 className="font-semibold">Hotel operations</h3><Button size="sm" variant="outline" onClick={() => run("evidence", { key: "hotel" })}>Evidence</Button></div>
      <div className="mt-3 grid gap-3 md:grid-cols-2">
        <div className="rounded-lg border p-3 text-sm">
          <p className="font-medium">Stay</p>
          <p>{hotel.guest || "No guest"} · {hotel.reservation}</p>
          <p>Room {hotel.room || "Unassigned"}</p>
          <p className="mt-2 inline-flex rounded-full bg-[#e7f4ef] px-2 py-1 text-xs">Room state: {hotel.roomState}</p>
          <p className="mt-2 text-xs">{state.businesses.find((item) => item.id === state.currentBusinessId)?.inspectionRequired ? "Inspection is required before release on this demonstration. HRS-DEC-003 remains open." : "Inspection is off for this property. HRS-DEC-003 remains open."}</p>
          {hotel.arrivalBlocked ? <p className="text-[#8c3a2f]">{hotel.arrivalBlocked}</p> : null}
        </div>
        <div className="rounded-lg border p-3 text-sm">
          <p className="font-medium">Maintenance</p>
          <p>{ops.maintenance.status}</p>
        </div>
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        {state.role === "frontDesk" && hotel.reservation === "none" ? <Button onClick={() => run("reserve")}>Create reservation</Button> : null}
        {state.role === "frontDesk" && hotel.reservation === "confirmed" && !hotel.room ? <Button onClick={() => run("assign-room")}>Assign room 204</Button> : null}
        {state.role === "frontDesk" && hotel.reservation === "confirmed" && hotel.room ? <Button onClick={() => run("check-in")}>Check in</Button> : null}
        {state.role === "frontDesk" && hotel.reservation === "checked-in" ? <Button onClick={() => run("checkout")}>Check out</Button> : null}
        {state.role === "housekeeper" && hotel.roomState === "dirty" ? <Button onClick={() => run("clean-room")}>Mark room cleaned</Button> : null}
        {state.role === "inspector" ? <Button onClick={() => run("inspect-room", { result: "pass" })}>Pass inspection</Button> : null}
        {state.role === "inspector" ? <Button variant="outline" onClick={() => run("inspect-room", { result: "fail" })}>Fail inspection</Button> : null}
        {(state.role === "housekeeper" || state.role === "frontDesk") && (hotel.roomState === "clean" || hotel.roomState === "inspected") ? <Button onClick={() => run("release-room")}>Release room</Button> : null}
        {state.role === "frontDesk" ? <Button variant="outline" onClick={() => run("open-maintenance")}>Open room restriction</Button> : null}
        {state.role === "frontDesk" && ops.maintenance.status === "restricted" ? <Button variant="outline" onClick={() => run("complete-maintenance")}>Mark work complete</Button> : null}
        {state.role === "frontDesk" && ops.maintenance.status === "complete" ? <Button variant="outline" onClick={() => run("verify-maintenance")}>Verify restoration</Button> : null}
        {state.role === "frontDesk" && ops.maintenance.status === "complete" ? <Button variant="outline" onClick={() => run("verify-maintenance", { result: "fail" })}>Fail verification</Button> : null}
      </div>
    </article>
  );
}

function RestaurantBoard({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const ops = currentOps(state);
  if (!ops) return null;
  const check = ops.checks.at(-1);
  return (
    <article className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <div className="flex justify-between"><h3 className="font-semibold">Restaurant service</h3><Button size="sm" variant="outline" onClick={() => run("evidence", { key: "restaurant" })}>Evidence</Button></div>
      <div className="mt-3 rounded-lg border p-3 text-sm">
        <p className="font-medium">{check ? check.id : "No check"}</p>
        <p>{check ? `${check.item} · ${check.status}` : "Open a check to start service."}</p>
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        {state.role === "server" && (!check || check.status === "closed") ? <Button onClick={() => run("open-check")}>Open check</Button> : null}
        {state.role === "server" && check?.status === "open" ? <Button onClick={() => run("send-check")}>Send to kitchen</Button> : null}
        {state.role === "kitchen" && check?.status === "sent" ? <Button onClick={() => run("prepare-item")}>Mark prepared</Button> : null}
        {state.role === "server" && check && check.status !== "closed" && check.status !== "paid" ? <Button onClick={() => run("pay-check")}>Take payment</Button> : null}
        {state.role === "server" && check && check.status !== "closed" ? <Button variant="outline" onClick={() => run("fail-payment")}>Record failed payment</Button> : null}
        {state.role === "server" && check?.status === "paid" ? <Button onClick={() => run("close-check")}>Close check</Button> : null}
      </div>
      <div className="mt-4 text-sm">
        <p>Stock on hand {ops.stock.onHand}. Order {ops.stock.order}. Counted {ops.stock.counted ? "yes" : "no"}.</p>
        <div className="mt-2 flex flex-wrap gap-2">
          {state.role === "stock" ? <Button variant="outline" onClick={() => run("count-stock")}>Count stock</Button> : null}
          {state.role === "buyer" ? <Button variant="outline" onClick={() => run("confirm-order")}>Confirm purchase</Button> : null}
          {state.role === "buyer" || state.role === "stock" ? <Button variant="outline" onClick={() => run("receive-order")}>Receive goods</Button> : null}
        </div>
      </div>
    </article>
  );
}

function SoftwareBoard({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const ops = currentOps(state);
  if (!ops) return null;
  return (
    <article className="rounded-xl border border-[#d5e0db] bg-white p-4">
      <div className="flex justify-between"><h3 className="font-semibold">Assigned work</h3><Button size="sm" variant="outline" onClick={() => run("evidence", { key: "task" })}>Evidence</Button></div>
      <ul className="mt-3 space-y-2 text-sm">
        {ops.tasks.length === 0 ? <li>No task has been created.</li> : ops.tasks.map((task) => (
          <li key={task.id} className="rounded-lg border p-3">{task.title} · {task.status} · {task.assignee || "Unassigned"}</li>
        ))}
      </ul>
      <div className="mt-3 flex flex-wrap gap-2">
        {state.role === "manager" || state.role === "approver" ? <Button onClick={() => run("create-task")}>Create task</Button> : null}
        {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("assign-task", { assignee: "sohana" })}>Assign to Sohana Akter</Button> : null}
        {state.role === "employee" ? <Button onClick={() => run("complete-task")}>Complete assigned task</Button> : null}
      </div>
      <p className="mt-3 text-sm">Workflow definition v{ops.workflow.definitionVersion}. Instance {ops.workflow.instanceStatus}{ops.workflow.instanceVersion ? ` on v${ops.workflow.instanceVersion}` : ""}.</p>
      <div className="mt-2 flex flex-wrap gap-2">
        {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("publish-workflow")}>Publish workflow</Button> : null}
        {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("start-workflow")}>Start workflow</Button> : null}
        {state.role === "manager" || state.role === "approver" ? <Button variant="outline" onClick={() => run("edit-workflow")}>Change definition</Button> : null}
        {state.role === "employee" || state.role === "manager" ? <Button variant="outline" onClick={() => run("advance-workflow")}>Complete instance</Button> : null}
      </div>
    </article>
  );
}

function Reports({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const ops = business ? state.operations[business.id] : null;
  const audit = visibleAudit(state);
  return (
    <section className="space-y-4">
      <div className="rounded-xl border border-[#d5e0db] bg-white p-4 text-sm">
        <h2 className="text-lg font-semibold">Reporting and audit</h2>
        {!business ? <p className="mt-2">Select a business to see its records.</p> : !canReadBusiness(state, business.id) ? <p className="mt-2">These records are not visible to the current actor.</p> : (
          <div className="mt-2 space-y-1">
            <p>{business.name} · {business.id}</p>
            {business.type === "attendance" ? <p>Attendance {ops?.attendance.timesheet ?? "none"} · In {ops?.attendance.clockIn ?? "—"} · Out {ops?.attendance.clockOut ?? "—"}</p> : null}
            {business.type === "workforce" || business.modules.includes("MOD-032") ? <p>Leave {ops?.leave.status ?? "none"}</p> : null}
            {business.type === "software" ? <p>Tasks {ops?.tasks.length ?? 0} · Workflow {ops?.workflow.instanceStatus ?? "none"}</p> : null}
            {business.type === "hotel" ? <p>Stay {ops?.hotel.reservation ?? "none"} · Room {ops?.hotel.roomState ?? "—"} · Maintenance {ops?.maintenance.status ?? "none"}</p> : null}
            {business.type === "restaurant" ? <p>Checks {ops?.checks.length ?? 0} · Stock {ops?.stock.onHand ?? "—"} · Order {ops?.stock.order ?? "none"}</p> : null}
          </div>
        )}
        <Button className="mt-3" variant="outline" onClick={() => run("evidence", { key: "add-module" })}>Add-module evidence</Button>
      </div>
      <div className="rounded-xl border border-[#d5e0db] bg-white p-4">
        <h3 className="font-semibold">Audit</h3>
        <ul className="mt-2 max-h-72 space-y-1 overflow-auto text-sm">
          {audit.map((entry) => <li key={entry.id}>{entry.businessId ?? "Platform"} · {entry.text}</li>)}
        </ul>
      </div>
    </section>
  );
}

function ExceptionChecks({ state, run }: { state: SimState; run: (action: string, payload?: Record<string, string>) => void }) {
  return (
    <div className="mt-3 flex flex-wrap gap-2">
      <Button size="sm" variant="outline" onClick={() => run("create-business", { type: "", name: "Missing type" })}>Missing business type</Button>
      <Button size="sm" variant="outline" onClick={() => run("offer-draft")}>Offer draft</Button>
      <Button size="sm" variant="outline" onClick={() => run("decide-leave", { decision: "approve" })}>Approve leave with no request</Button>
      <Button size="sm" variant="outline" onClick={() => run("assign-task", { assignee: "outsider" })}>Assign ineligible task</Button>
      <Button size="sm" variant="outline" onClick={() => run("inspect-room", { result: "pass" })}>Inspect before clean</Button>
      <Button size="sm" variant="outline" onClick={() => run("release-room")}>Release early</Button>
      <Button size="sm" variant="outline" onClick={() => run("pay-check")}>Pay without check</Button>
      <Button size="sm" variant="outline" onClick={() => run("close-check")}>Close without check</Button>
      <Button size="sm" variant="outline" onClick={() => run("disable-customer")}>Disable customer as current actor</Button>
      <Button size="sm" variant="outline" onClick={() => run("assign-role", { id: "outsider", role: "employee" })}>Assign role without membership</Button>
      <Button size="sm" variant="outline" onClick={() => run("cross-business")}>Cross-business access</Button>
      <Button size="sm" variant="outline" onClick={() => run("room-charge")}>Cross-business room charge</Button>
      <Button size="sm" variant="outline" onClick={() => run("clock-out")}>Clock out without clock-in</Button>
      <p className="w-full text-xs">Current actor {ROLE_LABEL[state.role]}. These checks stay off the happy path.</p>
    </div>
  );
}

function EvidenceBody({ evidenceKey }: { evidenceKey: string | null }) {
  const record = evidenceKey ? evidenceFor(evidenceKey) : null;
  if (!record) return <p className="text-sm">No evidence record is selected.</p>;
  return (
    <div className="space-y-2 text-sm">
      <p className="font-medium">{record.workflow}</p>
      <p>{record.competitor}. {record.sourceTitle}</p>
      {record.sourceUrl ? <a className="underline" href={record.sourceUrl} target="_blank" rel="noreferrer">{record.sourceUrl}</a> : null}
      <p>{record.claim}</p>
      <p>{record.verification === "verified official source" ? "Supported by the recorded official source." : "This workzenX response is a proposal. It is not claimed as competitor-verified."}</p>
      <p>Modules {record.modules.join(", ") || "—"}. Submodules {record.submodules.join(", ") || "—"}. Features {record.features.join(", ") || "—"}.</p>
      <p>{record.proposal}</p>
      <p>Open decisions: {record.decisions.join(", ") || "None named for this step"}.</p>
      <p className="text-xs">{EVIDENCE.length} workflow evidence records are available from the operational screens.</p>
    </div>
  );
}
