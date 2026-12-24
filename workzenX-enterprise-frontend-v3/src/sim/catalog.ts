import canonical from "./canonical.json";
import type { Coverage } from "./types";

export type CatalogModule = {
  id: string;
  name: string;
  placement: string;
  coverage: Coverage;
};

export type CatalogSubmodule = {
  id: string;
  moduleId: string;
  name: string;
  coverage: Coverage;
};

export type CatalogFeature = {
  id: string;
  submoduleId: string;
  name: string;
  moduleId: string;
  coverage: Coverage;
};

export const CANONICAL = canonical as {
  modules: CatalogModule[];
  submodules: CatalogSubmodule[];
  features: CatalogFeature[];
};

export const MODULES: { id: string; name: string; entitled: boolean; kind: "business" | "shared" }[] = [
  { id: "MOD-048", name: "Identity", entitled: true, kind: "shared" },
  { id: "MOD-049", name: "Authorization", entitled: true, kind: "shared" },
  { id: "MOD-050", name: "Tenant and organization", entitled: true, kind: "shared" },
  { id: "MOD-051", name: "Workflow runtime", entitled: true, kind: "shared" },
  { id: "MOD-053", name: "Audit", entitled: true, kind: "shared" },
  { id: "MOD-057", name: "Entitlement and activation", entitled: true, kind: "shared" },
  { id: "MOD-031", name: "Attendance", entitled: true, kind: "business" },
  { id: "MOD-032", name: "Leave", entitled: true, kind: "business" },
  { id: "MOD-033", name: "Scheduling", entitled: true, kind: "business" },
  { id: "MOD-023", name: "Task management", entitled: true, kind: "business" },
  { id: "MOD-024", name: "Project management", entitled: true, kind: "business" },
  { id: "MOD-025", name: "Workflow management", entitled: true, kind: "business" },
  { id: "MOD-029", name: "Human resources", entitled: true, kind: "business" },
  { id: "MOD-002", name: "Rooms", entitled: true, kind: "business" },
  { id: "MOD-003", name: "Reservations", entitled: true, kind: "business" },
  { id: "MOD-004", name: "Front desk", entitled: true, kind: "business" },
  { id: "MOD-005", name: "Folio", entitled: true, kind: "business" },
  { id: "MOD-006", name: "Housekeeping", entitled: true, kind: "business" },
  { id: "MOD-017", name: "Kitchen", entitled: true, kind: "business" },
  { id: "MOD-018", name: "Point of sale", entitled: true, kind: "business" },
  { id: "MOD-027", name: "Maintenance", entitled: true, kind: "business" },
  { id: "MOD-041", name: "Purchasing", entitled: true, kind: "business" },
  { id: "MOD-042", name: "Inventory", entitled: true, kind: "business" },
  { id: "MOD-034", name: "Payroll", entitled: false, kind: "business" },
  { id: "MOD-007", name: "Channel operations", entitled: false, kind: "business" },
];

export const TEMPLATES: { id: string; name: string; type: string; modules: string[]; submodules: string[] }[] = [
  { id: "tpl-attendance", name: "Attendance only", type: "attendance", modules: ["MOD-031"], submodules: ["SUB-0046", "SUB-0047"] },
  { id: "tpl-workforce", name: "Leave workspace", type: "workforce", modules: ["MOD-032"], submodules: ["SUB-0048", "SUB-0049"] },
  { id: "tpl-hotel", name: "Hotel stay", type: "hotel", modules: ["MOD-002", "MOD-003", "MOD-004", "MOD-006", "MOD-027"], submodules: ["SUB-0002", "SUB-0003", "SUB-0005", "SUB-0008", "SUB-0012", "SUB-0013", "SUB-0040"] },
  { id: "tpl-restaurant", name: "Restaurant service", type: "restaurant", modules: ["MOD-017", "MOD-018", "MOD-041", "MOD-042"], submodules: ["SUB-0025", "SUB-0026", "SUB-0062", "SUB-0064", "SUB-0084"] },
  { id: "tpl-software", name: "Software delivery", type: "software", modules: ["MOD-023", "MOD-024", "MOD-025"], submodules: ["SUB-0032", "SUB-0036", "SUB-0037"] },
];

