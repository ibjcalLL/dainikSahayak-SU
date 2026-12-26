# First Stable Release Program Baseline — Dainik Sahayak Supreme Ultra

- Decision: Owner-directed progression from successful prototype to First Stable Release engineering.
- Scope baseline: 102 service modules (mod_01–mod_102) and 38 shared platform capabilities.
- Status: Engineering mobilisation started; this is not a release-completion declaration.
- Product surfaces: Android and Web, sharing one authenticated API and data platform.
- Primary language scope: Bengali, Banglish, Hindi, Hinglish and English.
- Android floor: Android 12 / API 31+; physical acceptance target: Redmi 13C 5G.
- Browser acceptance targets: Chrome, Firefox, Edge and Safari (record OS and browser versions separately).

## 1. Owner-directed product scope

The First Stable Release programme must deliver the complete approved catalogue:
- All 102 service modules, retaining exact IDs and names in `docs/modules/01-master-service-module-catalogue.md`.
- All 38 shared platform capabilities in `docs/platform/01-shared-platform-capability-register.md`.
- One account and shared profile/preferences/consent model across Android and Web.
- Dainik Sahayak AI Mitra for multilingual voice/text assistance, navigation, onboarding, workflow guidance and contextual help.
- Offline-first essential workflows, durable sync and explicit online-only state where external services are required.
- Domestic-first village artisan marketplace (mod_102); international payments, shipping and export features remain staged behind country/provider/legal gates.

All catalogue items remain in the First Stable Release programme scope. Delivery is phased by dependency and risk; a module is not declared Stable until its own implementation, domain review, security/privacy approval, tests and acceptance evidence pass. High-risk banking, identity, government, legal, health, payment and marketplace actions remain safely constrained until authorised providers and specialist approvals exist.

## 2. Architecture baseline

- Web client: React, TypeScript, Vite and Capacitor Android packaging.
- Backend: FastAPI / Python 3.12, versioned REST contracts.
- Primary database: PostgreSQL with ordered, repeatable migrations.
- Local/offline storage: encrypted platform-appropriate storage; local schema versioning and durable sync queue.
- Shared service catalogue and capability registry are database-backed and exposed read-only until governed admin workflows are implemented.
- Provider adapters are isolated, consent-aware and replaceable. No external provider availability or access is assumed.
- AI Mitra must call authenticated, authorised module contracts; it cannot bypass permissions, validation, consent or high-impact human confirmation.

Architecture decisions that change these baselines require a recorded decision and compatibility/security review.

## 3. Current engineering starting point

Already present and verified in the repository:
- Reproducible web package lock and successful web source/build CI.
- Capacitor Android project and Gradle wrapper generated and committed by CI; unsigned debug APK build evidence exists.
- FastAPI service scaffold, PostgreSQL core schema, module registry, production configuration guards, Docker build and API readiness checks.
- Hash-pinned Python runtime/development requirements.
- Conflict-audit and Indic-language smoke tests.

New mobilisation work in this commit:
- Migration `0003_stable_release_catalogue_seed.sql` seeds exact approved names for all 102 modules and all 38 shared capabilities.
- `GET /api/v1/capabilities` exposes the database-backed capability catalogue.
- API CI applies all migrations twice and verifies 102 named modules and 38 capabilities through SQL and HTTP smoke checks.

These foundations are not evidence that module business workflows, authentication, sync, AI, external integrations or production operations are complete.

## 4. Delivery waves (all 102 modules remain in scope)

### Wave 0 — Release control and product governance
- Confirm product owner, domain owners, security/privacy reviewers and release authority.
- Convert all catalogue specifications into reviewed, testable contracts.
- Resolve module overlap, risk tier, data classification, retention, consent, offline class and dependencies.
- Baseline supported device/browser/locale matrix and performance/accessibility thresholds.

### Wave 1 — Shared platform core
- Identity, account lifecycle, recovery, session management and resource-level authorisation.
- Consent, purpose limitation, audit, data export/deletion and retention.
- Database migration controls, API contracts, service/capability catalogue and observability.
- Client shell, design system, localisation, accessibility and secure local persistence.
- Offline queue, idempotency, conflict resolution, sync state and recovery.

