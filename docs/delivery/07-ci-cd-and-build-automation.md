# CI/CD and Build Automation

- Status: Proposed pipeline design; no CI workflow implementation is implied by this document

## 1. Pipeline goals

Make builds reproducible, checks consistent, artifacts traceable and releases controlled. Automate verification while retaining human approval for production and high-risk changes.

## 2. Pull-request pipeline

Recommended stages:
1. Validate changed-file and repository policies.
2. Install dependencies from lockfiles.
3. Format and lint.
4. Run TypeScript/Python type checks.
5. Run unit and component tests.
6. Run API/contract and migration checks.
7. Scan dependencies, secrets and source code.
8. Build web and Android artifacts where applicable.
9. Publish test and coverage reports.

Use path-aware execution only when it cannot skip required shared checks.

## 3. Main-branch pipeline

After merge to protected main:
- Re-run required checks.
- Build versioned artifacts.
- Generate provenance and checksums.
- Deploy to development only after environment approval/policy.
- Run smoke tests and publish deployment metadata.

## 4. Promotion pipeline

Promote the same tested artifact through staging and production where possible. Do not rebuild with different dependencies between environments. Require authorised production approval, migration review, backup readiness and rollback plan.

## 5. Secrets and permissions

Use short-lived identity federation where supported. Scope workflow permissions to the minimum required. Pin third-party actions to reviewed immutable references where practical. Never expose secrets to untrusted fork code or print them in logs.

## 6. Artifacts and supply chain

Retain signed or verifiable artifacts, build metadata, dependency manifests and test evidence according to policy. Scan containers and mobile packages. Generate a software bill of materials where feasible.

## 7. Database migrations

Run migration validation in CI against representative database versions. Use expand-and-contract changes for rolling deployments. Back up before risky production migrations and test rollback or forward-fix procedures.

## 8. Mobile and web delivery

Web deploys should support health checks and rollback. Android builds require protected signing, version codes, release notes, staged rollout and store policy checks. Signing keys must remain outside the repository.

## 9. Operational safeguards

Add concurrency controls, cancellation, timeouts, retry limits and deployment locks. Keep deployment logs free of personal data and credentials.
