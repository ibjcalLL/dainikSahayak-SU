import assert from "node:assert/strict";
import { reviewLeaveDraftDates } from "../src/leaveDraftDateReview.ts";

const generated = { startDate: "2026-12-27", endDate: "2026-12-29" };
assert.equal(reviewLeaveDraftDates(generated, generated, 3), "unchanged");
assert.equal(reviewLeaveDraftDates(generated, { startDate: "2026-12-28", endDate: "2026-12-30" }, 3), "changed",
  "a changed range must be flagged even when its duration is unchanged");
assert.equal(reviewLeaveDraftDates(generated, generated, 2), "mismatch");
assert.equal(reviewLeaveDraftDates(generated, { startDate: "", endDate: "" }, 3), "changed");
assert.equal(reviewLeaveDraftDates({ startDate: "", endDate: "" }, { startDate: "", endDate: "" }, 0), "invalid");
console.log("Leave draft date snapshot tests passed.");
