export const FICTIONAL_NOTICE = "Fictional demonstration data. Names, rooms, orders, and employees are invented for this prototype.";

const FIRST = ["Amina", "Farhan", "Sohana", "Laila", "Mina", "Rahim", "Nadia", "Imran", "Sabbir", "Tania", "Nusrat", "Karim", "Sadia", "Hasan", "Priya", "Jamal", "Rupa", "Anik", "Mitu", "Shuvo", "Lamia", "Tanvir", "Orpa", "Nabil", "Faria", "Rafi", "Sumaiya", "Adnan", "Ishrat", "Mahin", "Tisha", "Fahim"];
const LAST = ["Rahman", "Islam", "Akter", "Hasan", "Sultana", "Uddin", "Karim", "Hossain", "Ahmed", "Begum", "Chowdhury", "Khan"];
const GUESTS = ["Imtiaz Haque", "Nabila Sarker", "Rezaul Karim", "Mousumi Das", "Shafiq Alam", "Tahmina Begum", "Arif Chowdhury", "Sanjida Noor", "Mahbub Rahman", "Farhana Islam", "Kamrul Hasan", "Rokeya Akter", "Jahidul Islam", "Sharmin Sultana", "Tanvir Ahmed", "Lubna Karim", "Saiful Hoque", "Maliha Rahman", "Iqbal Hossain", "Nasrin Akter", "Zahidul Islam", "Papia Sultana", "Rashedul Alam", "Shirin Akter", "Monir Hossain", "Farzana Yasmin", "Ashraf Uddin", "Salma Khatun", "Biplob Roy", "Rumana Haque"];
const ROOM_TYPES = ["Standard", "Deluxe", "Family", "Suite"];
const DEPARTMENTS = ["Front office", "Housekeeping", "Kitchen", "Service", "Engineering", "People operations", "Delivery"];

function pick<T>(list: T[], index: number) {
  return list[index % list.length];
}

export type RoomRecord = {
  id: string;
  businessId: string;
  number: string;
  type: string;
  floor: number;
  state: "ready" | "occupied" | "dirty" | "clean" | "inspected" | "not-ready" | "restricted";
};

export type ReservationRecord = {
  id: string;
  businessId: string;
  guest: string;
  room: string;
  arrival: string;
  departure: string;
  status: "confirmed" | "arriving" | "in-house" | "departing" | "checked-out" | "cancelled";
  live: boolean;
};

export type HousekeepingTask = {
  id: string;
  businessId: string;
  room: string;
  status: "queued" | "cleaning" | "inspection" | "released";
  assignee: string;
};

export type MaintenanceRequest = {
  id: string;
  businessId: string;
  room: string;
  title: string;
  priority: "low" | "medium" | "high";
  status: "open" | "requested" | "triaged" | "assigned" | "restricted" | "complete" | "verified" | "closed";
};

export type TableRecord = { id: string; businessId: string; name: string; seats: number; status: "free" | "seated" | "billing" };
export type MenuRecord = { id: string; businessId: string; name: string; course: string; price: number };
export type OrderRecord = { id: string; businessId: string; table: string; item: string; status: string; server: string };
export type InventoryRecord = { id: string; businessId: string; name: string; onHand: number; unit: string; reorder: number };
export type PurchaseRecord = { id: string; businessId: string; supplier: string; item: string; status: "draft" | "confirmed" | "received"; qty: number };

export type EmployeeRecord = {
  id: string;
  businessId: string;
  name: string;
  department: string;
  title: string;
  shift: string;
};

export type AttendanceHistory = {
  id: string;
  businessId: string;
  employeeId: string;
  date: string;
  clockIn: string;
  clockOut: string;
  status: "approved" | "needs-review" | "exception";
};

export type LeaveHistory = {
  id: string;
  businessId: string;
  employee: string;
  dates: string;
  status: "pending" | "approved" | "declined";
};

export type ShiftRecord = {
  id: string;
  businessId: string;
  day: string;
  employee: string;
  window: string;
};

export type ProjectRecord = { id: string; businessId: string; name: string; status: "active" | "complete" | "open" };
export type TaskBoardRecord = {
  id: string;
  businessId: string;
  title: string;
  status: "open" | "assigned" | "complete" | "review" | "verified";
  assignee: string;
  priority: "low" | "medium" | "high";
  projectId: string;
  live: boolean;
};
export type WorkflowInstance = { id: string; businessId: string; name: string; version: number; status: "running" | "complete" | "draft" };

function employeeName(index: number) {
  return `${pick(FIRST, index)} ${pick(LAST, index * 3)}`;
}

