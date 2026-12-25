# Git Branching, Issues and Pull-Request Strategy

- Status: Proposed collaboration workflow

## 1. Branch model

Use protected `main` as the releasable integration branch. Create short-lived branches such as:
- `feat/<issue>-short-description`
- `fix/<issue>-short-description`
- `docs/<issue>-short-description`
- `chore/<issue>-short-description`

Avoid long-lived feature branches and direct production hotfixes without review. Emergency changes still require documented review and post-incident follow-up.

## 2. Issue structure

Issues should include problem statement, user impact, scope, non-goals, acceptance criteria, dependencies, security/privacy implications, design/API references and test expectations. Label by domain, platform, priority, risk and release target.

## 3. Pull-request size and batching

Prefer small, independently reviewable PRs. Where practical, organise work in batches of up to 10 PRs to reduce overhead, but never force a batch size that creates dependencies, merge conflicts or weak review. Merge prerequisite work first and keep each PR independently testable.

## 4. PR template requirements

Every PR should state:
- What changed and why.
- Linked issue and acceptance criteria.
- Screenshots or API examples where relevant.
- Tests run and results.
- Data migration and compatibility impact.
- Security/privacy and permission impact.
- Accessibility and localisation impact.
- Rollback or mitigation plan.

## 5. Required checks and review

Require CI success, at least one qualified review for normal changes, code-owner review for sensitive areas and resolution of review conversations. Protect workflow files, release configuration and security-sensitive code with stricter ownership.

## 6. Merge policy

Prefer squash or another consistently documented merge strategy. Do not merge failing checks or unresolved critical findings. Keep commits attributable and release notes traceable to merged PRs.

## 7. Repository protection

Enable branch protection, required status checks, restricted force-push/deletion, secret scanning and dependency alerts where repository plan and settings support them. Verify actual settings before claiming they are enabled.

## 8. Release and hotfix branches

Create release branches only when parallel stabilisation is necessary. Tag approved releases. Hotfixes must be merged back into main and included in regression tests.
