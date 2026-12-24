import { useState } from "react";
import { Alert, Button, Card, Checkbox, Descriptions, Form, Input, Modal, Select, Space, Steps, Timeline } from "antd";
import { BUNDLES, MODULES, ROLE_LABEL, TEMPLATES, moduleName, searchCatalog, submodulesFor } from "./sim/catalog";
import { businessDataset } from "./sim/connected";
import { canReadBusiness, currentOps, visibleAudit } from "./sim/engine";
import { EVIDENCE } from "./sim/evidence";
import type { Role, SimState } from "./sim/types";
import { Metric, PageHead, RecordTable, StatusTag } from "./ui";

type Run = (action: string, payload?: Record<string, string>) => void;

const ROLES = Object.keys(ROLE_LABEL) as Role[];

export function HomeScreen({ state, load, onOpen }: { state: SimState; load: (name: string) => void; onOpen: (view: string) => void }) {
  return (
    <section>
      <PageHead title="Workspaces" subtitle="Fictional demonstration data. Open a ready scenario, or start the guided customer journey." />
      <div className="card-grid">
        {[
          ["holdings", "Northline Holdings", "Hotel, kitchen, software, and attendance"],
          ["harbor", "Harbor Group", "Second fictional tenant loaded as the active demonstration tenant"],
          ["hotel", "Hotel stay", "Rooms, housekeeping, and maintenance"],
          ["restaurant", "Restaurant service", "Checks, kitchen, stock, and purchasing"],
          ["software", "Software delivery", "Projects, tasks, and workflows"],
          ["attendance", "Attendance desk", "Clocking, approval, and payroll handoff"],
          ["onboarding", "New customer journey", "Start from an unpublished catalog"],
        ].map(([id, title, detail]) => (
          <Card key={id} title={title} extra={<Button type="link" onClick={() => load(id)}>Load</Button>}>
            <p>{detail}</p>
          </Card>
        ))}
      </div>
      <Space wrap>
        <Button onClick={() => onOpen("catalog")}>Open catalog</Button>
        <Button onClick={() => onOpen("reports")}>Open activity</Button>
      </Space>
      <p className="muted">{state.customer ? `${state.customer.name} is the current demonstration tenant.` : "No customer is registered in this session."}</p>
    </section>
  );
}

export function PlatformScreen({ state, run }: { state: SimState; run: Run }) {
  if (state.role !== "superadmin") return <Alert type="error" showIcon message="Platform administration belongs to the Platform Superadmin." />;
  const [open, setOpen] = useState(false);
  const [form] = Form.useForm<{ name: string; contact: string }>();
  return (
    <section>
      <PageHead
        title="SaaS configuration"
        subtitle="Platform Superadmin actions. Customer administration is a separate role."
        extra={
          <Space wrap>
            <Button type="primary" onClick={() => run("publish-catalog")}>Publish catalog</Button>
            <Button onClick={() => setOpen(true)}>Register customer</Button>
            <Button onClick={() => run("invite-admin")}>Invite administrator</Button>
            <Button onClick={() => run("disable-customer")}>Disable customer</Button>
            <Button onClick={() => run("restore-customer")}>Restore customer</Button>
          </Space>
        }
      />
      <div className="metric-row">
        <Metric label="Catalog" value={state.catalogPublished ? "Published" : "Draft"} />
        <Metric label="Customer" value={state.customer?.name ?? "None"} hint={state.customer ? `${state.customer.status} · ${state.customer.tenantStatus}` : "Not provisioned"} />
        <Metric label="Entitled modules" value={String(state.entitlement.length)} />
      </div>
      <Alert type="info" showIcon message="Prototype assumption" description="Registration provisions one active demonstration tenant. Scenario loading replaces that tenant. This is not a production tenancy model." />
      <Modal title="Register customer" open={open} onCancel={() => setOpen(false)} onOk={() => form.submit()} okText="Register">
        <Form form={form} layout="vertical" initialValues={{ name: "Northline Holdings", contact: "Amina Rahman" }} onFinish={(values) => { run("register-customer", values); setOpen(false); }}>
          <Form.Item name="name" label="Customer name" rules={[{ required: true, min: 3, message: "Enter a customer name of at least three characters." }]}><Input /></Form.Item>
          <Form.Item name="contact" label="Primary contact" rules={[{ required: true, message: "Enter the primary contact." }]}><Input /></Form.Item>
        </Form>
      </Modal>
    </section>
  );
}