export const BUNDLES: { id: string; name: string; modules: string[]; note: string }[] = [
  { id: "bundle-attendance", name: "Standalone attendance", modules: ["MOD-031"], note: "First-operation default is provisional. PX-DEC-008." },
  { id: "bundle-leave", name: "Leave with optional scheduling", modules: ["MOD-032", "MOD-033"], note: "Scheduling is optional. WFM-DEC-004 stays open." },
  { id: "bundle-hotel", name: "Hotel stay and room readiness", modules: ["MOD-002", "MOD-003", "MOD-004", "MOD-006", "MOD-027"], note: "Night audit and folio close are not simulated." },
  { id: "bundle-restaurant", name: "Restaurant service", modules: ["MOD-017", "MOD-018", "MOD-041", "MOD-042"], note: "Close of day follows RM-JRN-007. Override is a demonstration assumption. HRS-DEC-005 remains open." },
  { id: "bundle-software", name: "Software work", modules: ["MOD-023", "MOD-024", "MOD-025"], note: "Project, task, review, and verification are demonstrated." },
];

export const MANDATORY_SUBMODULES: Record<string, string[]> = {
  "MOD-031": ["SUB-0046"],
  "MOD-032": ["SUB-0048"],
  "MOD-033": ["SUB-0050"],
  "MOD-023": ["SUB-0032"],
  "MOD-002": ["SUB-0002"],
  "MOD-003": ["SUB-0005"],
  "MOD-004": ["SUB-0008"],
  "MOD-006": ["SUB-0012"],
  "MOD-017": ["SUB-0025"],
  "MOD-018": ["SUB-0026"],
  "MOD-027": ["SUB-0040"],
  "MOD-041": ["SUB-0062"],
  "MOD-042": ["SUB-0084"],
  "MOD-025": ["SUB-0036"],
};

export const MODULE_DEPENDENCIES: Record<string, string[]> = {
  "MOD-004": ["MOD-003", "MOD-002"],
  "MOD-032": [],
  "MOD-006": ["MOD-002"],
};

export const ROLE_LABEL: Record<string, string> = {
  superadmin: "Platform Superadmin",
  tenantAdmin: "Tenant administrator",
  businessAdmin: "Business administrator",
  manager: "Manager",
  employee: "Employee",
  approver: "Approver",
  frontDesk: "Front desk",
  housekeeper: "Housekeeper",
  inspector: "Inspector",
  server: "Server",
  kitchen: "Kitchen",
  stock: "Stock user",
  buyer: "Buyer",
  outsider: "Other business member",
};

export const ACTOR_FOR_ROLE: Record<string, string> = {
  superadmin: "nabila",
  tenantAdmin: "amina",
  businessAdmin: "amina",
  manager: "farhan",
  employee: "sohana",
  approver: "farhan",
  frontDesk: "laila",
  housekeeper: "mina",
  inspector: "rahim",
  server: "nadia",
  kitchen: "imran",
  stock: "sabbir",
  buyer: "tania",
  outsider: "outsider",
};

export function moduleName(id: string) {
  return CANONICAL.modules.find((item) => item.id === id)?.name ?? MODULES.find((item) => item.id === id)?.name ?? id;
}

export function submodulesFor(moduleId: string) {
  return CANONICAL.submodules.filter((item) => item.moduleId === moduleId);
}

export function searchCatalog(query: string, coverage: string) {
  const needle = query.trim().toLowerCase();
  const match = (id: string, name: string, itemCoverage: string) => {
    if (coverage && coverage !== "all" && itemCoverage !== coverage) return false;
    if (!needle) return true;
    return id.toLowerCase().includes(needle) || name.toLowerCase().includes(needle);
  };
  return {
    modules: CANONICAL.modules.filter((item) => match(item.id, item.name, item.coverage)).slice(0, 40),
    submodules: CANONICAL.submodules.filter((item) => match(item.id, item.name, item.coverage)).slice(0, 40),
    features: CANONICAL.features.filter((item) => match(item.id, item.name, item.coverage)).slice(0, 40),
  };
}
