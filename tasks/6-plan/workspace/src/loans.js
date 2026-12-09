import { findBook } from "./books.js";

const LOAN_DAYS = 14;

function toDate(s) {
  return new Date(s + "T00:00:00Z");
}

function addDays(s, n) {
  const d = toDate(s);
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}

function daysBetween(a, b) {
  return Math.round((toDate(b) - toDate(a)) / 86400000);
}

export function checkout(data, bookId, member, date) {
  const book = findBook(data, bookId);
  if (!book) throw new Error(`unknown book: ${bookId}`);
  if (book.loans.some((l) => l.back === null)) throw new Error(`already on loan: ${bookId}`);
  const loan = { member, out: date, back: null };
  book.loans.push(loan);
  return loan;
}

export function checkin(data, bookId, date) {
  const book = findBook(data, bookId);
  const loan = book?.loans.find((l) => l.back === null);
  if (!loan) throw new Error(`not on loan: ${bookId}`);
  loan.back = date;
  return loan;
}

export function overdue(data, today) {
  const out = [];
  for (const book of data.books) {
    for (const l of book.loans) {
      const due = addDays(l.out, LOAN_DAYS);
      if (l.back === null && due < today) {
        out.push({ bookId: book.id, title: book.title, member: l.member, due, daysLate: daysBetween(due, today) });
      }
    }
  }
  return out;
}