export function CatalogScreen() {
  const [query, setQuery] = useState("");
  const [coverage, setCoverage] = useState("all");
  const results = searchCatalog(query, coverage);
  return (
    <section>
      <PageHead title="Canonical catalog" subtitle="59 modules, 86 submodules, 443 features. Coverage classes stay labeled." />
      <div className="table-tools">
        <Input aria-label="Catalog search" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search ID or name" />
        <Select value={coverage} onChange={setCoverage} options={["all", "interactive", "documentation-only", "research backlog", "future", "decision-blocked"].map((value) => ({ value, label: value }))} />
      </div>
      <RecordTable empty="No catalog records match." rows={results.modules.map((row) => ({ id: row.id, name: row.name, status: row.coverage }))} columns={[{ key: "id", title: "ID" }, { key: "name", title: "Module" }, { key: "status", title: "Coverage" }]} />
      <RecordTable empty="No submodules match." rows={results.submodules.map((row) => ({ id: row.id, name: row.name, status: row.coverage }))} columns={[{ key: "id", title: "ID" }, { key: "name", title: "Submodule" }, { key: "status", title: "Coverage" }]} />
      <RecordTable empty="No features match." rows={results.features.map((row) => ({ id: row.id, name: row.name, status: row.coverage }))} columns={[{ key: "id", title: "ID" }, { key: "name", title: "Feature" }, { key: "status", title: "Coverage" }]} />
    </section>
  );
}

export function TemplateScreen({ state, run }: { state: SimState; run: Run }) {
  const [preview, setPreview] = useState<string | null>(null);
  const template = TEMPLATES.find((item) => item.id === preview);
  return (
    <section>
      <PageHead title="Workspace templates" subtitle="A draft template cannot be selected. Preview does not activate a workspace." />
      <div className="card-grid">
        {TEMPLATES.map((item) => (
          <Card key={item.id} title={item.name} extra={<StatusTag value={state.templates[item.id] ?? "draft"} />}>
            <p>{item.modules.map(moduleName).join(", ")}</p>
            <Space wrap>
              <Button onClick={() => setPreview(item.id)}>Preview</Button>
              <Button onClick={() => run("publish-template", { id: item.id })}>Publish</Button>
              <Button onClick={() => run("preview-template", { id: item.id })}>Select for current business</Button>
            </Space>
          </Card>
        ))}
      </div>
      <Modal title={template?.name ?? "Template preview"} open={Boolean(template)} onCancel={() => setPreview(null)} footer={null}>
        {template ? (
          <Descriptions column={1} size="small">
            <Descriptions.Item label="Business type">{template.type}</Descriptions.Item>
            <Descriptions.Item label="Modules">{template.modules.join(", ")}</Descriptions.Item>
            <Descriptions.Item label="Submodules">{template.submodules.join(", ")}</Descriptions.Item>
            <Descriptions.Item label="Publication">{state.templates[template.id]}</Descriptions.Item>
          </Descriptions>
        ) : null}
      </Modal>
    </section>
  );
}

export function OrganizationScreen({ state, run }: { state: SimState; run: Run }) {
  return (
    <section>
      <PageHead title="Company setup" subtitle="Company, legal entity, and businesses remain separate records." extra={<Button type="primary" onClick={() => run("save-company")}>Save company profile</Button>} />
      <Descriptions bordered column={1} size="small">
        <Descriptions.Item label="Customer">{state.customer?.name ?? "Not registered"}</Descriptions.Item>
        <Descriptions.Item label="Tenant status">{state.customer?.tenantStatus ?? "None"}</Descriptions.Item>
        <Descriptions.Item label="Company profile">{state.companyProfile || "Not saved"}</Descriptions.Item>
        <Descriptions.Item label="Legal entity">{state.legalEntity || "Not recorded"}</Descriptions.Item>
      </Descriptions>
      <Button style={{ marginTop: 16 }} onClick={() => run("create-branch-as-entity")}>Try to create a branch as a legal entity</Button>
    </section>
  );
}

export function UnitsScreen({ state, run, onOpen }: { state: SimState; run: Run; onOpen: (id: string) => void }) {
  const [open, setOpen] = useState(false);
  const [form] = Form.useForm<{ name: string; type: string; location: string }>();
  return (
    <section>
      <PageHead title="Business units" subtitle="Each business has its own workspace, modules, and membership." extra={<Button type="primary" onClick={() => setOpen(true)}>Create business</Button>} />
      <RecordTable
        empty="No business has been created."
        rows={state.businesses.map((item) => ({ id: item.id, name: item.name, type: item.type || "unset", location: item.location, status: item.workspace }))}
        columns={[{ key: "name", title: "Business" }, { key: "type", title: "Type" }, { key: "location", title: "Location" }, { key: "status", title: "Workspace" }]}
        onOpen={(row) => onOpen(row.id)}
      />
      <Modal title="Create business" open={open} onCancel={() => setOpen(false)} onOk={() => form.submit()} okText="Create">
        <Form form={form} layout="vertical" initialValues={{ type: "hotel", location: "Dhaka" }} onFinish={(values) => { run("create-business", values); setOpen(false); }}>
          <Form.Item name="name" label="Business name" rules={[{ required: true, message: "Enter a business name." }]}><Input /></Form.Item>
          <Form.Item name="type" label="Business type" rules={[{ required: true, message: "Select a business type." }]}>
            <Select options={["hotel", "restaurant", "software", "attendance", "workforce"].map((value) => ({ value, label: value }))} />
          </Form.Item>
          <Form.Item name="location" label="Location" rules={[{ required: true, message: "Enter a location." }]}><Input /></Form.Item>
        </Form>
      </Modal>
    </section>
  );
}