### Wave 2 — Core service domains
- Personal/family/household, documents and reminders.
- Education/employment and document drafting.
- Finance/business calculators and ledgers, with clear non-advisory boundaries.
- Agriculture/rural service workflows.
Each module is delivered as a vertical slice: client journey → API → persistence → permissions/consent → offline behaviour → tests → support/audit.

### Wave 3 — Specialist and regulated domains
- Identity/government, banking, payments, health, legal, insurance, public grievance and marketplace workflows.
- Require specialist review, provider verification, explicit consent, threat modelling, legal/jurisdiction checks and human confirmation for consequential actions.
- mod_71 starts with user-provided statement imports and explicitly authorised integrations only.
- mod_100 must be implemented as a digital account safety assistant unless a separate security design approves a password vault.
- Health/legal assistance must not replace qualified professionals.

### Wave 4 — AI Mitra and cross-module automation
- Multilingual text/voice, speech adapters, onboarding and guided workflows.
- Tool access through authenticated module APIs, with policy checks and user confirmation.
- Recommendations, form autofill and cross-module workflows only where source data, consent and action boundaries are clear.

### Wave 5 — Marketplace and external adapters
- mod_102 domestic artisan marketplace first, with seller verification, moderation, reporting, dispute and fulfilment processes.
- UPI, eSign, DigiLocker, government, SMS/email/push and other integrations only after provider access, security, compliance and end-to-end sandbox tests.
- International storefront, payment, shipping, customs and export features follow country-by-country launch approval.

### Wave 6 — Release hardening and acceptance
- Functional, integration, contract, migration, security, privacy, accessibility, localisation, performance, resilience and recovery tests.
- Physical Redmi 13C 5G testing and named Chrome/Firefox/Edge/Safari target tests.
- Signed release build, SBOM/provenance, backup/restore drill, incident/support readiness and release decision dossier.

## 5. Definition of Done — every module

A module may be marked implemented only when its reviewed specification is linked to:
1. Module owner and bounded context.
2. User journeys, functional/non-functional acceptance criteria and exclusions.
3. Request/response schemas, validation, error semantics and API version.
4. Authentication, record-level authorisation, consent and audit events.
5. Data classification, encryption, retention, export/deletion and migration policy.
6. Offline action manifest, sync/idempotency/conflict policy, or explicit online-only rationale.
7. Provider dependencies and safe failure/timeout/retry behaviour.
8. Localised, accessible client experience and AI Mitra permission boundaries.
9. Unit, integration, contract, security and regression test evidence.
10. Domain, privacy/security and release acceptance sign-offs appropriate to its risk tier.

Catalogue presence, a seeded database row or a generic CRUD endpoint does not satisfy this definition.

## 6. Release gates

| Gate | Required evidence |
|---|---|
| G0 Scope and governance | Approved complete catalogue, owners, risk and decision rights |
| G1 Platform foundation | Auth, authorisation, consent, audit, migrations, API and client shell tests |
| G2 Module completion | Per-module DoD evidence for all 102 IDs |
| G3 Shared capability completion | Per-capability DoD evidence for all 38 IDs |
| G4 Cross-platform acceptance | Android device and all required browser-family execution evidence |
| G5 Security/privacy/domain | No unresolved release-blocking findings; specialist approvals |
| G6 Operations | Production deployment controls, monitoring, backups, restore and incident runbooks |
| G7 Release approval | Signed artifact, SBOM/provenance, checksums and explicit release authority decision |

No gate is passed by documentation alone. Production credentials, real user data, public distribution and release signing are not inferred from this progression decision.

## 7. Progress reporting rules

Report separately:
- Catalogue/specification coverage.
- Code implementation coverage.
- Automated test coverage and CI status.
- Physical/browser acceptance.
- Security/privacy/domain approvals.
- Release readiness.

Do not collapse these into one percentage. Do not call a planned, scaffolded or database-seeded module implemented.

