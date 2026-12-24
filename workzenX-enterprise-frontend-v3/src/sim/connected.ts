import { hotelSeed, restaurantSeed, softwareSeed, workforceSeed } from "./dataset";
import type { Business, BusinessOps, SimState } from "./types";

export function liveHotel(business: Business, ops: BusinessOps | undefined) {
  const seed = hotelSeed(business.id);
  const live = ops?.hotel;
  const restricted = Boolean(ops && ops.maintenance.status !== "none" && !ops.maintenance.roomReleased);
  if (live?.room) {
    const room = seed.rooms.find((item) => item.number === live.room);
    if (room) {
      room.state = live.roomState === "not-ready" ? "not-ready" : live.roomState;
      if (restricted) room.state = "restricted";
    }
  } else if (restricted) {
    const room = seed.rooms.find((item) => item.number === "204");
    if (room) room.state = "restricted";
  }
  const reservations = [...seed.reservations];
  if (live && live.reservation !== "none") {
    const status = live.reservation === "confirmed" ? "arriving" : live.reservation === "checked-in" ? "in-house" : "checked-out";
    reservations.unshift({
      id: `RSV-${business.id}-LIVE`,
      businessId: business.id,
      guest: live.guest || "Farida Noor",
      room: live.room || "Unassigned",
      arrival: "2026-12-23",
      departure: "2026-12-25",
      status,
      live: true,
    });
  }
  const housekeeping = [...seed.housekeeping];
  if (live?.room && live.reservation === "checked-out") {
    const status = live.roomState === "dirty" || live.roomState === "not-ready"
      ? "queued"
      : live.roomState === "clean"
        ? "inspection"
        : live.roomState === "inspected"
          ? "inspection"
          : "released";
    housekeeping.unshift({
      id: `HK-${business.id}-LIVE`,
      businessId: business.id,
      room: live.room,
      status,
      assignee: "Mina Sultana",
    });
  }
  const maintenance = [...seed.maintenance];
  if (ops && ops.maintenance.status !== "none") {
    maintenance.unshift({
      id: `MNT-${business.id}-LIVE`,
      businessId: business.id,
      room: live?.room || "204",
      title: ops.maintenance.title || "Service request",
      priority: "high",
      status: ops.maintenance.status === "open" ? "restricted" : ops.maintenance.status,
    });
  }
  for (const room of seed.rooms) {
    const overlay = ops?.roomOverlay?.[room.number];
    if (overlay) room.state = overlay;
  }
  const updatedReservations = reservations.map((item) => {
    const overlay = ops?.reservationOverlay?.[item.id];
    return overlay ? { ...item, status: overlay } : item;
  });
  return { rooms: seed.rooms, reservations: updatedReservations, housekeeping, maintenance };
}

export function liveRestaurant(business: Business, ops: BusinessOps | undefined) {
  const seed = restaurantSeed(business.id);
  const settled = new Set(ops?.stock.settledOrderIds ?? []);
  const orders = seed.orders.map((order) => {
    const overlay = ops?.orderOverlay?.[order.id];
    if (overlay) return { ...order, status: overlay };
    return settled.has(order.id) ? { ...order, status: "paid" } : { ...order };
  });
  for (const check of ops?.checks ?? []) {
    orders.unshift({
      id: check.id,
      businessId: business.id,
      table: "T4",
      item: check.item,
      status: check.status,
      server: "Nadia Karim",
    });
  }
  const inventory = seed.inventory.map((item, index) => index === 0 && ops ? { ...item, onHand: ops.stock.onHand } : item);
  const purchases = [...seed.purchases];
  if (ops && ops.stock.order !== "none") {
    purchases.unshift({
      id: `PO-${business.id}-LIVE`,
      businessId: business.id,
      supplier: "Live purchase",
      item: "Hilsa",
      status: ops.stock.order === "requested" ? "draft" : ops.stock.order,
      qty: 6,
    });
  }
  return { ...seed, orders, inventory, purchases };
}