export function PeopleScreen({ state, run }: { state: SimState; run: Run }) {
  if (state.role !== "superadmin" && state.role !== "tenantAdmin" && state.role !== "businessAdmin") {
    return <Alert type="error" showIcon message="People administration is not available for this role." />;
  }
  const actor = state.people.find((person) => person.id === (state.role === "superadmin" ? "nabila" : "amina"));
  if (!actor || actor.account !== "active") return <Alert type="error" showIcon message="Account activation failed. A suspended or inactive account cannot open people records." />;
  if (state.customer?.status === "disabled" && state.role !== "superadmin") return <Alert type="error" showIcon message="Customer account is Disabled. Setup and operation stop. Records remain." />;
  return (
    <section>
      <PageHead title="People and activation" subtitle="Invitation, account activation, membership, and role assignment are separate steps." />
      <RecordTable
        empty="No people."
        rows={state.people.map((person) => ({ id: person.id, name: person.name, title: person.title, status: person.account, membership: person.tenantMember ? "tenant member" : "not a member" }))}
        columns={[{ key: "name", title: "Name" }, { key: "title", title: "Title" }, { key: "status", title: "Account" }, { key: "membership", title: "Tenant" }]}
      />
      <Space wrap style={{ marginTop: 12 }}>
        {state.people.filter((person) => person.id !== "nabila").map((person) => (
          <Button key={person.id} onClick={() => run("invite-employee", { id: person.id })}>Invite {person.name}</Button>
        ))}
      </Space>
      <Space wrap style={{ marginTop: 8 }}>
        {state.people.filter((person) => person.account === "invited").map((person) => (
          <Button key={person.id} type="primary" onClick={() => run("accept", { id: person.id })}>Activate {person.name}</Button>
        ))}
        {state.people.filter((person) => person.account === "active" && person.id !== "nabila").slice(0, 4).map((person) => (
          <Button key={`suspend-${person.id}`} onClick={() => run("suspend", { id: person.id })}>Suspend {person.name}</Button>
        ))}
        {state.people.filter((person) => person.account === "suspended").map((person) => (
          <Button key={`restore-${person.id}`} onClick={() => run("restore-account", { id: person.id })}>Restore {person.name}</Button>
        ))}
      </Space>
    </section>
  );
}

export function RolesScreen({ state, run }: { state: SimState; run: Run }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  return (
    <section>
      <PageHead title="Roles and permissions" subtitle={business ? `Assignments apply to ${business.name} only.` : "Select a business first."} />
      <RecordTable
        empty="No membership on this business."
        rows={state.people.filter((person) => business && person.businessIds.includes(business.id)).map((person) => ({
          id: person.id,
          name: person.name,
          status: person.workspaceMembership[business!.id] ?? "none",
          roles: (person.roles[business!.id] ?? []).join(", ") || "No role",
        }))}
        columns={[{ key: "name", title: "Person" }, { key: "status", title: "Workspace membership" }, { key: "roles", title: "Roles" }]}
      />
      <Space wrap style={{ marginTop: 12 }}>
        {ROLES.filter((role) => role !== "superadmin" && role !== "outsider").map((role) => (
          <Button key={role} onClick={() => run("assign-role", { id: role === "employee" ? "sohana" : role === "approver" || role === "manager" ? "farhan" : role === "frontDesk" ? "laila" : role === "housekeeper" ? "mina" : role === "inspector" ? "rahim" : role === "server" ? "nadia" : role === "kitchen" ? "imran" : role === "stock" ? "sabbir" : role === "buyer" ? "tania" : "amina", role })}>
            Assign {ROLE_LABEL[role]}
          </Button>
        ))}
        <Button onClick={() => run("assign-role-early")}>Assign a role before activation</Button>
        <Button onClick={() => run("grant-membership", { id: "outsider" })}>Grant Rafi Khan membership</Button>
      </Space>
    </section>
  );
}

