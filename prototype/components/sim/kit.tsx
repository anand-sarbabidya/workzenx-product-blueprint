"use client";

import { useMemo, useState, type ReactNode } from "react";
import { FICTIONAL_NOTICE } from "@/lib/sim/dataset";

export function initials(name: string) {
  return name.split(" ").filter(Boolean).slice(0, 2).map((part) => part[0]?.toUpperCase() ?? "").join("") || "WX";
}

export function Avatar({ name }: { name: string }) {
  return <span className="inline-flex size-8 shrink-0 items-center justify-center rounded-full bg-[#e7f2f0] text-[11px] font-semibold text-[#0f5c56]">{initials(name)}</span>;
}

export function StatusPill({ value }: { value: string }) {
  return <span className={`inline-flex rounded-full px-2 py-0.5 text-[11px] font-medium capitalize ${tone(value)}`}>{value.replaceAll("-", " ")}</span>;
}

function tone(value: string) {
  const key = value.toLowerCase();
  if (["active", "ready", "approved", "paid", "closed", "released", "verified", "complete", "published", "free", "included"].includes(key)) return "bg-[#e5f4ec] text-[#146c43]";
  if (["invited", "pending", "arriving", "queued", "open", "draft", "provisioning", "onboarding", "needs-review", "confirmed", "sent", "billing", "optional"].includes(key)) return "bg-[#fff4df] text-[#8a5a00]";
  if (["dirty", "exception", "blocked", "disabled", "suspended", "declined", "payment-failed", "restricted", "not-ready", "unentitled"].includes(key)) return "bg-[#fdecea] text-[#9b2c2c]";
  if (["occupied", "in-house", "cleaning", "inspection", "inspected", "departing", "running", "seated", "prepared", "assigned"].includes(key)) return "bg-[#e7f1f8] text-[#1d4e75]";
  return "bg-[#eef1f4] text-[#415066]";
}

export function Metric({ label, value, hint, icon }: { label: string; value: string; hint?: string; icon?: ReactNode }) {
  return (
    <div className="rounded-2xl border border-[#e6e1d6] bg-white px-4 py-3 shadow-[0_1px_2px_rgba(28,36,48,0.04)]">
      <div className="flex items-start justify-between gap-3">
        <p className="text-[11px] font-medium tracking-[0.08em] text-[#6d675c] uppercase">{label}</p>
        {icon ? <span className="flex size-8 items-center justify-center rounded-lg bg-[#f3f1eb] text-[#0f5c56]">{icon}</span> : null}
      </div>
      <p className="mt-2 text-[28px] leading-none font-semibold tracking-tight text-[#1c2430]">{value}</p>
      {hint ? <p className="mt-2 text-xs text-[#6d675c]">{hint}</p> : null}
    </div>
  );
}

export function EmptyState({ title, body }: { title: string; body?: string }) {
  return (
    <div className="rounded-2xl border border-dashed border-[#ddd6c8] bg-white px-4 py-10 text-center">
      <p className="font-medium text-[#1c2430]">{title}</p>
      {body ? <p className="mt-1 text-sm text-[#6d675c]">{body}</p> : null}
    </div>
  );
}

export function PageHeader({ title, subtitle, actions }: { title: string; subtitle?: string; actions?: ReactNode }) {
  return (
    <div className="flex flex-wrap items-end justify-between gap-3">
      <div>
        <h1 className="text-[26px] leading-tight font-semibold tracking-tight text-[#1c2430]">{title}</h1>
        {subtitle ? <p className="mt-1 text-sm text-[#6d675c]">{subtitle}</p> : null}
      </div>
      {actions ? <div className="flex flex-wrap gap-2">{actions}</div> : null}
    </div>
  );
}

export function Bars({ rows }: { rows: { label: string; value: number; max: number }[] }) {
  return (
    <div className="space-y-3 rounded-2xl border border-[#e6e1d6] bg-white p-4">
      {rows.map((row) => (
        <div key={row.label}>
          <div className="mb-1 flex justify-between text-xs text-[#4d5648]"><span>{row.label}</span><span>{row.value}</span></div>
          <div className="h-2 rounded-full bg-[#f0ece3]"><div className="h-2 rounded-full bg-[#0f5c56]" style={{ width: `${Math.max(row.value ? 6 : 0, Math.round((row.value / Math.max(row.max, 1)) * 100))}%` }} /></div>
        </div>
      ))}
    </div>
  );
}

