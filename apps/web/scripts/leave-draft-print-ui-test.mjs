import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const component = readFileSync("src/LeaveApplication.tsx", "utf8");
assert.ok(component.includes("Open print view / Save as PDF"), "the user-facing print action must be present");
assert.ok(component.includes("buildLeaveDraftPrintDocument(editableDraft, result.draft_language)"), "print output must use the bounded, localized renderer");
assert.ok(component.includes('anchor.target = "_blank"'), "print view must open separately from the editable form");
assert.ok(component.includes('anchor.rel = "noopener noreferrer"'), "new print view must not retain an opener reference");
assert.ok(component.includes("anchor.href = url"), "the generated document URL must be attached to the print link");
assert.ok(component.includes("window.setTimeout(() => URL.revokeObjectURL(url), 60000)"), "object URL cleanup must be scheduled after opening");
assert.ok(component.includes("Export printable .html"), "the portable HTML export must remain available");
assert.ok(component.includes("result.draft_language"), "print language must follow the generated draft language");
console.log("Leave draft print UI contract tests passed.");
