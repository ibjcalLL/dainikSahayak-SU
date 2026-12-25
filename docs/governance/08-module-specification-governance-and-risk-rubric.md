# Module Specification Governance, Risk Rubric and Review Gates

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-02 — Detailed module specification system
- Status: Proposed governance baseline; apply and refine during pilot specifications
- Related: `docs/modules/module-specification-template.md`, `docs/modules/module-specification-tracker.md`

## 1. Purpose

This document defines a repeatable process for producing detailed, independently reviewable specifications for the 102 service modules. It does not approve any module for implementation or release.

## 2. Risk-tier rubric

Assign a provisional tier using the highest credible impact across data sensitivity, user harm, financial/legal consequence, external side effects, vulnerable users and security exposure. A module can be elevated by a single severe factor. Record rationale and reviewer.

| Tier | Indicative criteria | Minimum reviewers | Minimum evidence before specification approval |
|---|---|---|---|
| R1 — Standard | Low-sensitivity utility; reversible local actions; limited personal data; no regulated or external consequential action | Product/domain + engineering | Scope, data fields, UX, failure states, tests and accessibility |
| R2 — Elevated | Personal/family/business records; moderate privacy impact; external content or integrations; financial estimates without direct transaction authority | Product/domain + engineering + privacy/security | Data inventory, permissions, provenance, offline/sync, abuse cases and negative tests |
| R3 — High | Sensitive identity/financial/health/student data; vulnerable users; legal/government/insurance workflows; consequential external action or material livelihood impact | Product/domain + engineering + security/privacy + relevant domain specialist | Threat/privacy review, jurisdiction/provider source validation, consent, audit, failure/recovery, expert-approved content and safety tests |
| R4 — Critical | Credential vault, payment/financial execution, medical or emergency decision support, high-impact automation, sensitive biometric/identity processing, cross-border marketplace/payment infrastructure | R3 reviewers + independent specialist/security review + accountable risk owner | Independent design review, provider/legal approval, abuse/red-team testing, operational incident plan, key/transaction safety and explicit go/no-go approval |

Risk tier is not a legal classification and must not replace a formal assessment required by law, contract or professional standards.

## 3. Review gates and status transitions

`Not started → Drafting → In review → Changes requested / Approved specification`

After specification approval, implementation and delivery statuses are tracked separately:

`Approved specification → Implemented → Tested → Released`

- **Blocked** may be used at any stage with a named blocker and owner.
- Approval must identify reviewers, date, version, conditions and unresolved risks.
- A major change to data use, external side effects, provider, risk or scope returns the specification to review.
- No status may be inferred from a merged PR or documentation commit alone.

## 4. Required review roles

| Role | Responsibility |
|---|---|
| Product/domain owner | User problem, scope, outcomes, workflows and domain correctness |
| Engineering owner | Feasibility, API/data design, reliability and maintainability |
| Security reviewer | Threats, authentication, authorisation, secrets, storage and abuse controls |
| Privacy reviewer | Data minimisation, purpose, consent, retention, sharing and user rights |
| Domain specialist | Legal, tax, medical, veterinary, agriculture, education, insurance or other specialist content as relevant |
| Accessibility/localisation reviewer | Language meaning, scripts, assistive technology and inclusive workflows |
| Release owner | Dependency, rollout, operations, support and release gate evidence |

One person may hold multiple roles only where competence and independence are appropriate; R4 requires independent review.

## 5. Definition of Ready for specification drafting

A module can enter drafting when:
1. Canonical ID and exact name are confirmed.
2. Product problem and target user are stated.
3. Known overlaps and adjacent modules are listed.
4. A provisional owner is assigned.
5. Known sensitive data, external actions and professional dependencies are identified.
6. The author has access to the current architecture, security, UX and capability registers.

## 6. Definition of Done for specification approval

A specification is eligible for approval only when:
1. All applicable template sections are completed; N/A includes rationale.
2. Scope, exclusions, user journeys and workflow states are unambiguous.
3. Data entities, classification, ownership, lifecycle and permissions are explicit.
4. Every action has an offline/sync classification and failure behaviour.
5. External sources/providers have eligibility and freshness evidence or remain clearly marked unverified with a safe fallback.
6. Shared capabilities and module dependencies are mapped or explicitly marked pending with a blocker.
7. AI Mitra permissions, allowed tools, confirmation levels and prohibited actions are explicit.
8. Acceptance criteria are testable and trace to planned tests.
9. Required security/privacy/domain/accessibility reviews are recorded.
10. Residual risks and open decisions have accountable owners and gates.

## 7. Pilot strategy

Before scaling to all modules, pilot the template on a representative set that tests different architecture and risk patterns:

| Pilot candidate | Why selected | Key learning |
|---|---|---|
| mod_10 Loan EMI & Total Interest Calculator | Deterministic calculation and transparent assumptions | Formula versioning, precision, input validation and test vectors |
| mod_37 Family Budget & Expense Manager | Offline-capable family financial records | Family permissions, privacy, sync and conflict resolution |
| mod_38 Medicine & Health Reminder | Sensitive health data and reminder safety | Health privacy, notification design and safe reminder boundaries |
| mod_49 Online Application Assistant | Drafting plus potential official external workflow | Draft/submission state, source verification and confirmation |
| mod_63 Family Document Vault | High-sensitivity document storage | Encryption, access control, key recovery and audit |
| mod_71 Bank Transaction & Account Book | Statement import and financial data provenance | Import validation, duplicate detection and reconciliation |
| mod_95 Legal Notice & Reply Draft Assistant | High-impact legal drafting | Jurisdiction limits, expert review and non-advice boundaries |
| mod_102 Village-Specific Products & Artisan Marketplace | Multi-party marketplace and staged cross-border expansion | Seller verification, moderation, disputes and phase gates |

Pilot selection is for specification-process validation only; it does not indicate Stable Release priority.

## 8. Governance and change control

- Keep canonical catalogue names/IDs immutable unless explicit governance approval changes them.
- Store each specification in the designated module-specification directory and link it in the tracker.
- Record changes to scope, data use, external actions and risk tier in the decision/change log.
- Use the repository's PR/review strategy for future code and documentation changes where practical; current documentation commits do not imply PR review.
- Maintain separate states for approved planning scope, approved specification, implemented, tested and released.
