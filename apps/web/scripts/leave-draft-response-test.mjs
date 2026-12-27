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
  { persistence: "saved" }, { notice: 42 }, { module_name: " ".repeat(2) }, { notice: "" }
]) {
  assert.throws(() => parseLeaveDraftResponse({ ...valid, ...patch }), /invalid leave draft response/);
}
for (const value of [null, [], "draft", 4, Object.create({ module_code: "mod_01" })]) {
  assert.throws(() => parseLeaveDraftResponse(value), /invalid leave draft response/);
}
let getterCalled = false;
const accessor = { ...valid };
Object.defineProperty(accessor, "draft", { enumerable: true, get() { getterCalled = true; return "unsafe"; } });
assert.throws(() => parseLeaveDraftResponse(accessor), /invalid leave draft response/);
assert.equal(getterCalled, false, "response validation must not invoke getters");
const symbolKey = { ...valid, [Symbol("unexpected")]: true };
assert.throws(() => parseLeaveDraftResponse(symbolKey), /invalid leave draft response/);
const hostileProxy = new Proxy(valid, { ownKeys() { throw new Error("trap"); } });
assert.throws(() => parseLeaveDraftResponse(hostileProxy), /invalid leave draft response/);
console.log("Leave draft response validation tests passed.");

assert.throws(() => parseLeaveDraftResponse({ ...valid, internal_debug: "unexpected" }), /invalid leave draft response/);
assert.throws(() => parseLeaveDraftResponse({ ...valid, user_id: "unexpected" }), /invalid leave draft response/);
