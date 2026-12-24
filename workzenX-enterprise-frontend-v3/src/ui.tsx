import { useMemo, useState, type ReactNode } from "react";
import { Button, Empty, Input, Select, Table, Tag } from "antd";

export function StatusTag({ value }: { value: string }) {
  const key = value.toLowerCase();
  const color = ["active", "ready", "approved", "paid", "closed", "released", "verified", "complete", "published", "free"].includes(key)
    ? "success"
    : ["dirty", "exception", "blocked", "suspended", "declined", "payment-failed", "restricted", "not-ready", "disabled"].includes(key)
      ? "error"
      : ["occupied", "in-house", "cleaning", "inspection", "running", "assigned", "prepared"].includes(key)
        ? "processing"
        : "warning";
  return <Tag color={color}>{value.replaceAll("-", " ")}</Tag>;
}

export function PageHead({ title, subtitle, extra }: { title: string; subtitle?: string; extra?: ReactNode }) {
  return (
    <div className="page-head">
      <div>
        <h1>{title}</h1>
        {subtitle ? <p>{subtitle}</p> : null}
      </div>
      {extra ? <div className="page-actions">{extra}</div> : null}
    </div>
  );
}

export function Metric({ label, value, hint }: { label: string; value: string; hint?: string }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
      {hint ? <em>{hint}</em> : null}
    </div>
  );
}

export function RecordTable({
  rows,
  columns,
  onOpen,
  empty,
}: {
  rows: Record<string, string>[];
  columns: { key: string; title: string }[];
  onOpen?: (row: Record<string, string>) => void;
  empty: string;
}) {
  const [query, setQuery] = useState("");
  const [status, setStatus] = useState("all");
  const statuses = useMemo(() => Array.from(new Set(rows.map((row) => row.status).filter(Boolean))), [rows]);
  const filtered = rows.filter((row) => {
    const text = Object.values(row).join(" ").toLowerCase();
    if (query && !text.includes(query.trim().toLowerCase())) return false;
    if (status !== "all" && row.status !== status) return false;
    return true;
  });
  return (
    <div className="record-table">
      <div className="table-tools">
        <Input aria-label="Search records" allowClear placeholder="Search this list" value={query} onChange={(event) => setQuery(event.target.value)} />
        {statuses.length ? (
          <Select aria-label="Filter status" value={status} onChange={setStatus} options={[{ value: "all", label: "All statuses" }, ...statuses.map((item) => ({ value: item, label: item.replaceAll("-", " ") }))]} />
        ) : null}
      </div>
      <p className="muted">Scroll sideways if a column is outside the screen.</p>
      <Table
        size="middle"
        rowKey={(row) => row.id}
        dataSource={filtered}
        pagination={{ pageSize: 8, showSizeChanger: false }}
        locale={{ emptyText: <Empty description={empty} /> }}
        scroll={{ x: 640 }}
        onRow={(row) => ({ onClick: () => onOpen?.(row) })}
        columns={[
          ...columns.map((column) => ({
            title: column.title,
            dataIndex: column.key,
            render: (value: string) => (column.key === "status" ? <StatusTag value={value} /> : value),
          })),
          ...(onOpen ? [{ title: "", key: "open", width: 88, render: (_: unknown, row: Record<string, string>) => <Button size="small" onClick={() => onOpen(row)}>Open</Button> }] : []),
        ]}
      />
    </div>
  );
}
