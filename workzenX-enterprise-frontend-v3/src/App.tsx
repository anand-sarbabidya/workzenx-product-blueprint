import { useMemo, useState } from "react";
import {
  Alert,
  Badge,
  Button,
  ConfigProvider,
  Drawer,
  Dropdown,
  Grid,
  Input,
  Layout,
  Menu,
  Select,
  Space,
  Typography,
} from "antd";
import {
  BellOutlined,
  CheckSquareOutlined,
  MenuFoldOutlined,
  MenuUnfoldOutlined,
  SearchOutlined,
} from "@ant-design/icons";
import { ACTOR_FOR_ROLE, ROLE_LABEL } from "./sim/catalog";
import { canReadBusiness } from "./sim/engine";
import type { Role, SimState } from "./sim/types";
import { approvalInbox, notifications, searchRecords } from "./access";
import { guideStep } from "./guide";
import {
  BuilderScreen,
  CatalogScreen,
  EvidenceDrawer,
  HomeScreen,
  OperationsScreen,
  OrganizationScreen,
  PeopleScreen,
  PlatformScreen,
  ReportsScreen,
  RolesScreen,
  TemplateScreen,
  UnitsScreen,
  WorkflowScreen,
} from "./screens";
import { useSim } from "./store";

const { Header, Sider, Content } = Layout;

const ROLE_OPTIONS = (Object.keys(ROLE_LABEL) as Role[]).map((role) => ({ value: role, label: ROLE_LABEL[role] }));

function navItems(state: SimState) {
  const business = state.businesses.find((item) => item.id === state.currentBusinessId);
  const items: { key: string; label: string; group: string }[] = [{ key: "home", label: "Scenario library", group: "Start" }];
  if (business && business.workspace === "active" && canReadBusiness(state, business.id)) {
    items.push({ key: "overview", label: "Overview", group: business.name });
    if (business.modules.includes("MOD-002")) items.push({ key: "rooms", label: "Rooms", group: business.name });
    if (business.modules.includes("MOD-003")) items.push({ key: "reservations", label: "Reservations", group: business.name });
    if (business.modules.includes("MOD-006")) items.push({ key: "housekeeping", label: "Housekeeping", group: business.name });
    if (business.modules.includes("MOD-027")) items.push({ key: "maintenance", label: "Maintenance", group: business.name });
    if (business.type === "restaurant" || business.modules.includes("MOD-018")) items.push({ key: "tables", label: "Tables", group: business.name });
    if (business.modules.includes("MOD-018")) items.push({ key: "orders", label: "Orders", group: business.name }, { key: "close", label: "Close of day", group: business.name });
    if (business.modules.includes("MOD-017")) items.push({ key: "kitchen", label: "Kitchen", group: business.name });
    if (business.modules.includes("MOD-042")) items.push({ key: "inventory", label: "Inventory", group: business.name });
    if (business.modules.includes("MOD-041")) items.push({ key: "purchasing", label: "Purchasing", group: business.name });
    if (business.modules.includes("MOD-024")) items.push({ key: "projects", label: "Projects", group: business.name });
    if (business.modules.includes("MOD-023")) items.push({ key: "tasks", label: "Tasks", group: business.name });
    if (business.modules.includes("MOD-025")) items.push({ key: "workflow", label: "Workflows", group: business.name });
    if (business.modules.includes("MOD-031") || business.inactiveModules.includes("MOD-031")) items.push({ key: "attendance", label: "Attendance", group: business.name });
    if (business.modules.includes("MOD-032")) items.push({ key: "leave", label: "Leave", group: business.name });
    if (business.modules.includes("MOD-033")) items.push({ key: "shifts", label: "Shifts", group: business.name });
    if (business.modules.includes("MOD-031") || business.modules.includes("MOD-032") || business.type === "attendance" || business.type === "workforce" || business.type === "software") {
      items.push({ key: "directory", label: "Employees", group: business.name });
    }
  }
  if (state.role === "superadmin") {
    items.push({ key: "platform", label: "SaaS configuration", group: "Platform" }, { key: "templates", label: "Templates", group: "Platform" }, { key: "catalog", label: "Catalog", group: "Platform" });
  }
  if (state.role === "tenantAdmin" || state.role === "businessAdmin" || state.role === "superadmin") {
    items.push(
      { key: "organization", label: "Company", group: "Administration" },
      { key: "units", label: "Businesses", group: "Administration" },
      { key: "people", label: "People", group: "Administration" },
      { key: "roles", label: "Roles", group: "Administration" },
      { key: "builder", label: "Solution builder", group: "Administration" },
    );
  }
  items.push({ key: "inbox", label: "Approval inbox", group: "Work" }, { key: "reports", label: "Activity", group: "Work" });
  if (state.role !== "superadmin") items.push({ key: "catalog", label: "Catalog", group: "Work" });
  return items;
}