export function BuilderScreen({ state, run }: { state: SimState; run: Run }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;
  if (!business) return <Alert type="warning" showIcon message="Create a business before opening the solution builder." />;
  const step = business.workspace === "active" ? 5 : business.workspace === "ready" ? 4 : business.selected.length ? 3 : business.start ? 2 : 1;
  return (
    <section>
      <PageHead title="Solution builder" subtitle={`${business.name} · ${business.workspace}. Business-level activation is a demonstration assumption. MBD-009 remains open.`} />
      <Steps current={step} items={[{ title: "Start" }, { title: "Modules" }, { title: "Master data" }, { title: "Readiness" }, { title: "Active" }]} />
      <Space wrap style={{ margin: "16px 0" }}>
        <Button onClick={() => run("empty-start")}>Start blank</Button>
        {BUNDLES.map((bundle) => <Button key={bundle.id} onClick={() => run("apply-bundle", { modules: bundle.modules.join(",") })}>{bundle.name}</Button>)}
      </Space>
      <div className="card-grid">
        {MODULES.filter((item) => item.kind === "business").map((item) => (
          <Card key={item.id} size="small" title={`${item.id} ${item.name}`}>
            <Checkbox checked={business.selected.includes(item.id) || business.modules.includes(item.id)} onChange={() => run("toggle-module", { id: item.id })}>Selected</Checkbox>
            <div className="submodule-list">
              {submodulesFor(item.id).map((sub) => (
                <Checkbox key={sub.id} checked={business.selectedSubmodules.includes(sub.id) || business.submodules.includes(sub.id)} onChange={() => run("toggle-submodule", { id: sub.id })}>
                  {sub.id} {sub.name}
                </Checkbox>
              ))}
            </div>
          </Card>
        ))}
      </div>
      <Space wrap>
        <Button onClick={() => run("master-data", { field: "employee" })}>Add employee record</Button>
        <Button onClick={() => run("master-data", { field: "property" })}>Add property</Button>
        <Button onClick={() => run("master-data", { field: "rooms" })}>Add room list</Button>
        <Button onClick={() => run("master-data", { field: "outlet" })}>Add outlet</Button>
        <Button onClick={() => run("master-data", { field: "menu" })}>Add menu item</Button>
        <Button onClick={() => run("master-data", { field: "storeroom" })}>Add storeroom</Button>
        <Button onClick={() => run("master-data", { field: "inspection", value: "yes" })}>Require inspection</Button>
        <Button onClick={() => run("check-readiness")}>Check readiness</Button>
        <Button type="primary" onClick={() => run("activate-workspace")}>Activate workspace</Button>
        <Button onClick={() => run("add-module", { id: "MOD-032" })}>Add Leave later</Button>
        <Button onClick={() => run("add-module", { id: "MOD-031" })}>Add Attendance later</Button>
      </Space>
      <Alert style={{ marginTop: 16 }} type="info" showIcon message="Dependencies" description="Front desk needs reservations and rooms. Housekeeping needs rooms. A mandatory submodule cannot be removed. Payroll and channel operations are not entitled in this demonstration." />
    </section>
  );
}