## 8. Immediate next work package

WP-SR-01: complete the catalogue/API foundation and CI proof:
- Verify migration 0003 is idempotent.
- Verify all 102 exact module names and all 38 capability names match the source-of-truth files.
- Verify module and capability API responses.
- Add schema/contract tests and record CI evidence.
Then WP-SR-02 starts identity, account lifecycle, authentication and resource-level authorisation design/implementation.

## 9. SR-02 identity and session security foundation — CI verified

Committed:
- Migration `0004_identity_session_security.sql` adds account email/verification metadata, password credential storage, revocable server-side sessions and hashed one-time identity challenges.
- Password credentials are designed for Argon2id hashing; opaque session tokens are generated with a cryptographically secure random source and stored as SHA-256 digests only.
- Added unit tests for password hashing/verification, minimum password length and opaque session-token handling.
- Added the Argon2 password-hashing dependency to the source requirements.
- API CI schema assertion now expects 13 core tables, including credentials, sessions and identity challenges.

Security boundary:
- Public registration/login/recovery routes are intentionally not exposed yet. They must not be enabled until the project selects and configures an approved email/phone verification and recovery delivery provider, defines account proofing and abuse controls, and completes independent security review.
- No passwords, raw session tokens, identity documents or production credentials are committed.
- This is identity/session infrastructure, not a claim that user sign-in or account recovery is complete.

CI evidence for this increment:
- API verification run `51935235140` passed: hash-verified dependencies, explicit pwdlib availability, Python tests/compile, migrations applied twice with 13-table assertion, production API container build, and FastAPI/PostgreSQL readiness smoke tests.

### CI follow-up — dependency lock sequencing

The identity/session security verification run initially used the pre-authentication dependency lock and failed during test collection because `pwdlib` was not installed. The dependency-lock bootstrap subsequently completed successfully, regenerated the hash-pinned runtime and development locks with `pwdlib` and Argon2 dependencies, and passed its tests, migration, Docker build, and API readiness checks. The fresh verification run `51935235140` used the regenerated locks and passed all verification steps; the sequencing issue is closed.


## 10. SR-03 multilingual dashboard shell — implementation in progress

- Updated `apps/web/src/App.tsx` so the dashboard shell's navigation label, prototype/status text, task summary, task form, AI Mitra guidance, restricted admin-area explanations and footer are drawn from a typed language dictionary.
- Added coverage for English, Bengali, Banglish, Hindi and Hinglish; the document language tag is updated with the selected language and the task input carries the selected script's language tag.
- This is a client-shell localisation increment, not proof that all 102 modules, all service-generated content, speech recognition, or backend messages are translated.
- The dashboard remains a synthetic prototype: task data is still in-memory and resets on reload; no account or production service has been added.
- CI verification: web run `51935429972` passed; Android debug APK run `51935429992` passed, including source checks, Capacitor sync, Android SDK policy, debug APK build, checksum generation and artifact upload. These runs validate the dashboard build/package path, not physical device acceptance or complete localisation.

## 11. Catalogue API regression coverage — implementation in progress

- Added `apps/api/tests/test_catalog.py` with isolated route tests for the complete 102-row module catalogue and 38-row shared capability catalogue.
- Tests assert stable first/last identifiers and that seeded catalogue rows remain in the `planned` lifecycle state until implementation evidence exists.
- Commit: `86c7c32f3ac149fd4b92e54677abb4928bc39b28`.
- API verification run `51935545427` and dependency bootstrap run `51935545391` were queued after this commit; wait for the API verification result before marking the regression tests passed.


## 12. SR-03 dashboard CI and Android packaging evidence

- Web verification run: `51935429972` — passed.
- Android debug APK run: `51935429992` — passed.
- Android artifact ID: `17906798761`; size: 4,176,023 bytes; SHA-256: `82b633bf42ac41cf096cb47d5c0c665f4bf8e69ce3504db3ed2b2bfcdf194bed`.
- Artifact is an unsigned debug APK. It is not a signed production release and has not been physically accepted on the Redmi 13C 5G.

