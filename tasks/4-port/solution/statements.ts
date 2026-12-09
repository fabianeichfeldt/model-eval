// Port of Statements.cs. Money is handled in integer cents internally so results equal the exact decimal values.

export type Payment = { reference: string; date: string; amount: number; payer: string };
export type WeekSummary = { week: string; count: number; total: number; largest: number };

const DAY_MS = 86_400_000;

function parseExactDate(s: string): string {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
  if (!m) throw new Error(`invalid date '${s}'`);
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  if (d.getUTCFullYear() !== +m[1] || d.getUTCMonth() !== +m[2] - 1 || d.getUTCDate() !== +m[3]) throw new Error(`invalid date '${s}'`);
  return s;
}

/** decimal.Parse(AllowLeadingSign | AllowDecimalPoint) restricted to two decimals -> integer cents. */
function parseCents(s: string): number {
  const m = /^([+-]?)(\d*)(?:\.(\d*))?$/.exec(s);
  if (!m || (m[2] === "" && (m[3] ?? "") === "")) throw new Error(`invalid amount '${s}'`);
  const frac = (m[3] ?? "").replace(/0+$/, "");
  if (frac.length > 2) throw new Error(`more than two decimals: '${s}'`);
  const cents = Number(m[2] || "0") * 100 + Number(frac.padEnd(2, "0"));
  return m[1] === "-" ? -cents : cents;
}

const toCents = (x: number) => Math.round(x * 100);

export function reference(payer: string, date: string): string {
  let h = 17;
  for (const c of payer.toUpperCase()) {
    for (let i = 0; i < c.length; i++) h = (Math.imul(h, 31) + c.charCodeAt(i)) | 0;
  }
  const check = Math.abs(h % 97);
  return `${date.replaceAll("-", "")}-${String(check).padStart(2, "0")}`;
}

export function parsePayments(text: string): Payment[] {
  const lines = text.split("\n").map((l) => l.trim()).filter((l) => l.length > 0);
  const result: Payment[] = [];
  for (const line of lines.filter((l) => !l.startsWith("#"))) {
    const parts = line.split(";").map((p) => p.trim());
    if (parts.length !== 3) throw new Error(`expected date;payer;amount: ${line}`);
    const date = parseExactDate(parts[0]);
    const amount = parseCents(parts[2]) / 100;
    result.push({ reference: reference(parts[1], date), date, amount, payer: parts[1] });
  }
  return result;
}

export function cardFee(amount: number): number {
  if (amount <= 0) return 0;
  // amount * 0.014 + 0.25 in thousandths of a cent, then round half to even to whole cents
  const num = toCents(amount) * 14 + 25_000;
  let q = Math.floor(num / 1000);
  const r = num - q * 1000;
  if (r > 500 || (r === 500 && q % 2 === 1)) q += 1;
  return Math.min(500, q) / 100;
}

function isoWeek(date: string): [number, number] {
  const d = new Date(date + "T00:00:00Z");
  const wd = d.getUTCDay() || 7;
  const thursday = new Date(d.getTime() + (4 - wd) * DAY_MS);
  const year = thursday.getUTCFullYear();
  return [year, Math.floor((thursday.getTime() - Date.UTC(year, 0, 1)) / DAY_MS / 7) + 1];
}

export function weekly(payments: Iterable<Payment>): WeekSummary[] {
  const groups = new Map<string, { year: number; week: number; items: Payment[] }>();
  for (const p of payments) {
    if (!(p.amount > 0)) continue;
    const [year, week] = isoWeek(p.date);
    const k = `${year}-${week}`;
    const g = groups.get(k) ?? { year, week, items: [] };
    g.items.push(p);
    groups.set(k, g);
  }
  return [...groups.values()]
    .sort((a, b) => a.year - b.year || a.week - b.week)
    .map((g) => ({
      week: `${g.year}-W${String(g.week).padStart(2, "0")}`,
      count: g.items.length,
      total: g.items.reduce((s, p) => s + toCents(p.amount), 0) / 100,
      largest: Math.max(...g.items.map((p) => p.amount)),
    }));
}

export function byReference(payments: Iterable<Payment>, ref: string): Payment {
  const hits = [...payments].filter((p) => p.reference === ref);
  if (hits.length !== 1) throw new Error(hits.length ? "more than one payment" : "no payment");
  return hits[0];
}

export function largestRefund(payments: Iterable<Payment>): number {
  const refunds = [...payments].filter((p) => p.amount < 0);
  if (refunds.length === 0) throw new Error("sequence contains no elements");
  return Math.min(...refunds.map((p) => p.amount));
}

export function pages(payments: Iterable<Payment>, size: number): Payment[][] {
  if (size < 1) throw new RangeError("size");
  const sorted = [...payments].sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));
  const out: Payment[][] = [];
  for (let i = 0; i < sorted.length; i += size) out.push(sorted.slice(i, i + size));
  return out;
}
