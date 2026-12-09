// Port of Billing.cs. Dates are "YYYY-MM-DD" strings, amounts are integer cents (number).

export type BillingPeriod = { start: string; end: string; days: number };
export type InvoiceLine = {
  sku: string; description: string; quantity: number; unitPriceCents: number; discountPercent: number; totalCents: number;
};
export type Invoice = {
  number: string; issueDate: string; dueDate: string; lines: InvoiceLine[];
  subtotalCents: number; taxCents: number; totalCents: number;
};

const DAY_MS = 86_400_000;

function parse(d: string): [number, number, number] {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d);
  if (!m) throw new Error(`invalid date '${d}'`);
  return [Number(m[1]), Number(m[2]), Number(m[3])];
}
function fmt(y: number, m: number, d: number): string {
  return `${String(y).padStart(4, "0")}-${String(m).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
}
function dayNumber(d: string): number {
  const [y, m, day] = parse(d);
  return Date.UTC(y, m - 1, day) / DAY_MS;
}
function fromDayNumber(n: number): string {
  const t = new Date(n * DAY_MS);
  return fmt(t.getUTCFullYear(), t.getUTCMonth() + 1, t.getUTCDate());
}
function daysInMonth(y: number, m: number): number {
  return new Date(Date.UTC(y, m, 0)).getUTCDate();
}
function addDays(d: string, n: number): string {
  return fromDayNumber(dayNumber(d) + n);
}
/** DateOnly.AddMonths: clamps the day to the last day of the target month. */
function addMonths(d: string, n: number): string {
  const [y, m, day] = parse(d);
  const idx = y * 12 + (m - 1) + n;
  const ny = Math.floor(idx / 12), nm = (idx % 12) + 1;
  return fmt(ny, nm, Math.min(day, daysInMonth(ny, nm)));
}

/** num/den rounded to an integer; den > 0. Symmetric modes like .NET MidpointRounding. */
function roundDiv(num: number, den: number, mode: "even" | "away"): number {
  const neg = num < 0;
  const a = BigInt(Math.abs(num)), b = BigInt(den);
  let q = a / b;
  const twice = (a % b) * 2n;
  if (twice > b || (twice === b && (mode === "away" || q % 2n === 1n))) q += 1n;
  const r = Number(q);
  return neg ? -r : r;
}

function range(name: string): never {
  throw new RangeError(`${name} out of range`);
}

export function period(anchor: string, n: number): BillingPeriod {
  if (n < 0) range("n");
  const start = addMonths(anchor, n), end = addMonths(anchor, n + 1);
  return { start, end, days: dayNumber(end) - dayNumber(start) };
}

export function periodIndex(anchor: string, day: string): number {
  if (day < anchor) range("day");
  const [ay, am] = parse(anchor), [dy, dm] = parse(day);
  let months = (dy - ay) * 12 + dm - am;
  while (months > 0 && addMonths(anchor, months) > day) months--;
  return months;
}

export function prorateCents(amountCents: number, usedDays: number, periodDays: number): number {
  if (periodDays <= 0) range("periodDays");
  if (usedDays < 0 || usedDays > periodDays) range("usedDays");
  return roundDiv(amountCents * usedDays, periodDays, "even");
}

export function unusedCreditCents(amountCents: number, p: BillingPeriod, cancelDay: string): number {
  const used = Math.min(Math.max(dayNumber(cancelDay) - dayNumber(p.start), 0), p.days);
  return -(amountCents - prorateCents(amountCents, used, p.days));
}

export function dailyRateCents(amountCents: number, periodDays: number): number {
  if (periodDays <= 0) range("periodDays");
  return Math.trunc(amountCents / periodDays);
}

export function applyDiscount(grossCents: number, discountPercent: number): number {
  if (discountPercent < 0 || discountPercent > 100) range("discountPercent");
  return grossCents - Math.trunc((grossCents * discountPercent) / 100);
}

export function taxCents(netCents: number, ratePermille: number): number {
  return roundDiv(netCents * ratePermille, 1000, "away");
}

export function formatCents(cents: number): string {
  const neg = cents < 0;
  const a = Math.abs(cents);
  const whole = String(Math.floor(a / 100)).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  return `${neg ? "-" : ""}${whole}.${String(a % 100).padStart(2, "0")}`;
}

export function dueDate(issueDate: string, terms: string): string {
  const t = terms.trim().toUpperCase();
  let due: string;
  if (t === "EOM") {
    const [y, m] = parse(issueDate);
    due = addDays(addMonths(fmt(y, m, 1), 2), -1);
  } else {
    const m = /^NET(\d+)$/.exec(t);
    if (!m || Number(m[1]) > 2147483647) throw new Error(`unknown payment terms '${terms}'`);
    due = addDays(issueDate, Number(m[1]));
  }
  const dow = new Date(dayNumber(due) * DAY_MS).getUTCDay();
  return dow === 6 ? addDays(due, 2) : dow === 0 ? addDays(due, 1) : due;
}

export function renderLine(l: InvoiceLine): string {
  const discount = l.discountPercent > 0 ? `-${l.discountPercent}%` : "";
  return `${l.sku.padEnd(10)}${String(l.quantity).padStart(5)} x ${formatCents(l.unitPriceCents).padStart(10)} `
    + `${discount.padStart(5)} = ${formatCents(l.totalCents).padStart(12)}`;
}

type Item = { sku: string; description: string; quantity: number; unitPriceCents: number; discountPercent: number };

export class InvoiceBuilder {
  private items: Item[] = [];
  private taxPermille: number;
  private terms: string;

  constructor(taxPermille = 190, terms = "NET30") {
    if (taxPermille < 0) range("taxPermille");
    this.taxPermille = taxPermille;
    this.terms = terms;
  }

  get count(): number {
    return this.items.length;
  }

  addLine(sku: string, description: string | null, quantity: number, unitPriceCents: number, discountPercent = 0): this {
    if (sku == null || sku.trim() === "") throw new Error("sku is required");
    if (discountPercent < 0 || discountPercent > 100) range("discountPercent");
    this.items.push({ sku: sku.trim().toUpperCase(), description: description?.trim() ?? "", quantity, unitPriceCents, discountPercent });
    return this;
  }

  build(issueDate: string, sequence: number): Invoice {
    if (sequence < 1 || sequence > 99999) range("sequence");
    const groups = new Map<string, Item[]>();
    for (const i of this.items) {
      const k = `${i.sku}\u0000${i.unitPriceCents}\u0000${i.discountPercent}`;
      const g = groups.get(k);
      if (g) g.push(i); else groups.set(k, [i]);
    }
    const lines: InvoiceLine[] = [...groups.values()]
      .map((g) => {
        const { sku, unitPriceCents, discountPercent } = g[0];
        const quantity = g.reduce((s, i) => s + i.quantity, 0);
        const description = g.map((i) => i.description).find((d) => d.length > 0) ?? sku;
        const totalCents = applyDiscount(quantity * unitPriceCents, discountPercent);
        return { sku, description, quantity, unitPriceCents, discountPercent, totalCents };
      })
      .filter((l) => l.quantity !== 0)
      .sort((a, b) => b.totalCents - a.totalCents || (a.sku < b.sku ? -1 : a.sku > b.sku ? 1 : 0));
    const subtotalCents = lines.reduce((s, l) => s + l.totalCents, 0);
    const tax = subtotalCents > 0 ? taxCents(subtotalCents, this.taxPermille) : 0;
    const [y, m] = parse(issueDate);
    const number = `INV-${String(y).padStart(4, "0")}${String(m).padStart(2, "0")}-${String(sequence).padStart(5, "0")}`;
    return {
      number, issueDate, dueDate: dueDate(issueDate, this.terms), lines,
      subtotalCents, taxCents: tax, totalCents: subtotalCents + tax,
    };
  }
}