export function OperationsScreen({ state, run, view, onRecord }: { state: SimState; run: Run; view: string; onRecord: (title: string, lines: string[]) => void }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;
  if (!business) return <Alert type="warning" showIcon message="Select a business to open operations." />;
  if (!canReadBusiness(state, business.id)) {
    const reason = state.customer?.status === "disabled"
      ? "Customer account is Disabled. Operational records cannot be opened. Records remain."
      : "The account may be suspended, lack membership, or lack the selected role on this business.";
    return <Alert type="error" showIcon message="Access refused" description={reason} />;
  }
  if (business.workspace !== "active") return <Alert type="warning" showIcon message="This workspace is not Active" description="Finish the solution builder, check readiness, and activate before operational records are used." />;
  const data = businessDataset(state, business);
  const ops = currentOps(state);

  if (view === "overview" || view === "workspace") {
    if (data.kind === "hotel") {
      return (
        <section>
          <PageHead title={`${business.name} operations`} subtitle="Counts come from the rooms, stays, and work orders on this business." />
          <div className="metric-row">
            <Metric label="Ready rooms" value={String(data.rooms.filter((room) => room.state === "ready").length)} />
            <Metric label="Dirty rooms" value={String(data.rooms.filter((room) => room.state === "dirty").length)} />
            <Metric label="Arrivals" value={String(data.reservations.filter((item) => item.status === "arriving").length)} />
            <Metric label="Open maintenance" value={String(data.maintenance.filter((item) => item.status !== "verified" && item.status !== "closed").length)} />
          </div>
          <HotelActions state={state} run={run} view="overview" />
        </section>
      );
    }
    if (data.kind === "software") {
      return (
        <section>
          <PageHead title={`${business.name} delivery`} subtitle="Projects, tasks, and the live workflow stay on this business." />
          <div className="metric-row">
            <Metric label="Active projects" value={String(data.projects.filter((item) => item.status === "active").length)} />
            <Metric label="Open tasks" value={String(data.tasks.filter((item) => item.status === "open").length)} />
            <Metric label="In review" value={String(data.tasks.filter((item) => item.status === "review" || item.status === "complete").length)} />
            <Metric label="Workflow" value={ops?.workflow.instanceStatus ?? "none"} />
          </div>
        </section>
      );
    }
    if (data.kind === "workforce") {
      return (
        <section>
          <PageHead title={`${business.name} workforce`} subtitle="Attendance and leave stay on this business." />
          <div className="metric-row">
            <Metric label="Employees" value={String(data.employees.length)} />
            <Metric label="Exceptions" value={String(data.attendance.filter((item) => item.status === "exception").length)} />
            <Metric label="Pending leave" value={String(data.leave.filter((item) => item.status === "pending").length)} />
            <Metric label="Timesheet" value={ops?.attendance.timesheet ?? "none"} />
          </div>
        </section>
      );
    }
    if (data.kind === "restaurant") {
      return (
        <section>
          <PageHead title={`${business.name} service`} subtitle="Open checks, stock, and purchases stay on this outlet." />
          <div className="metric-row">
            <Metric label="Open checks" value={String(data.orders.filter((item) => item.status !== "paid" && item.status !== "closed").length)} />
            <Metric label="Free tables" value={String(data.tables.filter((item) => item.status === "free").length)} />
            <Metric label="Low stock" value={String(data.inventory.filter((item) => item.onHand <= item.reorder).length)} />
            <Metric label="Day" value={ops?.dayClose.status ?? "open"} />
          </div>
          <RestaurantActions run={run} view="orders" />
        </section>
      );
    }
  }

  if (data.kind === "hotel" && ["rooms", "reservations", "arrivals", "departures", "housekeeping", "inspection", "maintenance"].includes(view)) {
    const rows = view === "rooms"
      ? data.rooms.map((room) => ({ id: room.id, name: `Room ${room.number}`, detail: room.type, status: room.state }))
      : view === "housekeeping"
        ? data.housekeeping.map((item) => ({ id: item.id, name: `Room ${item.room}`, detail: item.assignee, status: item.status }))
        : view === "maintenance"
          ? data.maintenance.map((item) => ({ id: item.id, name: item.title, detail: `Room ${item.room}`, status: item.status }))
          : data.reservations.filter((item) => view === "arrivals" ? item.status === "arriving" : view === "departures" ? item.status === "departing" : true).map((item) => ({ id: item.id, name: item.guest, detail: `Room ${item.room}`, status: item.status }));
    return (
      <section>
        <PageHead title={viewLabel(view)} subtitle="Checkout does not release a room. Inspection pass does not release a room while HRS-DEC-003 remains open." />
        <HotelActions state={state} run={run} view={view} />
        <RecordTable empty="No records on this business." rows={rows.map((row) => ({ ...row, detail: `${row.detail} · actionable` }))} columns={[{ key: "name", title: "Record" }, { key: "detail", title: "Detail" }, { key: "status", title: "Status" }]} onOpen={(row) => onRecord(row.name, [row.detail, row.status, business.name, row.id])} />
        {view === "reservations" ? rows.filter((row) => row.status === "arriving" || row.status === "confirmed").slice(0, 3).map((row) => (
          <Button key={row.id} onClick={() => run("check-in", { id: row.id })}>Check in {row.name}</Button>
        )) : null}
        {view === "reservations" ? rows.filter((row) => row.status === "in-house").slice(0, 3).map((row) => (
          <Button key={`out-${row.id}`} onClick={() => run("checkout", { id: row.id })}>Check out {row.name}</Button>
        )) : null}
      </section>
    );
  }

  if (data.kind === "restaurant" && ["tables", "orders", "kitchen", "settlement", "close", "inventory", "purchasing"].includes(view)) {
    const rows = view === "tables"
      ? data.tables.map((item) => ({ id: item.id, name: item.name, detail: `${item.seats} seats`, status: item.status }))
      : view === "inventory"
        ? data.inventory.map((item) => ({ id: item.id, name: item.name, detail: `${item.onHand} ${item.unit}`, status: item.onHand <= item.reorder ? "needs-review" : "ready" }))
        : view === "purchasing"
          ? data.purchases.map((item) => ({ id: item.id, name: item.supplier, detail: item.item, status: item.status }))
          : data.orders.filter((item) => view === "settlement" ? item.status === "prepared" || item.status === "payment-failed" || item.status === "paid" : view === "kitchen" ? item.status === "sent" || item.status === "prepared" : true).map((item) => ({ id: item.id, name: item.item, detail: item.table, status: item.status }));
    return (
      <section>
        <PageHead title={viewLabel(view)} subtitle="A failed payment keeps the check open. Close of day is refused while checks remain open." />
        <RestaurantActions run={run} view={view} />
        {view === "close" ? <ClosePanel state={state} run={run} /> : null}
        <RecordTable empty="No records on this outlet." rows={rows} columns={[{ key: "name", title: "Record" }, { key: "detail", title: "Detail" }, { key: "status", title: "Status" }]} onOpen={(row) => onRecord(row.name, [row.detail, row.status, row.id])} />
        {view === "kitchen" ? rows.filter((row) => row.status === "sent" && !row.id.startsWith("chk-")).slice(0, 3).map((row) => (
          <Button key={row.id} onClick={() => run("prepare-item", { id: row.id })}>Prepare {row.id}</Button>
        )) : null}
        {view === "close" ? data.orders.filter((item) => item.status !== "paid" && item.status !== "closed" && !item.id.startsWith("chk-")).map((item) => (
          <Button key={item.id} onClick={() => run("settle-open-check", { id: item.id })}>Settle {item.id}</Button>
        )) : null}
      </section>
    );
  }

  if (data.kind === "software" && ["projects", "tasks", "assigned", "workload"].includes(view)) {
    const rows = view === "projects"
      ? data.projects.map((item) => ({ id: item.id, name: item.name, detail: business.name, status: item.status }))
      : data.tasks.filter((item) => view === "assigned" ? item.status === "assigned" : true).map((item) => ({ id: item.id, name: item.title, detail: item.assignee || "Unassigned", status: item.status }));
    return (
      <section>
        <PageHead title={viewLabel(view)} subtitle="A project completes only after its tasks are reviewed and verified." />
        <Space wrap>
          <Button onClick={() => run("create-project", { name: "Harbor billing follow-up" })}>Create project</Button>
          <Button onClick={() => run("create-task", { title: "Confirm the release owner" })}>Create task</Button>
          <Button onClick={() => run("assign-task", { assignee: "sohana" })}>Assign to Sohana</Button>
          <Button onClick={() => run("complete-task")}>Complete assigned task</Button>
          <Button onClick={() => run("review-task")}>Review task</Button>
          <Button onClick={() => run("verify-task")}>Verify task</Button>
          <Button onClick={() => run("verify-task", { result: "fail" })}>Fail verification</Button>
          <Button onClick={() => run("complete-project")}>Complete project</Button>
        </Space>
        <RecordTable empty="No work records." rows={rows} columns={[{ key: "name", title: "Record" }, { key: "detail", title: "Detail" }, { key: "status", title: "Status" }]} onOpen={(row) => onRecord(row.name, [row.detail, row.status, row.id])} />
        {view === "tasks" ? rows.filter((row) => row.status === "assigned" && row.detail === "Sohana Akter").slice(0, 3).map((row) => (
          <Button key={row.id} onClick={() => run("complete-task", { id: row.id })}>Complete {row.id}</Button>
        )) : null}
      </section>
    );
  }

  if (["directory", "attendance", "time", "shifts", "leave", "exceptions"].includes(view)) {
    if (view === "leave" && !business.modules.includes("MOD-032")) return <Alert type="warning" showIcon message="Leave is not activated" description="Add Leave after the employee record exists, or open a business that already includes it. MBD-009 remains open." />;
    if ((view === "attendance" || view === "time" || view === "exceptions") && !business.modules.includes("MOD-031") && !business.inactiveModules.includes("MOD-031")) {
      return <Alert type="warning" showIcon message="Attendance is not activated on this business." />;
    }
    const workforce = data;
    const employees = "employees" in workforce ? workforce.employees.filter((item) => state.role !== "employee" || item.name === "Sohana Akter") : [];
    const attendance = "attendance" in workforce ? workforce.attendance.filter((item) => state.role !== "employee" || employees.some((employee) => employee.id === item.employeeId)) : [];
    const leave = "leave" in workforce ? workforce.leave.filter((item) => state.role !== "employee" || item.employee === "Sohana Akter") : [];
    const shifts = "shifts" in workforce ? workforce.shifts.filter((item) => state.role !== "employee" || item.employee === "Sohana Akter") : [];
    const rows = view === "directory" ? employees.map((item) => ({ id: item.id, name: item.name, detail: `${item.department} · ${business.name}`, status: "active" }))
      : view === "leave" ? leave.map((item) => ({ id: item.id, name: item.employee, detail: `${item.dates} · ${business.name}`, status: item.status }))
        : view === "shifts" ? shifts.map((item) => ({ id: item.id, name: item.employee, detail: `${item.day} ${item.window} · ${business.name}`, status: "scheduled" }))
          : attendance.filter((item) => view === "exceptions" ? item.status === "exception" : true).map((item) => ({ id: item.id, name: item.date, detail: `${item.clockIn}–${item.clockOut} · ${business.name}`, status: item.status }));
    return (
      <section>
        <PageHead title={viewLabel(view)} subtitle="Clocking, leave, and approval stay on the current business." />
        <Space wrap>
          <Button type="primary" onClick={() => run("clock-in")}>Clock in</Button>
          <Button onClick={() => run("clock-out")}>Clock out</Button>
          <Button onClick={() => run("correct-exception")}>Correct exception</Button>
          <Button onClick={() => run("approve-time")}>Approve timesheet</Button>
          <Button onClick={() => run("request-leave")}>Request leave</Button>
          <Button onClick={() => run("decide-leave", { decision: "approve" })}>Approve leave</Button>
          <Button onClick={() => run("decide-leave", { decision: "decline" })}>Decline leave</Button>
          <Button onClick={() => run("shift-decision", { replacement: "farhan" })}>Cover shift</Button>
          <Button onClick={() => run("payroll-handoff")}>Prepare payroll handoff</Button>
        </Space>
        {ops?.payroll.status === "ready" ? <Alert style={{ marginTop: 12 }} type="info" showIcon message={ops.payroll.note} /> : null}
        <RecordTable empty="No workforce records." rows={rows} columns={[{ key: "name", title: "Record" }, { key: "detail", title: "Detail" }, { key: "status", title: "Status" }]} onOpen={(row) => onRecord(row.name, [row.detail, row.status])} />
      </section>
    );
  }

  return <Alert type="info" showIcon message="This view is not available for the current business." />;
}

