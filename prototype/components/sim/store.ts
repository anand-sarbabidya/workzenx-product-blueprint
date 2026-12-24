"use client";

import { useSyncExternalStore } from "react";
import { apply, buildScenario, emptyOps, initialState } from "@/lib/sim/engine";
import type { SimState } from "@/lib/sim/types";

const STORAGE = "workzenx-prototype-v5";
const SERVER_STATE = initialState();
let clientState: SimState | null = null;
const listeners = new Set<() => void>();

export function exploreDefault(): SimState {
  const next = buildScenario("holdings");
  next.experience = "explore";
  next.role = "frontDesk";
  next.notice = null;
  const hotel = next.businesses.find((item) => item.type === "hotel");
  if (hotel) next.currentBusinessId = hotel.id;
  return next;
}

function normalize(state: SimState): SimState {
  for (const business of state.businesses) {
    const current = state.operations[business.id];
    const blank = emptyOps();
    state.operations[business.id] = {
      ...blank,
      ...current,
      stock: { ...blank.stock, ...current?.stock, settledOrderIds: current?.stock?.settledOrderIds ?? [], consumedCheckIds: current?.stock?.consumedCheckIds ?? [] },
      dayClose: { ...blank.dayClose, ...current?.dayClose },
      payroll: { ...blank.payroll, ...current?.payroll },
      projects: current?.projects ?? [],
      tasks: (current?.tasks ?? []).map((task) => ({ ...task, projectId: task.projectId ?? "" })),
      maintenance: { ...blank.maintenance, ...current?.maintenance },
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
  const load = (name: string) => {
    const next = buildScenario(name);
    next.notice = null;
    writeState(next);
  };
  return { state, hydrated, run, load };
}
