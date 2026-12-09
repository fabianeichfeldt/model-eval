// Hidden regression tests for the debug task (score = pass fraction). Runs in a time zone west of UTC.
process.env.TZ = "America/Los_Angeles";

import { test } from "node:test";
import assert from "node:assert/strict";
import { isoWeek, isoWeekday, mondayOf, weekKey } from "../src/dates.js";
import { parseHours, parseLog } from "../src/parse.js";
import { formatReport, weeklyTotals } from "../src/report.js";

const W = (s) => { const w = isoWeek(s); return `${w.year}/${w.week}`; };
const close = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} != ${b}`);

test("isoWeekday in UTC", () => {
  assert.equal(isoWeekday("2027-01-04"), 1);
  assert.equal(isoWeekday("2027-01-03"), 7);
  assert.equal(isoWeekday("2026-12-31"), 4);
});
test("isoWeek: mid-year", () => {
  assert.equal(W("2027-03-01"), "2027/9");
  assert.equal(W("2026-06-15"), "2026/25");
});
test("isoWeek: early January belongs to the previous year", () => {
  assert.equal(W("2027-01-01"), "2026/53");
  assert.equal(W("2027-01-03"), "2026/53");
  assert.equal(W("2021-01-03"), "2020/53");
  assert.equal(W("2023-01-01"), "2022/52");
});
test("isoWeek: late December belongs to the next year", () => {
  assert.equal(W("2024-12-30"), "2025/1");
  assert.equal(W("2025-12-29"), "2026/1");
  assert.equal(W("2019-12-31"), "2020/1");
});
test("isoWeek: week 1 starting in January", () => {
  assert.equal(W("2027-01-04"), "2027/1");
  assert.equal(W("2027-01-10"), "2027/1");
  assert.equal(W("2027-01-11"), "2027/2");
});
test("isoWeek: 53-week years", () => {
  assert.equal(W("2026-12-31"), "2026/53");
  assert.equal(W("2020-12-31"), "2020/53");
  assert.equal(W("2015-12-31"), "2015/53");
});
test("isoWeek: leap year end", () => {
  assert.equal(W("2028-12-31"), "2028/52");
  assert.equal(W("2032-12-31"), "2032/53");
});
test("isoWeek: last day of every month of 2027", () => {
  const want = [4, 8, 13, 17, 22, 26, 30, 35, 39, 43, 48, 52];
  const got = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31].map((d, i) => isoWeek(`2027-${String(i + 1).padStart(2, "0")}-${d}`).week);
  assert.deepEqual(got, want);
});
test("weekKey pads the week", () => {
  assert.equal(weekKey("2027-01-04"), "2027-W01");
  assert.equal(weekKey("2027-03-01"), "2027-W09");
  assert.equal(weekKey("2027-01-01"), "2026-W53");
});
test("mondayOf across year end and on Mondays", () => {
  assert.equal(mondayOf("2027-01-03"), "2026-12-28");
  assert.equal(mondayOf("2027-01-04"), "2027-01-04");
  assert.equal(mondayOf("2025-01-01"), "2024-12-30");
});
test("mondayOf across daylight-saving changes", () => {
  assert.equal(mondayOf("2027-03-14"), "2027-03-08");
  assert.equal(mondayOf("2027-03-17"), "2027-03-15");
  assert.equal(mondayOf("2027-11-07"), "2027-11-01");
  assert.equal(mondayOf("2027-03-28"), "2027-03-22");
});
test("parseHours: decimal point and comma", () => {
  assert.equal(parseHours("7.5"), 7.5);
  assert.equal(parseHours("7,5"), 7.5);
  assert.equal(parseHours(" 8 "), 8);
  assert.equal(parseHours("0,25"), 0.25);
});
test("parseHours: h:mm", () => {
  assert.equal(parseHours("1:30"), 1.5);
  assert.equal(parseHours("0:45"), 0.75);
  close(parseHours("2:05"), 2 + 5 / 60);
});
test("parseHours: minutes", () => {
  assert.equal(parseHours("45m"), 0.75);
  assert.equal(parseHours("90m"), 1.5);
});
test("parseHours: rejects garbage", () => {
  for (const bad of ["", "abc", "7.5h", "1:60", "-1", "-30m", "m", "1:3", "7..5", "1:30:00"]) {
    assert.throws(() => parseHours(bad), undefined, JSON.stringify(bad));
  }
});
test("parseLog: decimal comma in the hours column", () => {
  assert.deepEqual(parseLog("date,volunteer,hours\n2027-01-04, ana ,7,5\n\n2027-01-05,ben,1:15\n"), [
    { date: "2027-01-04", volunteer: "ana", hours: 7.5 },
    { date: "2027-01-05", volunteer: "ben", hours: 1.25 },
  ]);
});
test("parseLog: too few columns", () => {
  assert.throws(() => parseLog("date,volunteer,hours\n2027-01-04,ana\n"));
});
test("weeklyTotals: weeks spanning the year end are merged and sorted", () => {
  const rows = weeklyTotals([
    { date: "2027-01-11", volunteer: "c", hours: 1 },
    { date: "2026-12-31", volunteer: "a", hours: 2 },
    { date: "2027-01-02", volunteer: "b", hours: 3 },
    { date: "2026-12-21", volunteer: "a", hours: 4 },
  ]);
  assert.deepEqual(rows.map((r) => [r.week, r.monday, r.hours, r.volunteers]), [
    ["2026-W52", "2026-12-21", 4, 1], ["2026-W53", "2026-12-28", 5, 2], ["2027-W02", "2027-01-11", 1, 1]]);
});
test("weeklyTotals: week 10 sorts after week 9", () => {
  const rows = weeklyTotals([{ date: "2027-03-08", volunteer: "a", hours: 1 }, { date: "2027-03-01", volunteer: "a", hours: 1 }]);
  assert.deepEqual(rows.map((r) => r.week), ["2027-W09", "2027-W10"]);
});
test("formatReport end to end", () => {
  const csv = "date,volunteer,hours\n2024-12-30,ana,2:15\n2025-01-05,ben,30m\n2025-01-06,ana,1,5\n";
  assert.equal(formatReport(parseLog(csv)),
    "2025-W01 (from 2024-12-30)     2.75 h  2 volunteers\n2025-W02 (from 2025-01-06)     1.50 h  1 volunteer");
});