function viewLabel(view: string) {
  return view.replaceAll("-", " ").replace(/^\w/, (letter) => letter.toUpperCase());
}

function HotelActions({ state, run, view }: { state: SimState; run: Run; view: string }) {
  const ops = currentOps(state);
  return (
    <Space wrap style={{ marginBottom: 12 }}>
      {view === "overview" || view === "reservations" || view === "arrivals" ? <Button type="primary" onClick={() => run("reserve")}>Reserve stay</Button> : null}
      {view === "overview" || view === "reservations" || view === "arrivals" || view === "rooms" ? <Button onClick={() => run("assign-room")}>Assign room 204</Button> : null}
      {view === "reservations" || view === "arrivals" ? <Button onClick={() => run("assign-room", { ready: "no" })}>Assign unready room</Button> : null}
      {view === "overview" || view === "arrivals" || view === "reservations" ? <Button onClick={() => run("check-in")}>Check in</Button> : null}
      {view === "overview" || view === "reservations" ? <Button onClick={() => run("checkout")}>Check out</Button> : null}
      {view === "housekeeping" || view === "rooms" ? <Button onClick={() => run("clean-room")}>Clean room</Button> : null}
      {view === "housekeeping" ? <Button onClick={() => run("inspect-room", { result: "pass" })}>Pass inspection</Button> : null}
      {view === "housekeeping" ? <Button onClick={() => run("inspect-room", { result: "fail" })}>Fail inspection</Button> : null}
      {view === "housekeeping" || view === "rooms" ? <Button onClick={() => run("release-room")}>Release room</Button> : null}
      {view === "maintenance" || view === "overview" ? <Button onClick={() => run("request-service", { title: "Restore room 204" })}>Request service</Button> : null}
      {view === "maintenance" ? <Button onClick={() => run("triage-service")}>Triage</Button> : null}
      {view === "maintenance" ? <Button onClick={() => run("assign-work", { assignee: "Engineering" })}>Assign work</Button> : null}
      {view === "maintenance" ? <Button onClick={() => run("complete-maintenance")}>Complete work</Button> : null}
      {view === "maintenance" ? <Button onClick={() => run("verify-maintenance")}>Verify work</Button> : null}
      {view === "maintenance" ? <Button onClick={() => run("close-work")}>Close work order</Button> : null}
      {ops?.hotel.arrivalBlocked ? <StatusTag value="blocked" /> : null}
    </Space>
  );
}

