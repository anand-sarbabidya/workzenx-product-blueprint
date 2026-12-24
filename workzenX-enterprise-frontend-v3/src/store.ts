import { useSyncExternalStore } from "react";
import { apply, buildScenario, defaultWorkflow, emptyOps, initialState } from "./sim/engine";
import type { SimState } from "./sim/types";

const STORAGE = "workzenx-enterprise-v3";
const SERVER_STATE = initialState();
let clientState: SimState | null = null;
const listeners = new Set<() => void>();

export function exploreDefault(): SimState {
  const next = buildScenario("holdings");
  next.experience = "explore";
  next.role = "tenantAdmin";
  next.notice = null;
  return next;
}

export function loadScenario(name: string): SimState {
  if (name === "onboarding") {
    const next = initialState();
    next.experience = "guided";
    return next;
  }
  if (name === "harbor") {
    const next = buildScenario("holdings");
    if (next.customer) {
      next.customer.name = "Harbor Group";
      next.customer.contact = "Samira Haque";
    }
    next.companyProfile = "Harbor Group, customer organization";
    next.legalEntity = "Harbor Group Legal Entity, shown separately and not finalized. MBD-002 remains open.";
    for (const business of next.businesses) business.name = business.name.replace("Northline", "Harbor");
    next.experience = "explore";
    next.role = "tenantAdmin";
    next.notice = null;
    return next;
  }
  const next = buildScenario(name);
  next.notice = null;
  next.experience = "explore";
  return next;
}

function normalize(state: SimState): SimState {
  for (const business of state.businesses) {
    const current = state.operations[business.id];
    const blank = emptyOps();
    state.operations[business.id] = {
      ...blank,
      ...current,
      stock: {
        ...blank.stock,
        ...current?.stock,
        settledOrderIds: current?.stock?.settledOrderIds ?? [],
        consumedCheckIds: current?.stock?.consumedCheckIds ?? [],
      },
      dayClose: { ...blank.dayClose, ...current?.dayClose },
      payroll: { ...blank.payroll, ...current?.payroll },
      projects: current?.projects ?? [],
      tasks: (current?.tasks ?? []).map((task) => ({ ...task, projectId: task.projectId ?? "" })),
      maintenance: { ...blank.maintenance, ...current?.maintenance },
      reservationOverlay: current?.reservationOverlay ?? {},
      roomOverlay: current?.roomOverlay ?? {},
      orderOverlay: current?.orderOverlay ?? {},
      taskOverlay: current?.taskOverlay ?? {},
      workflow: {
        ...defaultWorkflow(),
        ...current?.workflow,
        stages: current?.workflow?.stages?.length ? current.workflow.stages : defaultWorkflow().stages,
        history: current?.workflow?.history ?? defaultWorkflow().history,
      },
    };
  }
  return state;
}

function readState() {
  if (!clientState) {
    try {
      const raw = localStorage.getItem(STORAGE);
      clientState = normalize(raw ? (JSON.parse(raw) as SimState) : exploreDefault());
    } catch {
      clientState = exploreDefault();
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

export function useSim() {
  const state = useSyncExternalStore(subscribe, readState, () => SERVER_STATE);
  const hydrated = useSyncExternalStore(subscribe, () => true, () => false);
  const run = (action: string, payload?: Record<string, string>) => {
    writeState(apply(readState(), action, payload));
  };
  const load = (name: string) => writeState(loadScenario(name));
  return { state, hydrated, run, load };
}
