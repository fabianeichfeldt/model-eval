// ISO-8601 week helpers. All dates are calendar dates ("YYYY-MM-DD") interpreted in UTC.

const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;

export function parseDay(s) {
  if (!DATE_RE.test(s)) throw new Error(`invalid date: ${s}`);
  const d = new Date(s); // date-only strings are parsed as UTC midnight
  if (Number.isNaN(d.getTime()) || d.toISOString().slice(0, 10) !== s) throw new Error(`invalid date: ${s}`);
  return d;
}

export function formatDay(d) {
  return d.toISOString().slice(0, 10);
}

const DAY_MS = 86400000;

/** 1 = Monday ... 7 = Sunday */
export function isoWeekday(s) {
  const d = parseDay(s).getUTCDay();
  return d === 0 ? 7 : d;
}

/** Monday of the ISO week that contains s, as "YYYY-MM-DD". */
export function mondayOf(s) {
  return formatDay(new Date(parseDay(s).getTime() - (isoWeekday(s) - 1) * DAY_MS));
}

/** { year, week } of the ISO week that contains s. */
export function isoWeek(s) {
  // The Thursday of the same ISO week decides the year; count weeks from that year's first Thursday.
  const thursday = new Date(parseDay(s).getTime() + (4 - isoWeekday(s)) * DAY_MS);
  const year = thursday.getUTCFullYear();
  const dayOfYear = Math.floor((thursday - Date.UTC(year, 0, 1)) / DAY_MS);
  return { year, week: Math.floor(dayOfYear / 7) + 1 };
}

export function weekKey(s) {
  const { year, week } = isoWeek(s);
  return `${year}-W${String(week).padStart(2, "0")}`;
}
