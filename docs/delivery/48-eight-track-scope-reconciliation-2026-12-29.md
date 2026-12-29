# Eight-track programme scope reconciliation — 2026-12-29

- Audited main commit: `ad51fc65b6a9b47da984e601d23e125b7e84dd0c`
- Audit type: authoritative track-definition and cross-workstream evidence reconciliation
- This is **not** a full source-path, runtime, item-level, integration, test-execution, security, or acceptance audit.

## Executive result

The master acceptance matrix explicitly lists eight programme track IDs (SR-01 through SR-08). Repository evidence supports working definitions for SR-01–SR-06 and SR-08, but **the retrieved authoritative records do not define SR-07**. Do not invent its name, scope, owner, implementation or completion state. Recover its approved definition from the programme owner/decision record before assigning implementation tasks.

The binding v1.0.0 feature scope remains **38 SR-03 shared capabilities + 102 SR-04 service modules = 140 items**. The other track IDs are programme workstreams/engineering foundations and are not additional items in that 140-item count.

## Track-by-track evidence

| Track | Evidence-supported scope | Current evidence disposition |
|---|---|---|
| SR-01 | Catalogue/API foundation: catalogue integrity, API responses and CI proof. | Historical baseline describes the initial work package; re-audit current implementation and acceptance. |
| SR-02 | Identity/session foundation: account lifecycle, authentication, sessions and resource-level authorization. | Migration and security foundation documented; public registration/login/recovery routes remain gated pending provider and independent security review. |
| SR-03 | 38 shared platform capabilities, IDs 01–38. | 37 partial-evidence-only, 1 not verified, 0 accepted in the authoritative SR-03 implementation matrix. |
| SR-04 | 102 service modules, mod_01–mod_102. | 31 partial-evidence-only, 71 not verified, 0 accepted in the authoritative SR-04 implementation matrix. |
| SR-05 | Dainik Sahayak AI Mitra deterministic multilingual guide and catalogue navigation/search. | Initial guide only; not a complete LLM/action-execution platform. |
| SR-06 | Offline-first capability, beginning with local task persistence. | Browser-local persistence only; encryption, cross-device sync, server queue, conflict resolution, replay, backup and recovery remain open. |
| SR-07 | **Unresolved.** The master matrix lists the ID, but the retrieved programme baseline and release-scope records do not provide an approved definition. | Blocked on authoritative scope recovery. No inferred status. |
| SR-08 | Client hardening. The historical increment records capability catalogue search and removal of a hardcoded prototype admin identifier. | Bounded increments only; broader client hardening and acceptance remain open. |

The machine-readable companion records exact evidence paths and explicitly marks the unresolved SR-07 definition.

## Cross-cutting workstreams

| ID | Workstream | Recorded status |
|---|---|---|
| WS-PKG | Freemium, Premium and Family package model | Planned; not implemented/verified |
| WS-SEG | General, senior-citizen and family-inclusive experience | Partial foundations; not accepted |
| WS-BIZ | Small-business and professional business model | Partial module foundations; not accepted |
| WS-INTL | International exposure and country readiness | Planned; not implemented/verified |

Their detailed acceptance gates and dependencies remain in `docs/delivery/43-140-item-reconciliation-and-cross-workstream-tracker.json`. This report does not replace those gates.

## Required next actions

1. Recover and approve the exact SR-07 definition, owner, scope, dependencies and acceptance criteria; do not substitute a guessed title.
2. Reconcile SR-01, SR-02, SR-05, SR-06 and SR-08 against current code, tests, CI and runtime evidence rather than relying on historical baseline statements.
3. Refresh the master acceptance matrix and cross-workstream tracker provenance against current main in a separately auditable change; do not claim this report refreshes their item-level evidence.
4. Maintain SR-03/SR-04 as the 140-item release inventory and preserve all per-item acceptance gates.
5. Carry WS-PKG, WS-SEG, WS-BIZ and WS-INTL as explicit cross-track delivery workstreams with owners, dependencies and evidence.
6. Preserve the existing Capacitor Android architecture; native bridge extensions are permitted, but a wholesale Kotlin/Jetpack Compose migration is not authorized.

## Evidence sources

- `docs/delivery/29-stable-release-master-acceptance-matrix.json` — explicitly lists SR-01 through SR-08 in its scope.
- `docs/delivery/26-first-stable-release-program-baseline.md` — describes WP-SR-01, SR-02, SR-03, SR-05, SR-06 and an SR-08 client-hardening increment.
- `docs/delivery/37-v1-0-0-all-140-item-release-scope.md` — binds the v1.0.0 feature inventory to SR-03 + SR-04.
- `docs/delivery/43-140-item-reconciliation-and-cross-workstream-tracker.json` — records all four cross-workstream definitions and their open gates.

**No track or item is promoted to complete or formally accepted by this reconciliation.**
