const DATE_RE = /^(\d{4})-(\d{2})-(\d{2})$/;

function parseDate(s) {
  const m = DATE_RE.exec(s);
  if (!m) throw new Error(`invalid date: ${s}`);
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  if (d.getUTCDate() !== +m[3]) throw new Error(`invalid date: ${s}`);
  return d;
}

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

export function humanDate(s) {
  const d = parseDate(s);
  return `${d.getUTCDate()} ${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}`;
}

export function bookRow(book) {
  return `${book.id.padEnd(6)}${book.title}`;
}

export function overdueRow(o) {
  return `${o.member.padEnd(8)}${o.title} (due ${humanDate(o.due)}, ${o.daysLate} days late)`;
}
