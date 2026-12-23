"use client";

import { useMemo, useState, type ReactNode } from "react";
import { FICTIONAL_NOTICE } from "@/lib/sim/dataset";

export function StatusPill({ value }: { value: string }) {
  const tone = statusTone(value);
  return <span className={`inline-flex rounded-full px-2 py-0.5 text-[11px] font-medium capitalize ${tone}`}>{value.replaceAll("-", " ")}</span>;
}

function statusTone(value: string) {
  const key = value.toLowerCase();
  if (["active", "ready", "approved", "paid", "closed", "released", "verified", "complete", "published", "pass", "free"].includes(key)) return "bg-[#e5f4ec] text-[#146c43]";
  if (["invited", "pending", "arriving", "queued", "open", "draft", "provisioning", "onboarding", "needs-review", "confirmed", "sent", "billing"].includes(key)) return "bg-[#fff4df] text-[#8a5a00]";
  if (["dirty", "exception", "blocked", "disabled", "suspended", "declined", "payment-failed", "restricted", "fail", "not-ready"].includes(key)) return "bg-[#fdecea] text-[#9b2c2c]";
  if (["occupied", "in-house", "cleaning", "inspection", "inspected", "departing", "running", "seated", "prepared", "assigned"].includes(key)) return "bg-[#e7f1f8] text-[#1d4e75]";
  return "bg-[#eef1f4] text-[#415066]";
}

export function Metric({ label, value, hint }: { label: string; value: string; hint?: string }) {
  return (
    <div className="rounded-lg border border-[#e2e8ee] bg-white px-4 py-3">
      <p className="text-[11px] tracking-[0.08em] text-[#5d6d7e] uppercase">{label}</p>
      <p className="mt-1 text-2xl font-semibold tracking-tight text-[#142033]">{value}</p>
      {hint ? <p className="mt-1 text-xs text-[#5d6d7e]">{hint}</p> : null}
    </div>
  );
}

export function EmptyState({ title, body }: { title: string; body?: string }) {
  return (
    <div className="rounded-lg border border-dashed border-[#cfd8e3] bg-white px-4 py-8 text-center">
      <p className="font-medium text-[#142033]">{title}</p>
      {body ? <p className="mt-1 text-sm text-[#5d6d7e]">{body}</p> : null}
    </div>
  );
}

export function Bars({ rows }: { rows: { label: string; value: number; max: number }[] }) {
  return (
    <div className="space-y-2 rounded-lg border border-[#e2e8ee] bg-white p-4">
      {rows.map((row) => (
        <div key={row.label}>
          <div className="mb-1 flex justify-between text-xs text-[#415066]"><span>{row.label}</span><span>{row.value}</span></div>
          <div className="h-2 rounded-full bg-[#eef2f5]"><div className="h-2 rounded-full bg-[#0f4c5c]" style={{ width: `${Math.max(4, Math.round((row.value / Math.max(row.max, 1)) * 100))}%` }} /></div>
        </div>
      ))}
    </div>
  );
}

export type Column = { key: string; label: string };

