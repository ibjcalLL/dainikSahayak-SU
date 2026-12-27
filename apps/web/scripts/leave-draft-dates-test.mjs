import assert from "node:assert/strict";
import { calculateInclusiveLeaveDays } from "../src/leaveDraftDates.ts";

assert.equal(calculateInclusiveLeaveDays("2026-12-27", "2026-12-27"), 1);
assert.equal(calculateInclusiveLeaveDays("2024-02-28", "2024-03-01"), 3, "leap day is included");
assert.equal(calculateInclusiveLeaveDays("2026-01-01", "2026-01-31"), 31);
assert.equal(calculateInclusiveLeaveDays("0099-01-01", "0099-01-02"), 2, "four-digit years below 0100 are parsed literally");
assert.throws(() => calculateInclusiveLeaveDays(null, "2026-01-01"), /YYYY-MM-DD/);
assert.throws(() => calculateInclusiveLeaveDays("2026-01-01", "2026-13-01"), /valid calendar date/);
assert.throws(() => calculateInclusiveLeaveDays("2026-02-30", "2026-03-01"), /valid calendar date/);
assert.throws(() => calculateInclusiveLeaveDays("2026-1-01", "2026-01-02"), /YYYY-MM-DD/);
assert.throws(() => calculateInclusiveLeaveDays("2026-03-02", "2026-03-01"), /must not be before/);
assert.throws(() => calculateInclusiveLeaveDays("2025-01-01", "2026-01-02"), /366/);
console.log("Inclusive leave date tests passed.");
