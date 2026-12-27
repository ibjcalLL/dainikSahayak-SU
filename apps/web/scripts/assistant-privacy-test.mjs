import assert from "node:assert/strict";
import { detectSensitiveDisclosure } from "../src/assistantQuery.ts";

assert.equal(detectSensitiveDisclosure("My password is hunter2"), "password");
assert.equal(detectSensitiveDisclosure("UPI PIN: 1234"), "pin");
assert.equal(detectSensitiveDisclosure("OTP is 123456"), "otp");
assert.equal(detectSensitiveDisclosure("card CVV 123"), "card-security-code");
assert.equal(detectSensitiveDisclosure("পাসওয়ার্ড হলো secret"), "password");
assert.equal(detectSensitiveDisclosure("ओटीपी: 123456"), "otp");
assert.equal(detectSensitiveDisclosure("পিন: ১২৩৪"), "pin");
assert.equal(detectSensitiveDisclosure("ओटीपी: १२३४५६"), "otp");
assert.equal(detectSensitiveDisclosure("What is an OTP?"), null);
assert.equal(detectSensitiveDisclosure("How do I reset my password?"), null);
assert.equal(detectSensitiveDisclosure("My monthly income is 25000"), null);
assert.equal(detectSensitiveDisclosure("Need help with UPI payment"), null);
console.log("PASS: 12 AI Mitra sensitive-disclosure checks");
