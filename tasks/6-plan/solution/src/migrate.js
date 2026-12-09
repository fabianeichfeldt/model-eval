import { addDays } from "./dates.js";

export const LOAN_DAYS = 14;

export function migrateV1(data) {
  if (data.version === 2) return structuredClone(data);
  if (data.version !== undefined) throw new Error(`unsupported data version: ${data.version}`);
  const books = [];
  const loans = [];
  for (const b of data.books ?? []) {
    books.push({
      id: b.id,
      title: b.title,
      authors: (b.author ?? "").split(";").map((a) => a.trim()).filter(Boolean),
      copies: 1,
    });
    for (const l of b.loans ?? []) {
      loans.push({
        id: `L${loans.length + 1}`, bookId: b.id, member: l.member, out: l.out,
        due: addDays(l.out, LOAN_DAYS), returned: l.back ?? null,
      });
    }
  }
  return { version: 2, books, loans };
}
