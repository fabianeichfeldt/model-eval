import { weekKey, mondayOf } from "./dates.js";

/** Totals per ISO week: [{ week, monday, hours, volunteers }] sorted by week. */
export function weeklyTotals(entries) {
  const byWeek = new Map();
  for (const e of entries) {
    const key = weekKey(e.date);
    let w = byWeek.get(key);
    if (!w) {
      w = { week: key, monday: mondayOf(e.date), hours: 0, volunteers: new Set() };
      byWeek.set(key, w);
    }
    w.hours += e.hours;
    w.volunteers.add(e.volunteer);
  }
  return [...byWeek.values()]
    .sort((a, b) => (a.week < b.week ? -1 : a.week > b.week ? 1 : 0))
    .map((w) => ({ week: w.week, monday: w.monday, hours: Math.round(w.hours * 100) / 100, volunteers: w.volunteers.size }));
}

export function formatReport(entries) {
  const rows = weeklyTotals(entries).map(
    (w) => `${w.week} (from ${w.monday})  ${w.hours.toFixed(2).padStart(7)} h  ${w.volunteers} volunteer${w.volunteers === 1 ? "" : "s"}`,
  );
  return rows.join("\n");
}
