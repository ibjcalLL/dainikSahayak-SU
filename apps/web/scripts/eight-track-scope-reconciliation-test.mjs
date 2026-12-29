import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const registry = JSON.parse(readFileSync("../../docs/delivery/48-eight-track-scope-reconciliation-2026-12-29.json", "utf8"));
assert.deepEqual(registry.authoritative_track_ids, ["SR-01", "SR-02", "SR-03", "SR-04", "SR-05", "SR-06", "SR-07", "SR-08"]);
assert.deepEqual(registry.tracks.map(track => track.id), registry.authoritative_track_ids);
assert.equal(registry.v1_release_item_scope.sr03, 38);
assert.equal(registry.v1_release_item_scope.sr04, 102);
assert.equal(registry.v1_release_item_scope.total, 140);
assert.equal(registry.v1_release_item_scope.formal_acceptance, 0);
const sr07 = registry.tracks.find(track => track.id === "SR-07");
assert.equal(sr07.name, null);
assert.equal(sr07.definition_status, "unresolved_in_retrieved_authoritative_records");
assert.equal(sr07.scope, null);
assert.equal(registry.cross_workstreams.length, 4);
assert.deepEqual(registry.cross_workstreams.map(item => item.id), ["WS-PKG", "WS-SEG", "WS-BIZ", "WS-INTL"]);
assert.ok(registry.governance_rules.some(rule => rule.includes("Do not invent SR-07")));
assert.ok(registry.governance_rules.some(rule => rule.includes("Capacitor")));
console.log("eight-track scope reconciliation: passed");