function RestaurantActions({ run, view }: { run: Run; view: string }) {
  return (
    <Space wrap style={{ marginBottom: 12 }}>
      {view === "orders" || view === "tables" ? <Button type="primary" onClick={() => run("open-check")}>Open check</Button> : null}
      {view === "orders" ? <Button onClick={() => run("send-check")}>Send to kitchen</Button> : null}
      {view === "kitchen" || view === "orders" ? <Button onClick={() => run("prepare-item")}>Prepare item</Button> : null}
      {view === "orders" ? <Button onClick={() => run("fail-payment")}>Fail payment</Button> : null}
      {view === "orders" ? <Button onClick={() => run("pay-check")}>Record payment</Button> : null}
      {view === "orders" ? <Button onClick={() => run("close-check")}>Close check</Button> : null}
      {view === "inventory" ? <Button onClick={() => run("count-stock")}>Count stock</Button> : null}
      {view === "purchasing" || view === "inventory" ? <Button onClick={() => run("request-purchase")}>Request purchase</Button> : null}
      {view === "purchasing" ? <Button onClick={() => run("confirm-order")}>Confirm purchase</Button> : null}
      {view === "purchasing" ? <Button onClick={() => run("receive-order")}>Receive purchase</Button> : null}
      {view === "orders" ? <Button onClick={() => run("room-charge")}>Try room charge</Button> : null}
    </Space>
  );
}

function ClosePanel({ state, run }: { state: SimState; run: Run }) {
  const ops = currentOps(state);
  return (
    <Alert
      style={{ marginBottom: 12 }}
      type={ops?.dayClose.status === "open" ? "warning" : "success"}
      showIcon
      message={`Day ${ops?.dayClose.status ?? "open"}`}
      description={ops?.dayClose.excluded.length ? `Excluded checks: ${ops.dayClose.excluded.join(", ")}. HRS-DEC-005 remains open.` : "Close is refused while checks remain open, and while the demonstration device is offline."}
      action={
        <Space direction="vertical">
          <Button onClick={() => run("close-day")}>Close day</Button>
          <Button onClick={() => run("close-day", { offline: "yes" })}>Close while offline</Button>
          <Button onClick={() => run("close-day", { override: "yes", reason: "Demonstration override" })}>Demonstration override</Button>
        </Space>
      }
    />
  );
}