export function hotelSeed(businessId: string) {
  const rooms: RoomRecord[] = Array.from({ length: 80 }, (_, index) => {
    const number = `${Math.floor(index / 20) + 1}${String((index % 20) + 1).padStart(2, "0")}`;
    const states: RoomRecord["state"][] = ["ready", "occupied", "dirty", "clean", "inspected", "ready", "occupied", "ready"];
    return {
      id: `RM-${businessId}-${number}`,
      businessId,
      number,
      type: pick(ROOM_TYPES, index),
      floor: Math.floor(index / 20) + 1,
      state: number === "204" ? "ready" : pick(states, index),
    };
  });
  const stayRooms = rooms.filter((room) => room.number !== "204");
  const reservations: ReservationRecord[] = Array.from({ length: 30 }, (_, index) => {
    const status: ReservationRecord["status"] = index < 12 ? "arriving" : index < 20 ? "departing" : index < 26 ? "in-house" : "confirmed";
    const room = stayRooms[index].number;
    const arrivalDay = 20 + (index % 6);
    return {
      id: `RSV-${businessId}-${String(index + 1).padStart(3, "0")}`,
      businessId,
      guest: pick(GUESTS, index),
      room,
      arrival: `2026-12-${String(arrivalDay).padStart(2, "0")}`,
      departure: `2026-12-${String(arrivalDay + 2).padStart(2, "0")}`,
      status,
      live: false,
    };
  });
  const reserved = new Set(reservations.map((item) => item.room));
  const vacantRooms = stayRooms.filter((room) => !reserved.has(room.number));
  const housekeeping: HousekeepingTask[] = Array.from({ length: 15 }, (_, index) => ({
    id: `HK-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    room: vacantRooms[index].number,
    status: index < 6 ? "queued" : index < 11 ? "cleaning" : "inspection",
    assignee: index % 2 === 0 ? "Mina Sultana" : "Housekeeping team",
  }));
  const maintenance: MaintenanceRequest[] = Array.from({ length: 5 }, (_, index) => ({
    id: `MNT-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    room: rooms[index + 30].number,
    title: ["Air conditioner", "Bathroom light", "Door lock", "Water pressure", "Window seal"][index],
    priority: index === 0 ? "high" : index < 3 ? "medium" : "low",
    status: index === 4 ? "verified" : "open",
  }));
  const occupied = new Set(reservations.filter((item) => item.status === "in-house" || item.status === "departing").map((item) => item.room));
  const cleaning = new Set(housekeeping.filter((item) => item.status === "queued" || item.status === "cleaning").map((item) => item.room));
  const inspecting = new Set(housekeeping.filter((item) => item.status === "inspection").map((item) => item.room));
  for (const room of rooms) {
    if (room.number === "204") room.state = "ready";
    else if (cleaning.has(room.number)) room.state = "dirty";
    else if (inspecting.has(room.number)) room.state = "clean";
    else if (occupied.has(room.number)) room.state = "occupied";
    else room.state = "ready";
  }
  return { rooms, reservations, housekeeping, maintenance };
}

export function restaurantSeed(businessId: string) {
  const tables: TableRecord[] = Array.from({ length: 24 }, (_, index) => ({
    id: `TBL-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    name: `T${index + 1}`,
    seats: index % 5 === 0 ? 6 : index % 2 === 0 ? 4 : 2,
    status: index < 8 ? "seated" : index < 11 ? "billing" : "free",
  }));
  const menu: MenuRecord[] = Array.from({ length: 40 }, (_, index) => ({
    id: `MENU-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    name: ["Grilled hilsa", "Beef bhuna", "Vegetable khichuri", "Chicken roast", "Masoor daal", "Firni", "Borhani", "Plain rice", "Prawn malaikari", "Mutton rezala", "Begun bhaja", "Chicken tikka", "Mixed vegetable", "Mishti doi", "Lemon mint", "Garlic naan", "Rui jhol", "Beef tehari", "Shorshe ilish", "Chicken korma", "Chana masala", "Jorda", "Sweet lassi", "Butter naan", "Kacchi platter", "Shutki bhorta", "Dim bhuna", "Palong shak", "Aloo bhorta", "Morog polao", "Labang", "Falooda", "Green salad", "Chicken soup", "Beef kebab", "Fish fry", "Paneer tikka", "Daal soup", "Seasonal fruit", "House tea"][index],
    course: pick(["Starter", "Main", "Bread", "Dessert", "Drink"], index),
    price: 180 + (index % 9) * 40,
  }));
  const orders: OrderRecord[] = Array.from({ length: 20 }, (_, index) => ({
    id: `ORD-${businessId}-${String(index + 1).padStart(3, "0")}`,
    businessId,
    table: tables[index % tables.length].name,
    item: menu[index % menu.length].name,
    status: pick(["sent", "prepared", "paid", "closed", "open"], index),
    server: "Nadia Karim",
  }));
  const inventory: InventoryRecord[] = Array.from({ length: 15 }, (_, index) => ({
    id: `INV-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    name: ["Hilsa", "Rice", "Mustard oil", "Onion", "Lentil", "Chicken", "Yogurt", "Tea", "Flour", "Chili", "Potato", "Milk", "Sugar", "Fish sauce", "Napkin"][index],
    onHand: 8 + index,
    unit: index === 14 ? "pack" : "kg",
    reorder: 6,
  }));
  const purchases: PurchaseRecord[] = Array.from({ length: 5 }, (_, index) => ({
    id: `PO-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    supplier: ["Meghna Fresh", "Karwan Bazar Supply", "Delta Dry Goods", "Padma Dairy", "City Pack"][index],
    item: inventory[index].name,
    status: index === 0 ? "received" : index < 3 ? "confirmed" : "draft",
    qty: 6,
  }));
  return { tables, menu, orders, inventory, purchases };
}

