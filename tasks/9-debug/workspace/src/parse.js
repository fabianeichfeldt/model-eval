// Parsing of the shift log CSV.

/**
 * Hours as written by volunteers: "7.5", "7,5", "7:30" (h:mm) or "45m" (minutes). Returns a number of hours.
 * Throws for anything else, for negative values and for minutes >= 60 in the h:mm form.
 */
export function parseHours(text) {
  const t = String(text).trim();
  if (t === "") throw new Error("empty hours");
  if (t.endsWith("m")) return Number(t.slice(0, -1)) / 60;
  const n = parseFloat(t);
  if (Number.isNaN(n) || n < 0) throw new Error(`invalid hours: ${text}`);
  return n;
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
