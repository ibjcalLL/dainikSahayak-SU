import assert from "node:assert/strict";
import { getNetworkProfile, lowDataRequestInit } from "../src/networkProfile.ts";

const cases = [
  {
    name: "offline takes precedence over stale connection hints",
    input: { onLine: false, connection: { effectiveType: "4g", saveData: false } },
    expected: { label: "offline", reason: "offline", constrained: true }
  },
  {
    name: "explicit data saver is respected",
    input: { onLine: true, connection: { effectiveType: "4g", saveData: true } },
    expected: { label: "reduced-data", reason: "data-saver", constrained: true }
  },
  {
    name: "slow 2g is constrained",
    input: { onLine: true, connection: { effectiveType: "slow-2g" } },
    expected: { label: "reduced-data", reason: "slow-2g", constrained: true }
  },
  {
    name: "2g is constrained",
    input: { onLine: true, connection: { effectiveType: "2g" } },
    expected: { label: "reduced-data", reason: "2g", constrained: true }
  },
  {
    name: "3g is treated as reduced data",
    input: { onLine: true, connection: { effectiveType: "3g" } },
    expected: { label: "reduced-data", reason: "3g", constrained: true }
  },
  {
    name: "low measured downlink is constrained",
    input: { onLine: true, connection: { effectiveType: "4g", downlink: 0.8 } },
    expected: { label: "reduced-data", reason: "low-downlink", constrained: true }
  },
  {
    name: "high measured latency is constrained",
    input: { onLine: true, connection: { effectiveType: "4g", rtt: 1200 } },
    expected: { label: "reduced-data", reason: "high-latency", constrained: true }
  },
  {
    name: "missing hints remain standard rather than guessed",
    input: { onLine: true },
    expected: { label: "standard", reason: "normal", constrained: false }
  }
];

for (const item of cases) {
  const actual = getNetworkProfile(item.input);
  assert.equal(actual.label, item.expected.label, item.name);
  assert.equal(actual.reason, item.expected.reason, item.name);
  assert.equal(actual.constrained, item.expected.constrained, item.name);
}

const malformed = getNetworkProfile({
  onLine: true,
  connection: { effectiveType: "4g", downlink: Number.NaN, rtt: -1 }
});
assert.equal(malformed.downlinkMbps, null, "invalid downlink hints are discarded");
assert.equal(malformed.rttMs, null, "invalid RTT hints are discarded");

const request = lowDataRequestInit(getNetworkProfile({
  onLine: true,
  connection: { saveData: true }
}));
assert.equal(request.credentials, "same-origin");
assert.deepEqual(request.headers, { Accept: "application/json" });
assert.equal(request.cache, "default", "reduced-data mode must preserve normal browser cache policy");
assert.equal(request.priority, "low", "constrained requests use low fetch priority where supported");
const standardRequest = lowDataRequestInit(getNetworkProfile({ onLine: true }));
assert.equal(standardRequest.priority, "auto", "normal requests retain automatic fetch priority");

console.log(`PASS: ${cases.length + 2} network profile and request-policy checks`);

const originalNavigator = Object.getOwnPropertyDescriptor(globalThis, "navigator");
try {
  Object.defineProperty(globalThis, "navigator", { configurable: true, value: undefined });
  assert.deepEqual(getNetworkProfile(), {
    effectiveType: "unknown", saveData: false, downlinkMbps: null, rttMs: null,
    constrained: false, label: "standard", reason: "normal"
  }, "server-side callers without navigator receive a conservative unknown profile");
} finally {
  if (originalNavigator) Object.defineProperty(globalThis, "navigator", originalNavigator);
  else delete globalThis.navigator;
}
console.log("PASS: network profile can be evaluated in a server-side runtime");