## 13. Catalogue API regression tests — fixture correction in CI

- New tests cover the 102 module rows and 38 shared capability rows, including planned lifecycle assertions.
- First regression run `51935545427` exposed a test-double shape mismatch (mapping rows versus attribute-access rows), not a production route failure.
- Corrected fake SQL result rows to expose both SQLAlchemy-style `_mapping` and attribute access. Commit: `979909f4fd7f490a34a063de5394cd1663074651`.
- Fresh API verification run `51935703832` passed all steps, including Python tests/compile, migrations twice, production API container build and FastAPI/PostgreSQL readiness smoke test. Dependency lock bootstrap run `51935703870` also passed.


## 14. First service vertical slice — mod_01 Leave Application

Implementation started:
- Added `POST /api/v1/modules/mod_01/draft`.
- Validates applicant/recipient/institution, reason, date range and optional details.
- Returns an editable English leave-application draft with an explicit not-saved notice.
- Rejects an end date earlier than the start date.
- Does not persist submitted personal information and does not submit the application to a school or employer.
- Implementation files: `apps/api/src/dainik_sahayak_api/modules/leave_application.py`, router registration in `main.py`, tests in `apps/api/tests/test_module_01_leave_application.py`.
- Code commits: `26fd11b4bfd58062962f0290791654b0cf0aa8a9`, `1d49338fba30d076755f1eb600f86e09f38c0051`, `2691efb512005a65113234b9d3e1630022e4e384`.
- CI run `51935914746` is queued for the final test commit; module implementation must not be marked verified until it passes.
- Scope limitation: current first increment generates English drafts only. Bengali, Banglish, Hindi and Hinglish output, web/mobile UI integration, document export, user save/history, permissions and acceptance testing remain outstanding.


## 15. mod_01 language expansion

The first leave-application draft endpoint now accepts the five approved language/script codes:
- `en` — English
- `bn` — Bengali
- `bn-Latn` — Banglish (Bengali transliteration)
- `hi` — Hindi
- `hi-Latn` — Hinglish (Hindi transliteration)

Each has a reviewed deterministic letter template; user-entered names and reason/details are preserved as supplied. Unsupported language codes are rejected. This is template-based drafting, not machine translation or AI-generated legal advice. The output remains an unsaved draft and is not submitted externally.

Code commits:
- `86e9085d3fe9063733fe8230bd92fb9f9cc7b43a` — five language templates.
- `5707adc9647f17b616a4be797d565766a49f4c8b` — five-language and invalid-language tests.

CI run `51936047873` is queued against the latest test commit. Earlier run `51935914746` passed Python test and compile steps, but its database/container stages were cancelled/skipped; it is not treated as a full verification pass. Do not mark mod_01 verified until the latest full workflow completes successfully.


## 16. mod_01 dashboard integration and API browser security

Web dashboard integration:
- Added a responsive leave-application form component and mounted it in the dashboard.
- Form submits to `POST /api/v1/modules/mod_01/draft`, mapping the selected dashboard language to the five approved API language codes.
- Displays validation/network errors, renders the generated letter, and provides a copy action.
- Form fields include applicant, recipient, school/office, reason, start/end dates and optional details.
- The draft remains in browser component state only; no account save, backend persistence, PDF export or external submission is implemented.
- The web client uses optional `VITE_API_BASE_URL`; deployment must set this to the API origin when web and API are hosted separately.

Web CI:
- Run `51936179293` passed for commit `2bba7c62eebc126ff3b1e951c75916b4b255323b`.
- Android debug build for the integrated form is run `51936179360`; it was pending at the time of this update.

API CORS hardening:
- Added configurable `CORS_ORIGINS`, development defaults limited to localhost Vite origins.
- API allows only GET, POST and OPTIONS with Content-Type and disables credentialed cross-origin requests.
- Production configuration rejects wildcard CORS origins; operators must explicitly set approved web origins.
- Added preflight and production wildcard-rejection tests.
- Latest API verification run `51936238360` queued against commit `06a2e5e8533a21092c531b4af3288ec06d87fe67`. The earlier mod_01 API verification `51936047873` passed before CORS hardening; the new CORS changes must pass fresh CI before being treated as verified.


