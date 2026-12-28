import assert from "node:assert/strict";
import { downloadBlob } from "../src/downloadBlob.ts";
import type { BlobDownloadEnvironment, DownloadAnchor } from "../src/downloadBlob.ts";

function harness(options: { failClick?: boolean; failSchedule?: boolean } = {}) {
  const events: string[] = [];
  let anchor: DownloadAnchor | undefined;
  const environment: BlobDownloadEnvironment = {
    createObjectURL(blob) { assert.equal(blob.type, "text/plain"); events.push("create-url"); return "blob:test"; },
    revokeObjectURL(url) { assert.equal(url, "blob:test"); events.push("revoke-url"); },
    createAnchor() { events.push("create-anchor"); anchor = { href: "", download: "", hidden: false, click() { events.push("click"); if (options.failClick) throw new Error("click failed"); }, remove() { events.push("remove"); } }; return anchor; },
    appendAnchor(value) { assert.equal(value, anchor); events.push("append"); },
    schedule(callback) { events.push("schedule"); if (options.failSchedule) throw new Error("schedule failed"); callback(); }
  };
  return { events, environment, get anchor() { return anchor; } };
}

const blob = new Blob(["draft"], { type: "text/plain" });
const success = harness();
downloadBlob(blob, "leave-draft.txt", success.environment);
assert.deepEqual(success.events, ["create-url", "create-anchor", "append", "click", "schedule", "revoke-url", "remove"]);
assert.equal(success.anchor?.href, "blob:test");
assert.equal(success.anchor?.download, "leave-draft.txt");
assert.equal(success.anchor?.hidden, true);

const failedClick = harness({ failClick: true });
assert.throws(() => downloadBlob(blob, "draft.txt", failedClick.environment), /click failed/);
assert.deepEqual(failedClick.events, ["create-url", "create-anchor", "append", "click", "revoke-url", "remove"]);

const failedSchedule = harness({ failSchedule: true });
assert.throws(() => downloadBlob(blob, "draft.txt", failedSchedule.environment), /schedule failed/);
assert.deepEqual(failedSchedule.events, ["create-url", "create-anchor", "append", "click", "schedule", "revoke-url", "remove"]);

assert.throws(() => downloadBlob(blob, "../unsafe.txt", success.environment), /safe download filename/);
assert.throws(() => downloadBlob(blob, "   ", success.environment), /safe download filename/);
assert.throws(() => downloadBlob({} as Blob, "draft.txt", success.environment), /generated document/);
console.log("Blob download lifecycle tests passed.");
