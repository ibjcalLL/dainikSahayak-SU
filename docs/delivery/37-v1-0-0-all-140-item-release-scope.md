# v1.0.0 release scope — all 140 SR-03/SR-04 items

Status: **scope approved by the application owner; implementation and formal acceptance remain incomplete.**

Approval: 2026-12-28  
Product: **Dainik Sahayak Supreme Ultra — Daily Helper**  
Application owner: **Dr. Patitpaban Pal**  
Permanent Android application ID: `in.dainiksahayak.supremeultra`

## 1. Binding scope decision

The v1.0.0 release target is the complete 140-item platform scope:

- **SR-03: all 38 shared platform capabilities** (`01`–`38`).
- **SR-04: all 102 service modules** (`mod_01`–`mod_102`).

This supersedes the previously proposed bounded-core subset. No item is intentionally deferred from the v1.0.0 target merely to reduce release scope.

This decision defines what must be delivered; it does not change any item's implementation, integration, test, dependency, review, or formal acceptance status. Catalogue entries, specification drafts, mappings, source/test path presence, dashboard cards, owner assignment, CI success, and signed build artifacts are not proof that a capability or module is complete.

## 2. Authoritative per-item registers

Maintain separate, individually traceable records in these authoritative matrices:

- `docs/delivery/stable-release-capability-evidence-matrix.json` — all 38 SR-03 capabilities.
- `docs/delivery/stable-release-module-acceptance-matrix.json` — all 102 SR-04 modules.
- `docs/delivery/29-stable-release-master-acceptance-matrix.json` — programme-level baseline and cross-track evidence.

Each record must retain its canonical ID and owner and record evidence against the exact commit SHA under review. Do not infer acceptance from aggregate counts or neighbouring items.

## 3. Mandatory acceptance gates for every one of the 140 items

An item may be formally accepted only when all applicable gates below have explicit passing evidence:

1. **Specification and contract:** approved feature-specific contract, scope, inputs/outputs, user journeys, failure behaviour, non-goals, data classification and measurable acceptance criteria.
2. **Implementation:** working feature-specific production-intended source; no placeholder, mock, synthetic-only or catalogue-only behaviour represented as complete.
3. **Automated verification:** focused positive, negative, boundary, validation, authorization, regression and contract tests executed and passing. Record commands/results and exact commit.
4. **Persistence and data integrity:** required persistence, migration, backup/restore, retention, deletion, idempotency and recovery verified where applicable.
5. **Authentication and authorization:** authenticated identity, least privilege, server-side authorization, consent and audit controls verified for all protected operations; no client-only trust boundary.
6. **Integration and dependencies:** required SR-03 shared services, SR-04 workflows, backend APIs and external providers integrated; dependency direction and readiness verified. Provider-dependent behaviour requires authorized sandbox/production evidence; otherwise it must remain unavailable and must not be claimed as delivered.
7. **User experience:** dedicated purpose-built interactive module dashboard/workflow, unified navigation integration, mobile/responsive behaviour, accessibility and all supported language journeys verified as applicable.
8. **Security and privacy:** threat/risk review, secrets handling, data minimization, encryption, abuse/failure paths and independent specialist review passed at the item's risk tier.
9. **Domain and operational readiness:** applicable legal, financial, health, government, marketplace or other domain review; monitoring, support, incident handling and operational runbook evidence.
10. **Release evidence and sign-off:** immutable evidence links, reviewer identities, exact commit SHA, all findings closed or explicitly risk-accepted by authorized independent reviewers, and formal item-level acceptance recorded.

A gate that is not applicable must include a reason and reviewer. A missing, pending, failed or unverified gate blocks formal acceptance.

## 4. Programme release gates

The v1.0.0 release cannot be authorized as complete until:

- SR-03 formal acceptance is **38/38**.
- SR-04 formal acceptance is **102/102**.
- All 140 items have verified required shared-service/module integration and dependency readiness.
- The unified workspace and all 102 purpose-built module dashboards/workflows meet the approved architecture and applicable UX criteria.
- Full application-level security, privacy, accessibility, multilingual, performance, resilience, backup/restore and operational verification passes.
- The signed APK and AAB are generated from the approved exact commit, cryptographically verified, checksum-recorded and physically tested on the supported Android device/OS matrix.
- Release notes, support readiness, rollback/recovery and any required regulatory/provider approvals are complete.
- The application owner authorizes release after independent technical and specialist acceptance evidence is complete.

Passing CI, building a signed candidate, or receiving application-owner scope approval does not waive these gates. Public distribution remains a separate explicit release authorization.

## 5. Delivery sequence

1. Reconcile all 140 records against current specifications, source, tests, UI and integration paths; preserve accurate status.
2. Close specification and contract gaps, risk classifications and dependency validation.
3. Implement missing SR-03 shared capabilities in dependency-aware batches.
4. Implement all SR-04 modules and dedicated dashboards in dependency order, integrating shared SR-03 services.
5. Execute per-item tests and cross-module end-to-end/regression verification continuously.
6. Complete independent security, privacy, accessibility, localisation and domain reviews.
7. Record formal acceptance per item on exact commits; do not batch-accept by inference.
8. Complete full-app and physical-device release QA, then build and verify signed release candidates.
9. Authorize public distribution only after every mandatory programme gate passes.

## 6. Speech and voice-command release allocation

The application owner's approved release split is:

- **v1.0.0 includes basic, working speech and safe voice commands** as part of the all-140-item target. Minimum scope: user-invoked microphone input; speech-to-text and spoken replies where supported; verified language/device capability with text fallback; visible listening state; transcript preview, correction and cancellation; safe read-only commands such as help, catalogue search and opening a named dashboard after intent resolution; and explicit permission/disclosure controls.
- **v2.0.0 expands to advanced voice-command experiences**, including richer contextual conversation, broader cross-module voice-to-action orchestration, more robust code-switching and verified offline speech models. Advanced functionality must not be used to defer the basic v1.0.0 voice requirements.
- Banglish and Hinglish are interaction/transliteration modes; do not claim independent speech-engine support without measured evidence.
- Consequential actions (payments, submissions, signatures, sharing, purchases, cancellations and other external or irreversible operations) require readable review and explicit confirmation. Speech recognition alone is never authorization.
- No always-on/background listening, covert recording or voice biometrics. Microphone permission is requested only when the user invokes voice input.
- Basic speech/voice is not accepted merely because browser APIs or UI controls exist. Android/WebView compatibility, supported locales, permission grant/deny/revoke, text fallback, privacy, transcript handling, command authorization and physical-device evidence must pass before the relevant item is accepted.

Trace this scope to the relevant SR-03 capabilities (including 01, 02, 03, 04, 07 and 29), AI-02 Voice-to-Action, and SR-04 mod_52 Voice Typing & Dictation. Maintain each item's own evidence and acceptance status; this allocation does not automatically accept any item.

## 7. Current baseline and honesty rule

At the time of this scope decision, the repository's existing acceptance registers report **0/38 SR-03 capabilities and 0/102 SR-04 modules formally accepted**. Their source/test evidence inventories show partial implementation only. These baseline values must be refreshed through evidence-based audits, not changed by this approval.

**The target is all 140; the release claim is earned only by passing all 140 individual gates.**