## 17. Verification checkpoint and next module vertical slice

API security verification:
- Run `51936238360` passed for commit `06a2e5e8533a21092c531b4af3288ec06d87fe67`.
- All API tests and Python compile checks passed.
- Hash-verified dependencies installed successfully.
- Database migrations applied twice and schema checks passed.
- Production API container image built and FastAPI/PostgreSQL readiness smoke test passed.
- Configured-origin CORS preflight and production wildcard-origin rejection tests passed.

Android dashboard APK:
- Run `51936179360` passed for commit `2bba7c62eebc126ff3b1e951c75916b4b255323b`.
- Includes the mod_01 web dashboard form.
- APK is unsigned debug output; no physical Redmi 13C 5G test has been recorded.

Next module vertical slice — mod_10:
- Exact catalogue name: Loan EMI & Total Interest Calculator.
- Added `POST /api/v1/modules/mod_10/calculate`.
- Supports reducing-balance EMI calculation, zero-interest case, INR display, principal, total payment and total interest.
- Bounds principal, annual interest rate and tenure; result is not persisted.
- Includes illustrative-calculation disclaimer; this is a calculator, not a lender quote or recommendation.
- Added tests for a standard 12-month example, zero-interest case and invalid principal.
- API verification for this module is pending; no module completion claim until CI and acceptance evidence pass.


## 18. mod_10 backend verification and dashboard integration

Backend implementation:
- Exact catalogue name: `Loan EMI & Total Interest Calculator`.
- Endpoint: `POST /api/v1/modules/mod_10/calculate`.
- Reducing-balance EMI formula with zero-interest support.
- Response includes monthly EMI, total payment, total interest, principal and INR currency.
- Input bounds: principal greater than zero up to INR 1,000,000,000; annual interest 0–100%; tenure 1–600 months.
- Calculation is not persisted. Response includes an illustrative-estimate disclaimer.
- Tests cover a 12-month INR 100,000 example at 12%, a zero-interest case, and invalid principal.
- Full FastAPI/PostgreSQL verification run `51945726240` passed for commit `f6260d678a0152083d85a762bab4bd0a9ac6c2c9`, including test/compile checks, migrations, container build and readiness smoke test.

Dashboard integration:
- Added `apps/web/src/LoanEmiCalculator.tsx` and mounted it in the dashboard.
- Added INR summary display for monthly EMI, total interest and total payment.
- The web form calls the mod_10 API and displays errors; result remains unsaved.
- Latest web verification run `51945865176` passed for the combined dashboard source at commit `cee16394ee65e733851d2a9c0d973c0333306679`.
- Android debug APK run `51945865196` remains pending for that same commit; no APK success claim is made yet.
- The earlier web run `51945838605` was cancelled during rapid commits and is not treated as evidence.


## 19. Shared capability 13 — service catalogue search (implementation in verification)

- Added `GET /api/v1/search?q=<term>` for searches of approved service module IDs and display names.
- Added `ServiceSearch.tsx` to the dashboard, with minimum-two-character input, result list, loading/error states and explicit scope notice.
- Search is limited to the 102-entry service catalogue. It does not search user records, execute services or imply that a listed module is implemented.
- Added backend regression coverage for matching by module name and module ID.
- Web verification run `51946363357` passed on commit `e1de0de2d8c711e01ffe238866303b55fda0f56f`.
- API verification run `51946325799` is still in progress; its test and Python compile steps passed, with PostgreSQL migration/container/readiness steps still running at the last check.
- Android debug APK run `51946363392` is queued for commit `e1de0de2d8c711e01ffe238866303b55fda0f56f`.


## 17. SR-03 catalogue discovery expansion and SR-08 client hardening

