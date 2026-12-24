"use client";

import { useSyncExternalStore } from "react";
import { apply, buildScenario, initialState } from "@/lib/sim/engine";
import type { SimState } from "@/lib/sim/types";

const STORAGE = "workzenx-prototype-v4";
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

function readState() {
  if (!clientState) {
    try {
      const raw = localStorage.getItem(STORAGE);
      clientState = raw ? (JSON.parse(raw) as SimState) : exploreDefault();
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
