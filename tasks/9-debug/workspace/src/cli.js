import { readFileSync } from "node:fs";
import { parseLog } from "./parse.js";
import { formatReport } from "./report.js";

const file = process.argv[2];
if (!file) {
  console.error("usage: node src/cli.js shifts.csv");
  process.exitCode = 2;
} else {
  console.log(formatReport(parseLog(readFileSync(file, "utf8"))));
}
