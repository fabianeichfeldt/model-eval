// ISO-8601 week helpers. All dates are calendar dates ("YYYY-MM-DD") interpreted in UTC.

const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;

export function parseDay(s) {
  if (!DATE_RE.test(s)) throw new Error(`invalid date: ${s}`);
  const d = new Date(s); // date-only strings are parsed as UTC midnight
  if (Number.isNaN(d.getTime())) throw new Error(`invalid date: ${s}`);
  return d;
}

export function formatDay(d) {
  return d.toISOString().slice(0, 10);
}

/** 1 = Monday ... 7 = Sunday */
export function isoWeekday(s) {
  const d = parseDay(s).getDay();
  return d === 0 ? 7 : d;
}

/** Monday of the ISO week that contains s, as "YYYY-MM-DD". */
export function mondayOf(s) {
  const d = parseDay(s);
  d.setDate(d.getDate() - (isoWeekday(s) - 1));
  return formatDay(d);
}

/** { year, week } of the ISO week that contains s. */
export function isoWeek(s) {
  const d = parseDay(s);
  const start = new Date(d.getFullYear(), 0, 1);
  const dayOfYear = Math.floor((d - start) / 86400000) + 1;
  const jan1 = start.getDay() || 7;
  return { year: d.getFullYear(), week: Math.ceil((dayOfYear + jan1 - 1) / 7) };
}

export function weekKey(s) {
  const { year, week } = isoWeek(s);
  return `${year}-W${week}`;
}