export default function App() {
  const { state, hydrated, run, load } = useSim();
  const screens = Grid.useBreakpoint();
  const mobile = !screens.md;
  const [collapsed, setCollapsed] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [view, setView] = useState("overview");
  const [query, setQuery] = useState("");
  const [notesOpen, setNotesOpen] = useState(false);
  const [inboxOpen, setInboxOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [evidenceOpen, setEvidenceOpen] = useState(false);
  const [record, setRecord] = useState<{ title: string; lines: string[] } | null>(null);
  const business = state.businesses.find((item) => item.id === state.currentBusinessId) ?? null;
  const actor = state.people.find((person) => person.id === ACTOR_FOR_ROLE[state.role]);
  const items = useMemo(() => navItems(state), [state]);
  const hits = searchRecords(state, query);
  const inbox = approvalInbox(state);
  const notes = notifications(state).filter((note) => !note.businessId || note.businessId === state.currentBusinessId);
  const guide = guideStep(state);
  const groups = Array.from(new Set(items.map((item) => item.group)));

  const go = (next: string) => {
    setView(next);
    setMenuOpen(false);
    setSearchOpen(false);
  };

  const switchBusiness = (id: string) => {
    run("business", { id });
    setView("overview");
  };

  if (!hydrated) return <main className="boot">Opening workzenX…</main>;

  const menu = (
    <Menu
      mode="inline"
      selectedKeys={[view]}
      items={groups.map((group) => ({
        key: group,
        label: collapsed && !mobile ? group.slice(0, 1) : group,
        type: "group" as const,
        children: items.filter((item) => item.group === group).map((item) => ({ key: item.key, label: item.label })),
      }))}
      onClick={(event) => go(event.key)}
    />
  );

  return (
    <ConfigProvider theme={{ token: { colorPrimary: "#9c4a2d", colorInfo: "#2c4a6e", borderRadius: 8, fontFamily: '"IBM Plex Sans", sans-serif', colorBgLayout: "#f3f0ea" } }}>
      <Layout className="app-shell">
        {!mobile ? (
          <Sider collapsible collapsed={collapsed} trigger={null} width={248} className="app-sider">
            <div className="brand"><span>W</span>{collapsed ? null : <div><strong>workzenX</strong><small>Enterprise operations</small></div>}</div>
            {collapsed ? null : (
              <div className="context-card">
                <strong>{state.customer?.name ?? "No customer"}</strong>
                <small>{business ? `${business.name} · ${business.location}` : "No business selected"}</small>
                <Select aria-label="Business" value={state.currentBusinessId ?? undefined} placeholder="Select business" options={state.businesses.map((item) => ({ value: item.id, label: item.name }))} onChange={switchBusiness} />
              </div>
            )}
            {menu}
          </Sider>
        ) : null}
        <Layout>
          <Header className="app-header">
            <Space>
              <Button aria-label="Toggle navigation" icon={mobile || collapsed ? <MenuUnfoldOutlined /> : <MenuFoldOutlined />} onClick={() => (mobile ? setMenuOpen(true) : setCollapsed((value) => !value))} />
              <div>
                <Typography.Text strong>{business?.name ?? "workzenX"}</Typography.Text>
                <div className="muted">{actor?.name ?? "No actor"} · {ROLE_LABEL[state.role]}</div>
              </div>
            </Space>
            <Space wrap>
              <Input aria-label="Global search" prefix={<SearchOutlined />} placeholder="Search permitted records" value={query} onChange={(event) => { setQuery(event.target.value); setSearchOpen(true); }} onFocus={() => setSearchOpen(true)} />
              <Badge count={notes.length}><Button aria-label="Notifications" icon={<BellOutlined />} onClick={() => setNotesOpen(true)} /></Badge>
              <Badge count={inbox.length}><Button aria-label="Approval inbox" icon={<CheckSquareOutlined />} onClick={() => setInboxOpen(true)} /></Badge>
              <Select aria-label="Demonstration role" value={state.role} options={ROLE_OPTIONS} onChange={(role) => run("role", { role })} style={{ minWidth: 180 }} />
            </Space>
          </Header>
          <Content className="app-content">
            <Alert className="demo-banner" type="info" showIcon message="Demonstration prototype" description="Simulated records only. The role control is not authentication. React, TypeScript, and Ant Design are used for this prototype and do not approve the production stack." />
            {state.experience === "guided" ? (
              <Alert
                style={{ marginBottom: 12 }}
                type="success"
                showIcon
                message={guide.label}
                description={guide.detail}
                action={<Space><Button onClick={() => { run("role", { role: guide.role }); if (guide.action) run(guide.action, guide.payload); go(guide.view); }}>Continue</Button><Button onClick={() => run("experience", { experience: "explore" })}>Explore freely</Button></Space>}
              />
            ) : (
              <div className="guide-tools">
                <Button onClick={() => { load("onboarding"); run("experience", { experience: "guided" }); go("platform"); }}>Start guided journey</Button>
                <Button onClick={() => { load("holdings"); go("overview"); }}>Reset demonstration</Button>
                <Button onClick={() => setEvidenceOpen(true)}>Research reference</Button>
              </div>
            )}
            {state.notice ? <Alert style={{ marginBottom: 12 }} type={state.notice.kind === "block" ? "error" : "success"} showIcon message={state.notice.text} closable onClose={() => run("clear-notice")} /> : null}
            {business && !canReadBusiness(state, business.id) ? <Alert style={{ marginBottom: 12 }} type="error" showIcon message="This account cannot open the selected business." description={state.customer?.status === "disabled" ? "Customer account is Disabled. Operational records cannot be opened." : "The account may be suspended, lack membership, or lack the selected role. Search, inbox, and activity follow the same rule."} /> : null}
            {view === "home" ? <HomeScreen state={state} load={(name) => { load(name); go(name === "onboarding" ? "platform" : "overview"); }} onOpen={go} /> : null}
            {view === "platform" || view === "customers" ? <PlatformScreen state={state} run={run} /> : null}
            {view === "catalog" ? <CatalogScreen /> : null}
            {view === "templates" ? <TemplateScreen state={state} run={run} /> : null}
            {view === "organization" ? <OrganizationScreen state={state} run={run} /> : null}
            {view === "units" ? <UnitsScreen state={state} run={run} onOpen={switchBusiness} /> : null}
            {view === "people" ? <PeopleScreen state={state} run={run} /> : null}
            {view === "roles" ? <RolesScreen state={state} run={run} /> : null}
            {view === "builder" ? <BuilderScreen state={state} run={run} /> : null}
            {view === "workflow" ? <WorkflowScreen state={state} run={run} /> : null}
            {view === "reports" || view === "inbox" ? <ReportsScreen state={state} /> : null}
            {["overview", "rooms", "reservations", "housekeeping", "maintenance", "tables", "orders", "kitchen", "close", "inventory", "purchasing", "projects", "tasks", "attendance", "leave", "shifts", "directory"].includes(view) ? (
              <OperationsScreen state={state} run={run} view={view} onRecord={(title, lines) => setRecord({ title, lines })} />
            ) : null}
          </Content>
        </Layout>
        {mobile ? (
          <nav className="mobile-nav">
            <button onClick={() => go("overview")}>Work</button>
            <button onClick={() => setInboxOpen(true)}>Approvals</button>
            <button onClick={() => go("home")}>Scenarios</button>
            <button onClick={() => setMenuOpen(true)}>Menu</button>
          </nav>
        ) : null}
      </Layout>
      <Drawer title="Navigation" open={menuOpen} onClose={() => setMenuOpen(false)} width={300}>
        <Select aria-label="Business" style={{ width: "100%", marginBottom: 12 }} value={state.currentBusinessId ?? undefined} options={state.businesses.map((item) => ({ value: item.id, label: item.name }))} onChange={switchBusiness} />
        {menu}
      </Drawer>
      <Drawer title="Search" open={searchOpen && query.trim().length >= 2} onClose={() => setSearchOpen(false)}>
        {hits.length ? hits.map((hit) => (
          <button key={hit.id} className="hit" onClick={() => { if (hit.businessId) run("business", { id: hit.businessId }); go(hit.view); }}>{hit.title}<small>{hit.detail}</small></button>
        )) : <p>No permitted records match.</p>}
      </Drawer>
      <Drawer title="Notifications" open={notesOpen} onClose={() => setNotesOpen(false)}>
        {notes.map((note) => <p key={note.id}>{note.text}</p>)}
      </Drawer>
      <Drawer title="Approval inbox" open={inboxOpen} onClose={() => setInboxOpen(false)}>
        {inbox.length ? inbox.map((item) => (
          <button key={item.id} className="hit" onClick={() => { run("business", { id: item.businessId }); go(item.view); setInboxOpen(false); }}>{item.title}<small>{item.detail}</small></button>
        )) : <p>No approvals are waiting for this role on a business it can read.</p>}
      </Drawer>
      <Drawer title={record?.title ?? "Record"} open={Boolean(record)} onClose={() => setRecord(null)}>
        {record?.lines.map((line, index) => <p key={`${line}-${index}`}><strong>{["Detail", "Status", "Business or ID", "Record ID"][index] ?? "Note"}: </strong>{line}</p>)}
      </Drawer>
      <Drawer title="Research reference" open={evidenceOpen} onClose={() => setEvidenceOpen(false)}>
        <Dropdown menu={{ items: [{ key: "saas", label: "SaaS invitation" }, { key: "company", label: "Company separation" }], onClick: (event) => run("evidence", { key: event.key }) }}>
          <Button>Choose reference</Button>
        </Dropdown>
        <EvidenceDrawer evidenceKey={state.evidenceKey} />
      </Drawer>
    </ConfigProvider>
  );
}