export function DataTable({
  columns,
  rows,
  empty,
  onOpen,
  filter,
}: {
  columns: Column[];
  rows: Record<string, string>[];
  empty: string;
  onOpen?: (row: Record<string, string>) => void;
  filter?: string;
}) {
  const [sort, setSort] = useState<{ key: string; dir: "asc" | "desc" } | null>(null);
  const visible = useMemo(() => {
    const needle = (filter ?? "").trim().toLowerCase();
    const matched = needle ? rows.filter((row) => Object.values(row).some((value) => value.toLowerCase().includes(needle))) : rows;
    if (!sort) return matched;
    return [...matched].sort((a, b) => {
      const left = a[sort.key] ?? "";
      const right = b[sort.key] ?? "";
      return sort.dir === "asc" ? left.localeCompare(right, undefined, { numeric: true }) : right.localeCompare(left, undefined, { numeric: true });
    });
  }, [rows, filter, sort]);

  if (rows.length === 0) return <EmptyState title={empty} />;

  return (
    <div className="overflow-x-auto rounded-lg border border-[#e2e8ee] bg-white">
      <table className="w-full min-w-[640px] text-left text-sm">
        <thead className="bg-[#f7f9fb] text-[11px] tracking-[0.06em] text-[#5d6d7e] uppercase">
          <tr>
            {columns.map((column) => (
              <th key={column.key} className="px-3 py-2 font-medium">
                <button className="inline-flex items-center gap-1" onClick={() => setSort((current) => current?.key === column.key && current.dir === "asc" ? { key: column.key, dir: "desc" } : { key: column.key, dir: "asc" })}>
                  {column.label}
                  {sort?.key === column.key ? (sort.dir === "asc" ? " ↑" : " ↓") : ""}
                </button>
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {visible.length === 0 ? (
            <tr><td className="px-3 py-6 text-[#5d6d7e]" colSpan={columns.length}>No records match this search.</td></tr>
          ) : visible.map((row) => (
            <tr key={row.id} className="cursor-pointer border-t border-[#eef2f5] hover:bg-[#f7fafb]" onClick={() => onOpen?.(row)}>
              {columns.map((column) => (
                <td key={column.key} className="px-3 py-2 align-top text-[#1b2836]">
                  {column.key === "status" || column.key === "state" || column.key === "account" || column.key === "workspace" || column.key === "coverage" ? <StatusPill value={row[column.key] || "—"} /> : row[column.key]}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      <p className="border-t border-[#eef2f5] px-3 py-2 text-[11px] text-[#5d6d7e]">{visible.length} records · {FICTIONAL_NOTICE}</p>
    </div>
  );
}

export function Board({ columns, items, onOpen }: { columns: string[]; items: { id: string; title: string; meta: string; column: string }[]; onOpen?: (id: string) => void }) {
  return (
    <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-4">
      {columns.map((column) => {
        const cards = items.filter((item) => item.column === column);
        return (
          <section key={column} className="rounded-lg border border-[#e2e8ee] bg-[#f8fafb] p-3">
            <div className="mb-2 flex items-center justify-between">
              <p className="text-sm font-semibold capitalize text-[#142033]">{column.replaceAll("-", " ")}</p>
              <span className="text-xs text-[#5d6d7e]">{cards.length}</span>
            </div>
            <div className="max-h-[28rem] space-y-2 overflow-auto">
              {cards.length === 0 ? <p className="text-xs text-[#5d6d7e]">No cards</p> : cards.map((item) => (
                <button key={item.id} className="block w-full rounded-md border border-[#e2e8ee] bg-white p-2 text-left hover:border-[#0f4c5c]" onClick={() => onOpen?.(item.id)}>
                  <p className="text-sm font-medium text-[#142033]">{item.title}</p>
                  <p className="mt-1 text-xs text-[#5d6d7e]">{item.id} · {item.meta}</p>
                </button>
              ))}
            </div>
          </section>
        );
      })}
    </div>
  );
}

export function Drawer({ title, children, onClose }: { title: string; children: ReactNode; onClose: () => void }) {
  return (
    <div className="fixed inset-0 z-40 flex justify-end bg-[#102033]/30" onClick={onClose}>
      <aside className="flex h-full w-full max-w-md flex-col bg-white shadow-xl" onClick={(event) => event.stopPropagation()}>
        <div className="flex items-center justify-between border-b border-[#e2e8ee] px-4 py-3">
          <h2 className="text-base font-semibold">{title}</h2>
          <button className="rounded-md px-2 py-1 text-sm text-[#415066] hover:bg-[#f4f6f8]" onClick={onClose}>Close</button>
        </div>
        <div className="flex-1 space-y-3 overflow-auto p-4 text-sm">{children}</div>
      </aside>
    </div>
  );
}

export function Timeline({ items }: { items: { label: string; done: boolean; current?: boolean }[] }) {
  return (
    <ol className="space-y-2">
      {items.map((item) => (
        <li key={item.label} className="flex items-start gap-2 text-sm">
          <span className={`mt-1 size-2.5 rounded-full ${item.current ? "bg-[#0f4c5c]" : item.done ? "bg-[#1f7a4d]" : "bg-[#d5dee6]"}`} />
          <span className={item.current ? "font-medium text-[#142033]" : "text-[#415066]"}>{item.label}</span>
        </li>
      ))}
    </ol>
  );
}