export function FilterBar({ children }: { children: ReactNode }) {
  return <div className="flex flex-wrap items-center gap-2">{children}</div>;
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
    <div className="overflow-hidden rounded-2xl border border-[#e6e1d6] bg-white shadow-[0_1px_2px_rgba(28,36,48,0.04)]">
      <div className="overflow-x-auto">
        <table className="w-full min-w-[680px] text-left text-sm">
          <thead className="bg-[#faf8f4] text-[11px] tracking-[0.06em] text-[#6d675c] uppercase">
            <tr>
              {columns.map((column) => (
                <th key={column.key} className="px-4 py-3 font-medium">
                  <button className="inline-flex items-center gap-1" onClick={() => setSort((current) => current?.key === column.key && current.dir === "asc" ? { key: column.key, dir: "desc" } : { key: column.key, dir: "asc" })}>
                    {column.label}{sort?.key === column.key ? (sort.dir === "asc" ? " ↑" : " ↓") : ""}
                  </button>
                </th>
              ))}
              {onOpen ? <th className="px-4 py-3 font-medium"> </th> : null}
            </tr>
          </thead>
          <tbody>
            {visible.length === 0 ? (
              <tr><td className="px-4 py-8 text-[#6d675c]" colSpan={columns.length + 1}>No records match this search.</td></tr>
            ) : visible.map((row) => (
              <tr key={row.id} className="cursor-pointer border-t border-[#f0ece3] hover:bg-[#fbfaf7]" onClick={() => onOpen?.(row)}>
                {columns.map((column) => (
                  <td key={column.key} className="px-4 py-3 align-middle text-[#1c2430]">
                    {column.key === "person" || column.key === "guest" || column.key === "employee" || column.key === "name" || column.key === "item" || column.key === "title" ? (
                      <span className="flex items-center gap-2"><Avatar name={row[column.key] || "Record"} /><span><span className="block font-medium">{row[column.key]}</span>{row.subtitle && row.subtitle !== row[column.key] && (column.key === "guest" || column.key === "employee" || column.key === "name" || column.key === "person" || column.key === "item" || column.key === "title") ? <span className="block text-xs text-[#6d675c]">{row.subtitle}</span> : null}</span></span>
                    ) : column.key === "status" || column.key === "state" || column.key === "account" || column.key === "workspace" || column.key === "coverage" || column.key === "priority" ? <StatusPill value={row[column.key] || "—"} /> : row[column.key]}
                  </td>
                ))}
                {onOpen ? <td className="px-4 py-3 text-right text-sm font-medium text-[#0f5c56]">Open</td> : null}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="border-t border-[#f0ece3] px-4 py-2 text-[11px] text-[#6d675c]">{visible.length} records · Swipe sideways on a small screen to see every column · {FICTIONAL_NOTICE}</p>
    </div>
  );
}

export function Board({ columns, items, onOpen }: { columns: string[]; items: { id: string; title: string; meta: string; column: string }[]; onOpen?: (id: string) => void }) {
  return (
    <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-4">
      {columns.map((column) => {
        const cards = items.filter((item) => item.column === column);
        return (
          <section key={column} className="rounded-2xl border border-[#e6e1d6] bg-[#faf8f4] p-3">
            <div className="mb-2 flex items-center justify-between px-1">
              <p className="text-sm font-semibold capitalize text-[#1c2430]">{column.replaceAll("-", " ")}</p>
              <span className="rounded-full bg-white px-2 py-0.5 text-xs text-[#6d675c]">{cards.length}</span>
            </div>
            <div className="max-h-[32rem] space-y-2 overflow-auto">
              {cards.length === 0 ? <p className="px-1 text-xs text-[#6d675c]">No cards</p> : cards.map((item) => (
                <button key={item.id} className="block w-full rounded-xl border border-[#e6e1d6] bg-white p-3 text-left hover:border-[#0f5c56]" onClick={() => onOpen?.(item.id)}>
                  <p className="text-sm font-medium text-[#1c2430]">{item.title}</p>
                  <p className="mt-1 text-xs text-[#6d675c]">{item.meta}</p>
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
    <div className="fixed inset-0 z-40 flex justify-end bg-[#1c2430]/30" onClick={onClose}>
      <aside className="flex h-full w-full max-w-md flex-col bg-white shadow-xl" onClick={(event) => event.stopPropagation()}>
        <div className="flex items-center justify-between border-b border-[#efeae0] px-5 py-4">
          <h2 className="text-base font-semibold">{title}</h2>
          <button className="rounded-md px-2 py-1 text-sm text-[#4d5648] hover:bg-[#f6f4ef]" onClick={onClose}>Close</button>
        </div>
        <div className="flex-1 space-y-3 overflow-auto p-5 text-sm">{children}</div>
      </aside>
    </div>
  );
}

export function Timeline({ items }: { items: { label: string; done: boolean; current?: boolean }[] }) {
  return (
    <ol className="space-y-2">
      {items.map((item) => (
        <li key={item.label} className="flex items-start gap-2 text-sm">
          <span className={`mt-1 size-2.5 rounded-full ${item.current ? "bg-[#0f5c56]" : item.done ? "bg-[#1f7a4d]" : "bg-[#ddd6c8]"}`} />
          <span className={item.current ? "font-medium text-[#1c2430]" : "text-[#4d5648]"}>{item.label}</span>
        </li>
      ))}
    </ol>
  );
}
