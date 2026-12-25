# Release Management, Versioning and Deployment

- Status: Proposed release governance

## 1. Release principles

A release is a verified, supportable product state, not a count of merged features. Separate planning approval, implementation completion, release-candidate validation and public availability.

## 2. Versioning

Use semantic versioning for backend/API packages where appropriate. Use platform-required Android versionCode/versionName and a consistent web release identifier. Tag source commits and record build provenance. Document breaking API and data-schema changes.

## 3. Release stages

| Stage | Purpose | Exit criteria |
|---|---|---|
| Internal development | Engineering verification | CI and developer smoke tests |
| Internal alpha | Team and invited testers | Core journeys, crash and feedback review |
| Closed beta | Limited external testing | Security, accessibility, language and support readiness |
| Release candidate | Final production-like validation | All release gates and rollback evidence |
| Stable production | Public supported release | Explicit release approval and operational ownership |
| Advanced release | Expanded feature set | Feature-specific readiness and compatibility |
| Supreme Ultra expansion | Broad module/capability rollout | Domain readiness, support and scale evidence |

## 4. Stable versus Advanced scope

The exact Stable 1.0 module set remains a product decision and must not be inferred from the full 102-module planning catalogue. Advanced release may include additional modules, automation, deeper integrations and richer AI workflows, but only after specification and validation.

## 5. Feature flags and rollout

Use server-controlled feature flags for staged availability where appropriate. Flags must have owners, expiry/review dates and safe defaults. Do not use flags as a substitute for authorisation. Roll out progressively and monitor key user journeys.

## 6. Release notes and communication

Publish user-focused notes, known limitations, language coverage, offline limits, data changes and support routes. Do not claim third-party integration or service availability until provider verification is complete.

## 7. Rollback and incident response

Define rollback or forward-fix per component. Database changes must remain compatible with rollback strategy. If data integrity is at risk, stop affected workflows and communicate clearly. Reconcile external actions before retrying.

## 8. Post-release review

Review adoption, task completion, crashes, latency, support contacts, sync quality, security findings and user feedback. Feed findings into the backlog and next release decision.
