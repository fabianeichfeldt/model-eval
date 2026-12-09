import { parseDate } from "./dates.js";

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

export function humanDate(s) {
  const d = parseDate(s);
  return `${d.getUTCDate()} ${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}`;
}

export function bookRow(book) {
  return `${book.id.padEnd(6)}${book.title}`;
}

export function overdueRow(o) {
  const late = `${o.daysLate} ${o.daysLate === 1 ? "day" : "days"} late`;
  return `${o.loanId.padEnd(5)}${o.member.padEnd(8)}${o.title} (due ${humanDate(o.due)}, ${late})`;
}
