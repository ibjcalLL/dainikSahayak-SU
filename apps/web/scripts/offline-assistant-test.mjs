import assert from "node:assert/strict";
import { resolveOfflineAssistantReply } from "../src/offlineAssistant.ts";

assert.match(resolveOfflineAssistantReply("How do I open dashboard?", "English"), /dashboard/i);
assert.match(resolveOfflineAssistantReply("গোপনীয়তা", "বাংলা"), /পাসওয়ার্ড/);
assert.match(resolveOfflineAssistantReply("आवाज़", "हिन्दी"), /ब्राउज़र/);
assert.match(resolveOfflineAssistantReply("privacy", "Banglish"), /Password/);
assert.match(resolveOfflineAssistantReply("payment", "Hinglish"), /Offline payment/);
assert.match(resolveOfflineAssistantReply("random unrelated text", "English"), /offline help mode/i);
assert.match(resolveOfflineAssistantReply("সেবা খুঁজুন", "বাংলা"), /ইন্টারনেট/);
console.log("PASS: 7 multilingual offline AI Mitra intent checks");

assert.throws(() => resolveOfflineAssistantReply(null, "English"), /query must be text/);
assert.throws(() => resolveOfflineAssistantReply("help", "French"), /Unsupported offline assistant language/);
assert.throws(() => resolveOfflineAssistantReply("x".repeat(501), "English"), /too long/);
assert.match(resolveOfflineAssistantReply("   ", "English"), /offline help mode/i);

assert.throws(() => resolveOfflineAssistantReply("privacy\\u0000payment", "English"), /control characters/);
assert.throws(() => resolveOfflineAssistantReply("\\u202Eprivacy", "English"), /control characters/);
assert.throws(() => resolveOfflineAssistantReply("privacy\\u2066", "English"), /control characters/);
assert.match(resolveOfflineAssistantReply("গোপনীয়তা\\u200D", "বাংলা"), /পাসওয়ার্ড/);