export function WorkflowScreen({ state, run }: { state: SimState; run: Run }) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const ops = currentOps(state);
  const [input, setInput] = useState("");
  if (!business || !ops) return <Alert type="warning" showIcon message="Select a business with workflow management." />;
  if (!business.modules.includes("MOD-025")) return <Alert type="warning" showIcon message="Workflow management is not activated" description="Open Northline Software or Harbor Software, or activate MOD-025 before running a workflow." />;
  if (state.role === "tenantAdmin" || state.role === "businessAdmin") return <Alert type="warning" showIcon message="Workflow execution needs an operational role" description="Switch the demonstration role to Manager to configure and start a workflow, then to Employee for the first stage. Tenant administration does not replace business membership." />;
  const stage = ops.workflow.stages[ops.workflow.stageIndex];
  return (
    <section>
      <PageHead title="Workflow management" subtitle="Templates, stage actors, required inputs, version pinning, and recovery stay on this business." />
      <div className="card-grid">
        {[
          ["wf-approval", "Standard approval", "Prepare, review, and verify"],
          ["wf-release", "Release note approval", "Same stage pattern, named for a release"],
          ["wf-incident", "Incident review", "Log, triage, and close"],
        ].map(([id, name, detail]) => (
          <Card key={id} title={name}><p>{detail}</p><p className="muted">Demonstration template. Stage actors, checklist items, and required inputs are previewed below after selection. Unsupported designer features are not simulated.</p><Button onClick={() => run("select-workflow-template", { id })}>Select and preview</Button></Card>
        ))}
      </div>
      <Descriptions bordered size="small" column={1} style={{ marginBottom: 16 }}>
        <Descriptions.Item label="Definition">{ops.workflow.name} · version {ops.workflow.definitionVersion}</Descriptions.Item>
        <Descriptions.Item label="Instance">{ops.workflow.instanceStatus}{ops.workflow.instanceVersion ? ` · started on version ${ops.workflow.instanceVersion}` : ""}</Descriptions.Item>
        <Descriptions.Item label="Current stage">{stage ? `${stage.name} · ${ROLE_LABEL[stage.actor]}` : "None"}</Descriptions.Item>
      </Descriptions>
      <Timeline items={ops.workflow.stages.map((item, index) => ({ color: item.done ? "green" : index === ops.workflow.stageIndex && ops.workflow.instanceStatus === "running" ? "blue" : "gray", children: `${item.name} · ${ROLE_LABEL[item.actor]} · ${item.checklist.join(", ")}${item.requiredInput ? ` · requires ${item.requiredInput}` : ""}` }))} />
      <Space wrap>
        <Button onClick={() => run("publish-workflow")}>Publish definition</Button>
        <Button type="primary" onClick={() => run("start-workflow")}>Start instance</Button>
        <Button onClick={() => run("edit-workflow")}>Change definition version</Button>
        <Input aria-label="Workflow input" value={input} onChange={(event) => setInput(event.target.value)} placeholder={stage?.requiredInput || "Stage note"} style={{ width: 220 }} />
        <Button onClick={() => run("record-workflow-input", { value: input })}>Record input</Button>
        <Button onClick={() => run("complete-workflow-stage")}>Complete stage</Button>
        <Button onClick={() => run("advance-workflow")}>Complete instance</Button>
      </Space>
      <Timeline style={{ marginTop: 16 }} items={ops.workflow.history.slice(0, 8).map((item) => ({ children: item }))} />
    </section>
  );
}

export function ReportsScreen({ state }: { state: SimState }) {
  const audit = visibleAudit(state);
  return (
    <section>
      <PageHead title="Activity history" subtitle="Activity is limited to businesses the current role can read." />
      <RecordTable empty="No visible activity." rows={audit.filter((entry) => !entry.businessId || entry.businessId === state.currentBusinessId).map((entry) => ({ id: entry.id, name: entry.text, detail: entry.businessId ?? "Platform", status: entry.kind }))} columns={[{ key: "name", title: "Activity" }, { key: "detail", title: "Scope" }, { key: "status", title: "Kind" }]} />
    </section>
  );
}

export function EvidenceDrawer({ evidenceKey }: { evidenceKey: string | null }) {
  const record = EVIDENCE.find((item) => item.key === evidenceKey);
  if (!record) return <p>Choose a reference from an operational screen. Research does not replace the operating record.</p>;
  return (
    <Descriptions column={1} size="small">
      <Descriptions.Item label="Workflow">{record.workflow}</Descriptions.Item>
      <Descriptions.Item label="Claim">{record.claim}</Descriptions.Item>
      <Descriptions.Item label="Proposal">{record.proposal}</Descriptions.Item>
      <Descriptions.Item label="Open decisions">{record.decisions.join(", ") || "None"}</Descriptions.Item>
    </Descriptions>
  );
}

