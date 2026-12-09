// Parsing of the shift log CSV.

/**
 * Hours as written by volunteers: "7.5", "7,5", "7:30" (h:mm) or "45m" (minutes). Returns a number of hours.
 * Throws for anything else, for negative values and for minutes >= 60 in the h:mm form.
 */
export function parseHours(text) {
  const t = String(text).trim();
  let m;
  if ((m = /^(\d+)m$/.exec(t))) return Number(m[1]) / 60;
  if ((m = /^(\d+):(\d{2})$/.exec(t))) {
    if (Number(m[2]) >= 60) throw new Error(`invalid hours: ${text}`);
    return Number(m[1]) + Number(m[2]) / 60;
  }
  if ((m = /^(\d+)(?:[.,](\d+))?$/.exec(t))) return Number(`${m[1]}.${m[2] ?? "0"}`);
  throw new Error(`invalid hours: ${text}`);
}

/** Parses the CSV text into [{ date, volunteer, hours }]. Skips the header line and blank lines. */
export function parseLog(csv) {
  const rows = [];
  const lines = csv.split(/\r?\n/);
  for (let i = 1; i < lines.length; i++) {
    const line = lines[i].trim();
    if (!line) continue;
    const parts = line.split(",");
    if (parts.length < 3) throw new Error(`line ${i + 1}: expected date,volunteer,hours`);
    const [date, volunteer, ...rest] = parts;
    // a decimal comma splits the hours field in two; join it back
    rows.push({ date: date.trim(), volunteer: volunteer.trim(), hours: parseHours(rest.join(",")) });
  }
  return rows;
}
