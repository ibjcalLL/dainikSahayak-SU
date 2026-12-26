# WP-08 — Owner Authorisation: Android 12+ Lightweight Prototype Bootstrap

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Date: 2026-12-26
- App Owner: Dr. Patitpaban Pal
- Developed by: Owner
- Status: Owner direction/authorisation recorded; independent gate approvals remain separate

## 1. Explicit owner direction

The App Owner has explicitly authorised proceeding with the Dainik Sahayak Supreme Ultra functional prototype and Android build preparation, and has directed that the owner should not be asked again for this same permission.

The prototype must represent the intended Stable Version direction and be built with security-first engineering. This owner authorisation permits preparation and implementation work within the bounded, non-production prototype scope, subject to the remaining specialist controls and evidence requirements in this document.

## 2. Confirmed product and platform requirements

- Primary Android OS support floor: **Android 12 / API level 31 and above**. Android 11 and below are outside the primary support target.
- Physical Android test device: **Redmi 13C 5G**.
- Required browser families: **Google Chrome, Safari, Mozilla Firefox and Microsoft Edge**.
- Exact Redmi 13C 5G RAM/storage variant, Android build/security patch and exact browser/host OS versions must still be captured before compatibility claims or acceptance.
- Product quality priorities: lightweight installation/download, low unnecessary memory/CPU/network use, fast startup, responsive interactions, smooth navigation, accessible and easy-to-understand screens, reliable offline operation and safe recovery.
- Keep one shared backend, API contracts and business rules across Android and web.
- Security, privacy, accessibility, localisation and reliability are foundational requirements, not optional later additions.

## 3. Lightweight and performance direction

Engineering should minimise app size without weakening security or usability:
- Prefer a small shared web bundle and local packaged assets; remove unused dependencies, plugins, fonts, images and debug resources from release builds.
- Avoid bundling large AI models, unnecessary media, duplicate runtimes or heavy UI libraries. Use online AI services only through an explicitly approved privacy/security boundary; offline fallback should be lightweight and bounded.
- Enable production minification/tree-shaking and resource optimisation where supported; inspect APK/AAB contents and dependency contribution.
- Defer nonessential features and background work; use event-driven work and platform scheduling rather than continuous polling.
- Paginate/lazy-load large lists and images; cache only necessary data; bound offline queue growth and provide safe cleanup.
- Measure cold start, warm start, memory, CPU, battery, network transfer, screen responsiveness, APK size and offline sync on the actual Redmi 13C 5G.
- Establish numerical budgets before acceptance testing; do not invent a performance pass based only on subjective smoothness.
- Never remove TLS, encryption, authentication, integrity checks, dependency verification or other security controls merely to reduce APK size.

## 4. Governance interpretation

This record confirms the App Owner's product direction and permission to proceed. It does **not** claim that the owner can personally substitute for independent engineering, QA, architecture or security/privacy approval.

| Gate | Current disposition after owner direction |
|---|---|
| P-01 Scope | Owner-approved direction: Android 12+, lightweight/smooth UX and security-first prototype. Exact representative Stable workflow, full inclusion/exclusion list and stop conditions still require scope baseline review. |
| P-02 Owners | Open: named accountable engineering, QA, architecture and independent security/privacy roles plus acceptance are not yet evidenced. |
| P-03 Targets | Partially specified: Redmi 13C 5G and four browser families selected; Android 12/API 31+ support floor set; exact device/build/browser/OS inventory pending. |
| P-04 Stack | Open: candidate stack exists, but exact integrated versions and clean-checkout compatibility experiment remain unverified. |
| P-05 Security/privacy | Open: security-first baseline documented; independent review and implemented-control evidence remain required. |
| P-06 QA/evidence | Open: proposed criteria exist; exact numerical performance budgets, test methods, evidence controls and QA/security acceptance remain required. |
| P-07 Execution | Owner authorisation recorded here. Full multi-role execution authorisation remains Open until all required approvals, scope version, starting commit and time-box are recorded. |

## 5. Build and CI sequencing

- Source scaffolding and bounded prototype implementation may proceed under this owner direction, with synthetic data and no production credentials or live provider integrations.
- The first Android debug APK must be built and verified from a clean checkout using a pinned, compatible toolchain.
- GitHub Actions APK workflow YAML must be created only after the local clean-checkout debug build succeeds and the CI runner/toolchain can be specified reproducibly.
- CI must use least-privilege permissions, pinned third-party actions, no secrets in pull-request builds, dependency/security scans and artifact provenance.
- No release signing key, production deployment, public distribution or real-user data use is authorised by this document.

## 6. Acceptance and progression

The prototype must demonstrate the agreed representative workflow on Redmi 13C 5G (Android 12+ target) and the four browser families, and pass approved functional, security, privacy, accessibility, language, offline/sync, recovery and performance criteria. Results must be tied to commit, build, device/browser versions and artifact checksum. Successful prototype evidence supports a formal Stable Version progression decision; it is not automatic production-release approval.

## 7. Decision record

The App Owner's permission to proceed with the bounded prototype bootstrap is confirmed. Remaining independent roles and approvals must be recorded truthfully; do not mark P-01–P-07 all Approved based solely on this owner direction.