Implemented in the latest source increment:
- Added `GET /api/v1/search/capabilities?q=...` to search the approved 38 shared capability IDs and exact display names; the existing service-module search remains separate and backward-compatible.
- Updated the dashboard search panel to query both catalogues and render service and shared-capability results in separate groups.
- Added regression coverage for capability search by ID and display-name text.
- Removed a hardcoded admin username from the prototype dashboard; the inactive profile now displays “Not configured”. No admin authentication or privileged access was enabled.

Verification status at documentation time:
- Previous source SHA `e1de0de2d8c711e01ffe238866303b55fda0f56f`: web verification `51946363357` passed; API verification `51946325799` passed; Android debug APK `51946363392` passed.
- The latest catalogue-search source increment is at SHA `46e7c8431117bd37b33d64caac248677422d76f8`.
- Latest-source web verification `51946910077`, Android debug APK `51946910109`, and API dependency-lock bootstrap `51946894765` were pending/in progress when recorded. Do not treat them as passed until completed.
- Latest APK from the preceding source SHA is an unsigned debug build. It does not establish Redmi 13C 5G physical acceptance, browser-family acceptance, signing, or production readiness.

Scope boundary:
- This increment advances catalogue discovery and removes one hardcoded prototype admin identifier. It does not implement AI inference/voice, durable offline storage or synchronisation, provider integrations, or the full 102 module workflows.


## 20. Latest-source APK evidence and mod_34 initial vertical slice

Latest-source build evidence:
- Android debug APK workflow run `51946910109` passed for source SHA `46e7c8431117bd37b33d64caac248677422d76f8`.
- Artifact: `dainik-sahayak-android-debug`, artifact ID `17911603613`, size 4,179,659 bytes.
- Artifact service digest: `sha256:e0c95f94211d6636b58a8e5b5dda2ca43ed4e2ac4e4bfe6a9b0b9e1a1c94b49c`.
- Workflow generated a SHA-256 manifest and uploaded it with the unsigned debug APK.
- Latest-source web verification run `51946910077` passed. Its source audit scanned 353 supported text/source/configuration files, found no merge-conflict blocks or byte-identical source/configuration files, and passed 6/6 conflict-audit and 12/12 client-secret scanner fixtures.
- API/PostgreSQL verification run `51946897856` passed tests, Python compile checks, hash-verified dependency installation, repeated migrations/schema checks, production container build and readiness smoke test.
- These CI results do not establish physical-device, browser-family, signing or production-release acceptance.

mod_34 initial vertical slice:
- Exact catalogue name: `Shop Offer & Festival WhatsApp Banner`.
- Added `POST /api/v1/modules/mod_34/draft` with bounded shop name, offer title/description, price text, validity dates and optional terms.
- Added date-range and field validation, API regression tests and a dashboard form with editable generated copy.
- This first slice is English-only, in-memory/not saved, and explicitly does not generate a banner image or send a WhatsApp message. It is not full module acceptance or a release approval.
- Formal domain, privacy, accessibility and localization review remains pending; all prices, dates and terms are user-provided and must be checked by the user.
- Fresh CI for this increment is required before it is treated as verified.


## 21. mod_34 formatting hardening and CI checkpoint

- Corrected the promotional-copy formatter so output contains real line breaks rather than literal escape sequences.
- Required text fields are now trimmed and whitespace-only values are rejected; optional terms are trimmed.
- Added regression tests for exact multiline output, whitespace-only rejection, trimming, date-order validation and unsupported-language rejection.
- Backend source commit: `b0f32578c7a155312398f0a935fa85f5e64e2a43`.
- Regression test commit: `9ffd6b6374046f08f796d088be53fca73b09bda0`.
- API/PostgreSQL verification run `51948410214` passed for the test commit, including hash-verified dependency installation, Python tests/compile checks, migrations applied twice, production API container build and FastAPI/PostgreSQL readiness smoke test.
- The lockfile bootstrap run `51948410209` was still installing hash-verified development dependencies at the time of this checkpoint; it is not marked passed here.
- Web verification run `51948159395` passed for dashboard commit `5ec7cf03684964e4312268811a77e4c5715b8a5b`.
- Android debug APK run `51948159427` passed for that same dashboard commit. Artifact ID `17912575768`, size 4,180,078 bytes, service digest `sha256:edfecc4e5695b258a141d736bbcc8d247b9ce0d48867fcc6e83777fd6752d281`.
- The APK contains the mod_34 dashboard form, but predates the backend-only formatting/whitespace hardening commits. The API verification above covers the later backend/test source. The APK is unsigned debug output; physical Redmi 13C 5G testing, browser acceptance, signing and production readiness remain outstanding.
- mod_34 remains an initial English-only draft-copy slice, not a complete banner-generation or WhatsApp-delivery module. It does not persist drafts, generate images or send messages.


