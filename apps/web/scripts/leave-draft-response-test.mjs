import assert from "node:assert/strict";
import { parseLeaveDraftResponse } from "../src/leaveDraftResponse.ts";

const valid = {
  module_code: "mod_01", module_name: "Leave Application", draft_language: "bn",
  context: "school", reason_category: "personal", inclusive_days: 2,
  date_counting: "inclusive", draft: "বাংলা আবেদন", persistence: "not_saved",
  notice: "Review before use."
};
assert.deepEqual(parseLeaveDraftResponse(valid), valid);
for (const patch of [
  { module_code: "mod_02" }, { draft_language: "xx" }, { context: "home" },
  { reason_category: "diagnosis" }, { inclusive_days: 0 }, { inclusive_days: 367 },
  { date_counting: "exclusive" }, { draft: "" }, { draft: "x".repeat(100001) },
  { persistence: "saved" }, { notice: 42 }
]) {
  assert.throws(() => parseLeaveDraftResponse({ ...valid, ...patch }), /invalid leave draft response/);
}
for (const value of [null, [], "draft", 4]) {
  assert.throws(() => parseLeaveDraftResponse(value), /invalid leave draft response/);
}
console.log("Leave draft response validation tests passed.");
