# Application Branding and 140-Item Accountability Mandate

- Project / local-language-facing brand: **Dainik Sahayak Supreme Ultra**
- English app name: **Daily Helper**
- Android/web display name: **Dainik Sahayak Supreme Ultra - Daily Helper**
- Accountable Owner and Developer: **Dr. Patitpaban Pal**
- Effective date: 2026-12-28
- Status: Owner-directed project metadata and accountability assignment
- Scope: all 102 service modules and all 38 shared platform capabilities (140 items total)

## 1. Canonical application identity

Use **Dainik Sahayak Supreme Ultra** as the primary product name and **Daily Helper** as its English name. Where a single display string is required, use **Dainik Sahayak Supreme Ultra - Daily Helper**. Apply this consistently to Android launcher/app labels, Capacitor metadata, browser title, documentation, release notes, screenshots and user-facing product references where applicable.

Do not silently change the Android application ID/package namespace as part of a display-name change. Package identity and signing identity require their own explicit release decision.

## 2. Accountable owner

**Dr. Patitpaban Pal is the Owner and Developer of Dainik Sahayak Supreme Ultra.**

This assignment applies to every item in the complete catalogue:
- Service modules: **mod_01 through mod_102** (102/102).
- Shared platform capabilities: **01 through 38** (38/38).
- Total accountable items: **140/140**.

The assignment includes overall product direction, design authority, design-system and UX direction, content/editorial ownership, ordinary product-content change/edit authority, and permission-governance ownership for all 140 items. It applies across the application, web client, Android client, shared platform and module-specific experiences.

## 3. Responsibility boundaries

1. The named owner is accountable for product direction, scope, design decisions, content/editing policy and permission-governance policy across all 140 items.
2. Engineering implementation and delivery contributors remain separately identified in project work records; naming the application owner does not assert that one person personally performed every code change.
3. Security, privacy, legal, financial, health, safeguarding, accessibility, language and other specialist reviews remain independent where required. The owner assignment does not replace those reviews or allow the owner to self-certify independent acceptance.
4. Permission ownership means accountability for defining and approving the permission model and its governance. It does not grant blanket access to user data, secrets, provider credentials, production systems or privileged operations.
5. Runtime permissions and record-level access must remain least-privilege, consent-aware, authenticated, auditable and enforced by the application.
6. Owner approval, design approval, editorial approval or permission-policy approval does not equal implementation completion, CI success, security clearance, formal technical acceptance or release approval.
7. Existing module specification drafts that still show an unassigned product/domain owner are superseded by this canonical ownership mandate and the module tracker. Their specialist reviewers and engineering-owner fields remain separately pending until appointed.

## 4. Source-of-truth alignment

- Module ownership register: `docs/modules/module-specification-tracker.md`.
- Shared capability ownership: `docs/platform/01-shared-platform-capability-register.md`.
- Platform responsibility and separation of duties: `docs/platform/05-platform-ownership-and-responsibility-matrix.md`.
- App identity: root `README.md`, `apps/web/capacitor.config.ts`, `apps/web/index.html` and Android `strings.xml`.

## 5. Acceptance and release safeguards

All 140 items retain their own measurable implementation, integration, test, specialist-review and formal acceptance requirements. This mandate assigns accountability only; it does not mark any module or capability implemented, tested, accepted or released.