## 6.2 mod_06 — Job Biodata / Resume Builder initial vertical slice

- Backend endpoint: `POST /api/v1/modules/mod_06/draft`.
- Backend implementation: `apps/api/src/dainik_sahayak_api/modules/resume_builder.py`; registered in the FastAPI application.
- Dashboard: `apps/web/src/ResumeBuilder.tsx`, mounted in `App.tsx`.
- Captures full name, contact details, professional summary, skills, education and optional work experience.
- Produces an editable English plain-text draft; user can edit the generated result and copy it.
- Required values are trimmed and whitespace-only values rejected; optional blank experience is omitted.
- Explicit data boundary: endpoint returns `persistence: not_saved`; this prototype does not retain the submitted details, create a PDF, or submit a job application.
- Regression coverage includes exact section output, required-field whitespace rejection, trimming and optional experience omission.
- Backend/API and PostgreSQL verification passed for source commit `f62e3d526455dc4a905782184e5e16ba6f2fd94a`.
- Web source verification and production bundle passed for frontend source commit `26601f661117dbd66d12d37b64619ec185b8a478`.
- Android debug APK workflow for the latest frontend source is queued behind an earlier APK build; no artifact for `26601f6` is confirmed yet.
- This is an initial vertical slice, not full module acceptance. PDF export, templates, multilingual resume generation, durable user storage, privacy review and physical-device acceptance remain out of scope or pending.



## 6.3 SR-05 / SR-06 initial implementation increments

### SR-05 — Dainik Sahayak AI Mitra (initial deterministic guide)

- Added `apps/web/src/AiMitra.tsx` and mounted it on the dashboard.
- UI copy follows the selected app language: Bengali, Banglish, Hindi, Hinglish or English.
- Searches the approved module catalogue through `GET /api/v1/search` and presents matching module IDs and exact catalogue names.
- Provides a deterministic help response and explicit boundaries: no LLM inference, voice capture, external action, account access, application submission or payment.
- This is a safe navigation/search prototype, not the complete AI Mitra. Speech-to-text, text-to-speech, model/provider integration, contextual module tools, authenticated permission checks, conversation privacy controls and end-to-end multilingual quality evaluation remain pending.

### SR-06 — Offline-first capability (initial local persistence increment)

- Added `apps/web/src/taskStore.ts` using IndexedDB for durable browser-local dashboard task storage.
- Dashboard hydrates tasks from IndexedDB and writes task changes locally; it no longer depends only on in-memory React state.
- UI disclosure states that task data stays in the current browser/device, is not uploaded or synced, and is not encrypted. Browser data clearing may remove it.
- This is local persistence only. It is not encrypted storage, a cross-device sync engine, a durable server queue, conflict resolution, idempotent replay, backup or recovery. Those remain pending and are required before SR-06 acceptance.
- Automated web verification for this increment is pending at the time of this record.



### SR-03 — Privacy controls increment (capability 17)

- Added `apps/web/src/PrivacyControls.tsx` for JSON export and explicit-confirmation deletion of the dashboard's local task list.
- Scope is deliberately limited to local browser tasks; it does not claim account-wide export/deletion or server-record erasure.
- UI identifies the limited scope and warns that downloaded exports should be kept private.
- Automated verification for the latest combined dashboard source is queued; this capability is not yet accepted.

