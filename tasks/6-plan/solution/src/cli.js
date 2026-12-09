import { readFileSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { listBooks } from "./books.js";
import { overdue } from "./loans.js";
import { bookRow, overdueRow } from "./format.js";
import { migrateV1 } from "./migrate.js";
import { serialize } from "./store.js";

const defaultIo = {
  read: (p) => readFileSync(p, "utf8"),
  write: (p, text) => writeFileSync(p, text),
  today: () => new Date().toISOString().slice(0, 10),
};

const loadV2 = (io, file) => migrateV1(JSON.parse(io.read(file)));

/** Runs one command. Returns { code, out } instead of printing, so it can be tested. */
export function run(argv, io = defaultIo) {
  const [cmd, file, out] = argv;
  if (cmd === "list") {
    return { code: 0, out: listBooks(loadV2(io, file)).map(bookRow).join("\n") };
  }
  if (cmd === "overdue") {
    const rows = overdue(loadV2(io, file), io.today()).map(overdueRow);
    return { code: 0, out: rows.length ? rows.join("\n") : "no overdue loans" };
  }
  if (cmd === "migrate") {
    if (!file || !out) return { code: 2, out: "usage: migrate <in> <out>" };
    const data = loadV2(io, file);
    io.write(out, serialize(data));
    return { code: 0, out: `migrated ${data.books.length} books and ${data.loans.length} loans` };
  }
  return { code: 2, out: `unknown command: ${cmd ?? ""}`.trim() };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) {
  const r = run(process.argv.slice(2));
  console.log(r.out);
  process.exitCode = r.code;
}
