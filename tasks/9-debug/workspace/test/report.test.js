// Volunteers in several time zones run this; the CI machine uses US Pacific time.
process.env.TZ = "America/Los_Angeles";

import { test } from "node:test";
import assert from "node:assert/strict";
import { parseLog } from "../src/parse.js";
import { formatReport } from "../src/report.js";

test("a normal week", () => {
  const csv = "date,volunteer,hours\n2027-03-02,ana,3\n2027-03-03,ben,2.5\n2027-03-05,ana,1.25\n";
  assert.equal(formatReport(parseLog(csv)), "2027-W09 (from 2027-03-01)     6.75 h  2 volunteers");
});

test("the week around new year", () => {
  const csv = [
    "date,volunteer,hours",
    "2026-12-29,ana,4",
    "2027-01-02,ben,1:30",
    "2027-01-04,ana,7,5",
    "2027-01-05,cleo,45m",
  ].join("\n");
  assert.equal(
    formatReport(parseLog(csv)),
    "2026-W53 (from 2026-12-28)     5.50 h  2 volunteers\n2027-W01 (from 2027-01-04)     8.25 h  2 volunteers",
  );
});
