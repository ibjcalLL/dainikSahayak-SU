import assert from "node:assert/strict";
import { resolveAssistantFailureReply } from "../src/assistantFailure.ts";
import { resolveOfflineAssistantReply } from "../src/offlineAssistant.ts";

const unavailable = "Service catalogue is unavailable.";
const offline = resolveOfflineAssistantReply("service search", "English");

assert.equal(resolveAssistantFailureReply(Object.assign(new Error("cancelled"), { name: "AbortError" }), "service search", "English", unavailable), null,
  "user cancellation must remain silent");
assert.equal(resolveAssistantFailureReply(Object.assign(new Error("deadline"), { name: "TimeoutError" }), "service search", "English", unavailable), offline,
  "timeout must use bounded offline guidance");
assert.equal(resolveAssistantFailureReply(new TypeError("Failed to fetch"), "service search", "English", unavailable), offline,
  "fetch-level network failure must use bounded offline guidance");
assert.equal(resolveAssistantFailureReply(new TypeError("Network request failed"), "গোপনীয়তা", "বাংলা", unavailable), resolveOfflineAssistantReply("গোপনীয়তা", "বাংলা"),
  "network fallback must preserve the selected language");
assert.equal(resolveAssistantFailureReply(new Error("HTTP 503"), "service search", "English", unavailable), unavailable,
  "HTTP/API errors must not be misclassified as network loss");
assert.equal(resolveAssistantFailureReply(new SyntaxError("invalid JSON"), "service search", "English", unavailable), unavailable,
  "malformed response errors must retain unavailable feedback");
assert.equal(resolveAssistantFailureReply("unexpected thrown value", "service search", "English", unavailable), unavailable,
  "unknown failures must fail closed to unavailable feedback");

console.log("PASS: 7 AI Mitra failure-routing regression checks");
