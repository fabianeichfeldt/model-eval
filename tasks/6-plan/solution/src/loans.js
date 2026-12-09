import { findBook } from "./books.js";
import { addDays, daysBetween, parseDate } from "./dates.js";
import { LOAN_DAYS } from "./migrate.js";

const loanNumber = (id) => Number(id.slice(1));
const isActive = (l) => l.returned === null;

export function checkout(data, bookId, member, date) {
  const book = findBook(data, bookId);
  if (!book) throw new Error(`unknown book: ${bookId}`);
  const active = data.loans.filter((l) => l.bookId === bookId && isActive(l));
  if (active.some((l) => l.member === member)) throw new Error(`already borrowed: ${member} has ${bookId}`);
  if (active.length >= book.copies) throw new Error(`no copy available: ${bookId}`);
  const n = data.loans.reduce((max, l) => Math.max(max, loanNumber(l.id)), 0) + 1;
  const loan = { id: `L${n}`, bookId, member, out: date, due: addDays(date, LOAN_DAYS), returned: null };
  data.loans.push(loan);
  return loan;
}

export function checkin(data, loanId, date) {
  const loan = data.loans.find((l) => l.id === loanId);
  if (!loan) throw new Error(`unknown loan: ${loanId}`);
  if (!isActive(loan)) throw new Error(`already returned: ${loanId}`);
  if (parseDate(date) < parseDate(loan.out)) throw new Error(`return date before checkout: ${loanId}`);
  loan.returned = date;
  return loan;
}

export function overdue(data, today) {
  return data.loans
    .filter((l) => isActive(l) && daysBetween(l.due, today) > 0)
    .sort((a, b) => (a.due < b.due ? -1 : a.due > b.due ? 1 : loanNumber(a.id) - loanNumber(b.id)))
    .map((l) => ({
      loanId: l.id, bookId: l.bookId, title: findBook(data, l.bookId)?.title ?? l.bookId, member: l.member,
      due: l.due, daysLate: daysBetween(l.due, today),
    }));
}
