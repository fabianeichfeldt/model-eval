import { readFileSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { listBooks } from "./books.js";
import { overdue } from "./loans.js";
import { bookRow, overdueRow } from "./format.js";

const defaultIo = {
  read: (p) => readFileSync(p, "utf8"),
  write: (p, text) => writeFileSync(p, text),
  today: () => new Date().toISOString().slice(0, 10),
};

/** Runs one command. Returns { code, out } instead of printing, so it can be tested. */
export function run(argv, io = defaultIo) {
  const [cmd, file] = argv;
  if (cmd === "list") {
    const data = JSON.parse(io.read(file));
    return { code: 0, out: listBooks(data).map(bookRow).join("\n") };
  }
  if (cmd === "overdue") {
    const data = JSON.parse(io.read(file));
    const rows = overdue(data, io.today()).map(overdueRow);
    return { code: 0, out: rows.length ? rows.join("\n") : "no overdue loans" };
  }
  return { code: 2, out: `unknown command: ${cmd ?? ""}`.trim() };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) {
  const r = run(process.argv.slice(2));
  console.log(r.out);
  process.exitCode = r.code;
}
