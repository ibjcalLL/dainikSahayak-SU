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

assert.equal(detectSensitiveDisclosure("My password hunter2"), "password");
assert.equal(detectSensitiveDisclosure("passcode: qwerty123"), "password");
assert.equal(detectSensitiveDisclosure("my PIN 1234"), "pin");
assert.equal(detectSensitiveDisclosure("OTP 123456"), "otp");
assert.equal(detectSensitiveDisclosure("card security code 123"), "card-security-code");
assert.equal(detectSensitiveDisclosure("পাসওয়ার্ড secret123"), "password");
assert.equal(detectSensitiveDisclosure("পিন ১২৩৪"), "pin");
assert.equal(detectSensitiveDisclosure("ओटीपी १२३४५६"), "otp");
assert.equal(detectSensitiveDisclosure("Please reset password"), null);
assert.equal(detectSensitiveDisclosure("password manager recommendation"), null);
assert.equal(detectSensitiveDisclosure("How do I change my PIN?"), null);
assert.equal(detectSensitiveDisclosure(""), null);

console.log("PASS: 24 AI Mitra sensitive-disclosure checks");

assert.equal(detectSensitiveDisclosure("Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.payload.signature"), "access-token");
assert.equal(detectSensitiveDisclosure("What does a bearer token do?"), null);
assert.equal(detectSensitiveDisclosure("Bearer short"), null);

assert.equal(detectSensitiveDisclosure("My key is sk-abcdefghijklmnopqrstuvwxyz123456"), "api-key");
assert.equal(detectSensitiveDisclosure("Token ghp_abcdefghijklmnopqrstuvwxyz123456"), "api-key");
assert.equal(detectSensitiveDisclosure("github_pat_abcdefghijklmnopqrstuvwxyz123456"), "api-key");
assert.equal(detectSensitiveDisclosure("How do I create an API key?"), null);

assert.equal(detectSensitiveDisclosure("AWS access key AKIAIOSFODNN7EXAMPLE"), "api-key");
assert.equal(detectSensitiveDisclosure("Google API key AIzaSyAFAKEKEY012345678901234567890123"), "api-key");
assert.equal(detectSensitiveDisclosure("-----BEGIN OPENSSH PRIVATE KEY-----"), "api-key");
assert.equal(detectSensitiveDisclosure("postgresql://demo:fake-password@db.example.invalid/app"), "api-key");
assert.equal(detectSensitiveDisclosure("What is an AWS access key?"), null);