export function softwareSeed(businessId: string) {
  const employees: EmployeeRecord[] = Array.from({ length: 32 }, (_, index) => ({
    id: `EMP-${businessId}-${String(index + 1).padStart(3, "0")}`,
    businessId,
    name: index === 0 ? "Sohana Akter" : index === 1 ? "Farhan Islam" : employeeName(index),
    department: pick(DEPARTMENTS, index),
    title: pick(["Engineer", "Analyst", "Designer", "Coordinator", "Lead"], index),
    shift: index % 3 === 0 ? "09:00–17:30" : "10:00–18:30",
  }));
  const projects: ProjectRecord[] = Array.from({ length: 8 }, (_, index) => ({
    id: `PRJ-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    name: ["Harbor billing", "Desk roster", "Guest folio draft", "Kitchen display", "Leave calendar", "Audit export", "Room board", "Shift cover"][index],
    status: index === 7 ? "complete" : "active",
  }));
  const tasks: TaskBoardRecord[] = Array.from({ length: 30 }, (_, index) => ({
    id: `TSK-${businessId}-${String(index + 1).padStart(3, "0")}`,
    businessId,
    title: `${projects[index % projects.length].name}: ${["review notes", "update checklist", "confirm owner", "prepare sample", "close finding"][index % 5]}`,
    status: index < 10 ? "open" : index < 22 ? "assigned" : "complete",
    assignee: index < 10 ? "" : employees[index % employees.length].name,
    priority: pick(["low", "medium", "high"], index),
    projectId: projects[index % projects.length].id,
    live: false,
  }));
  const workflows: WorkflowInstance[] = [
    { id: `WF-${businessId}-01`, businessId, name: "Release note approval", version: 1, status: "complete" },
    { id: `WF-${businessId}-02`, businessId, name: "Incident review", version: 1, status: "draft" },
  ];
  return { employees, projects, tasks, workflows };
}

export function workforceSeed(businessId: string) {
  const employees: EmployeeRecord[] = Array.from({ length: 18 }, (_, index) => ({
    id: `EMP-${businessId}-${String(index + 1).padStart(3, "0")}`,
    businessId,
    name: index === 0 ? "Sohana Akter" : index === 1 ? "Farhan Islam" : employeeName(index + 6),
    department: pick(["Attendance desk", "People operations", "Support"], index),
    title: index === 1 ? "Approver" : "Employee",
    shift: "09:00–17:30",
  }));
  const attendance: AttendanceHistory[] = employees.flatMap((employee, index) =>
    ["2026-12-21", "2026-12-22"].map((date, day) => ({
      id: `ATT-${employee.id}-${day}`,
      businessId,
      employeeId: employee.id,
      date,
      clockIn: `09:${String(2 + ((index + day) % 11)).padStart(2, "0")}`,
      clockOut: `17:${String(28 + ((index + day) % 9)).padStart(2, "0")}`,
      status: index % 7 === 0 && day === 1 ? "exception" : "approved",
    })),
  );
  const leave: LeaveHistory[] = Array.from({ length: 6 }, (_, index) => ({
    id: `LV-${businessId}-${String(index + 1).padStart(2, "0")}`,
    businessId,
    employee: employees[index + 2].name,
    dates: `2026-12-${24 + index}`,
    status: index < 2 ? "pending" : index < 5 ? "approved" : "declined",
  }));
  const shifts: ShiftRecord[] = ["Mon", "Tue", "Wed", "Thu", "Fri"].flatMap((day, dayIndex) =>
    employees.slice(0, 8).map((employee, index) => ({
      id: `SH-${businessId}-${day}-${index}`,
      businessId,
      day,
      employee: employee.name,
      window: dayIndex === 4 ? "09:00–15:00" : employee.shift,
    })),
  );
  return { employees, attendance, leave, shifts };
}