export function liveSoftware(business: Business, ops: BusinessOps | undefined) {
  const seed = softwareSeed(business.id);
  const tasks = seed.tasks.map((item) => {
    const overlay = ops?.taskOverlay?.[item.id];
    return overlay ? { ...item, status: overlay } : { ...item };
  });
  for (const task of ops?.tasks ?? []) {
    tasks.unshift({
      id: task.id,
      businessId: business.id,
      title: task.title,
      status: task.status,
      assignee: task.assignee,
      priority: "high",
      projectId: task.projectId || seed.projects[0].id,
      live: true,
    });
  }
  const workflows = [...seed.workflows];
  if (ops && ops.workflow.instanceStatus !== "none") {
    workflows.unshift({
      id: `WF-${business.id}-LIVE`,
      businessId: business.id,
      name: ops.workflow.name || "Live workflow instance",
      version: ops.workflow.instanceVersion ?? ops.workflow.definitionVersion,
      status: ops.workflow.instanceStatus,
    });
  }
  const projects = [...seed.projects];
  for (const project of ops?.projects ?? []) {
    projects.unshift({
      id: project.id,
      businessId: business.id,
      name: project.name,
      status: project.status,
    });
  }
  return { ...seed, projects, tasks, workflows, definitionVersion: ops?.workflow.definitionVersion ?? 1 };
}

export function liveWorkforce(business: Business, ops: BusinessOps | undefined) {
  const seed = workforceSeed(business.id);
  const attendance = [...seed.attendance];
  if (ops?.attendance.clockIn) {
    attendance.unshift({
      id: `ATT-${business.id}-LIVE`,
      businessId: business.id,
      employeeId: seed.employees[0].id,
      date: "2026-12-23",
      clockIn: ops.attendance.clockIn,
      clockOut: ops.attendance.clockOut ?? "—",
      status: ops.attendance.exception ? "exception" : ops.attendance.timesheet === "approved" ? "approved" : "needs-review",
    });
  }
  const leave = [...seed.leave];
  if (ops && ops.leave.status !== "none") {
    leave.unshift({
      id: `LV-${business.id}-LIVE`,
      businessId: business.id,
      employee: "Sohana Akter",
      dates: "2026-12-28",
      status: ops.leave.status,
    });
  }
  return { ...seed, attendance, leave };
}

export function restaurantCloseView(business: Business, ops: BusinessOps | undefined) {
  const data = liveRestaurant(business, ops);
  const priceOf = (item: string) => data.menu.find((menu) => menu.name === item)?.price ?? 420;
  const open = data.orders.filter((order) => order.status !== "paid" && order.status !== "closed");
  const settled = data.orders.filter((order) => order.status === "paid" || order.status === "closed");
  return {
    open,
    settled,
    sales: settled.reduce((sum, order) => sum + priceOf(order.item), 0),
  };
}

function sharedWorkforce(business: Business, ops: BusinessOps | undefined) {
  const active = business.modules.includes("MOD-031") || business.modules.includes("MOD-032") || business.modules.includes("MOD-033") || business.inactiveModules.includes("MOD-031");
  if (!active && business.type !== "attendance" && business.type !== "workforce" && business.type !== "software") return {};
  return liveWorkforce(business, ops);
}

export function businessDataset(state: SimState, business: Business) {
  const ops = state.operations[business.id];
  const shared = sharedWorkforce(business, ops);
  if (business.type === "hotel") return { kind: "hotel" as const, ...liveHotel(business, ops), ...shared };
  if (business.type === "restaurant") return { kind: "restaurant" as const, ...liveRestaurant(business, ops), ...shared };
  if (business.type === "software") return { kind: "software" as const, ...liveSoftware(business, ops), ...shared };
  return { kind: "workforce" as const, ...liveWorkforce(business, ops) };
}
