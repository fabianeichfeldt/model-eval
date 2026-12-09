// Port of Rules.cs. C# null -> null, TimeSpan -> milliseconds (number).

export type Customer = { id: string; name: string; loyaltyYears: number | null; region: string | null };

export function loyaltyDiscount(years: number | null): number {
  if (years === null) return 0; // lifted comparisons with null are all false in C#
  if (years >= 5) return 10;
  if (years >= 2) return 5;
  if (years >= 0) return 1;
  throw new RangeError("years");
}

export function label(c: Customer): string {
  return `${c.name ?? ""} [${c.region ?? ""}] ${c.loyaltyYears ?? ""}y`;
}

function substring(s: string, start: number, length?: number): string {
  const len = length ?? s.length - start;
  if (start < 0 || len < 0 || start + len > s.length) throw new RangeError("substring out of range");
  return s.slice(start, start + len);
}

export function shortCode(c: Customer): string {
  return substring(c.name, 0, 3).toUpperCase() + substring(c.id, c.id.length - 4);
}

export function parseQuantity(text: string): number {
  // NumberStyles.Integer: leading/trailing white space (U+0009-U+000D, U+0020), optional leading sign, ASCII digits.
  const m = /^[\t\n\v\f\r ]*([+-]?)([0-9]+)[\t\n\v\f\r ]*$/.exec(text);
  if (!m) throw new Error(`invalid integer '${text}'`);
  const v = Number(m[2]) * (m[1] === "-" ? -1 : 1);
  if (v > 2147483647 || v < -2147483648) throw new Error("overflow");
  return v === 0 ? 0 : v;
}

export function totalUnits(quantities: Iterable<number>): number {
  let s = 0;
  for (const q of quantities) {
    s += q;
    if (s > 2147483647 || s < -2147483648) throw new Error("overflow"); // Enumerable.Sum(int) is checked
  }
  return s;
}

export function averageCents(orders: number[]): number {
  if (orders.length === 0) throw new Error("division by zero");
  return Math.trunc(orders.reduce((a, b) => a + b, 0) / orders.length);
}

function upperOrdinal(s: string): string {
  return s.toUpperCase();
}

export function compareCodes(a: string, b: string): number {
  const x = upperOrdinal(a), y = upperOrdinal(b);
  return x < y ? -1 : x > y ? 1 : 0;
}

export function sortCodes(codes: Iterable<string>): string[] {
  return [...codes].sort(compareCodes);
}

export function share(part: number, whole: number): string {
  const v = (part / whole) * 100;
  const neg = v < 0;
  const [int, frac] = Math.abs(v).toFixed(1).split(".");
  return `${neg ? "-" : ""}${int.replace(/\B(?=(\d{3})+(?!\d))/g, ",")}.${frac} %`;
}

export function duration(ms: number): string {
  const neg = ms < 0;
  let ticks = Math.abs(Math.round(ms * 10_000));
  const days = Math.floor(ticks / 864_000_000_000);
  ticks -= days * 864_000_000_000;
  const h = Math.floor(ticks / 36_000_000_000); ticks -= h * 36_000_000_000;
  const m = Math.floor(ticks / 600_000_000); ticks -= m * 600_000_000;
  const s = Math.floor(ticks / 10_000_000); ticks -= s * 10_000_000;
  const p = (n: number) => String(n).padStart(2, "0");
  return `${neg ? "-" : ""}${days ? days + "." : ""}${p(h)}:${p(m)}:${p(s)}${ticks ? "." + String(ticks).padStart(7, "0") : ""}`;
}

export function isPostcode(s: string): boolean {
  // .NET: \d is any Unicode decimal digit, and $ also matches before a final "\n".
  return /^\p{Nd}{4,5}\n?$/u.test(s);
}
