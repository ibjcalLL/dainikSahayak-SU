# WP-04 Batch 02 — Capability Dependency Reconciliation

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 02
- Version: 0.1
- Status: Draft; architecture/product/security review pending
- Related matrix: `docs/platform/06-stable-release-capability-dependency-matrix.md`

## 1. Outcome

A candidate-level dependency matrix has been prepared for the 20 modules in the existing Stable Release evaluation shortlist. It separates direct workflow dependencies from optional features, conditional adapters and platform-wide non-functional requirements.

No Stable Release module or capability has been approved by this reconciliation. The mapping is a planning aid for estimation, sequencing and review.

## 2. Reconciliation rules applied

1. Capability IDs and names are preserved from the canonical 38-capability register.
2. A capability mapping is not proof of implementation or a requirement to ship every feature in that capability.
3. Optional and conditional features are excluded from the minimum workflow unless their gate is separately passed.
4. Shared identity, authorisation, audit, privacy and security controls remain foundational even where they are not separately numbered as a user-facing capability.
5. Capabilities 09 (reminder scheduling) and 27 (remote notification delivery) remain separate.
6. Capabilities 11 (payment experience/policy) and 26 (technical UPI adapter) remain separate.
7. Capabilities 22–25 remain authorised provider adapters, not assumed services.
8. Capabilities 34, 36 and 37 are treated as platform-wide production quality requirements rather than duplicated direct feature dependencies on every module.
9. Capability 18 represents modular architecture and contract governance; it is not a user-facing workflow.
10. No external provider is assumed approved, connected or available.

## 3. Key scope boundaries clarified

| Candidate area | Baseline boundary | Excluded or separately gated |
|---|---|---|
| Financial calculators (mod_10, mod_11, mod_12) | User-entered assumptions and transparent deterministic estimates | Lending recommendations, guaranteed returns, tax filing, live product/rate claims without validated sources |
| Family finance and task workflows (mod_37, mod_39, mod_40, mod_66) | Local records, reminders and explicitly granted sharing | Unrestricted family access, bank feeds, payment execution, unconsented remote delivery |
| Reminder workflows (mod_40, mod_41, mod_43, mod_68, mod_69) | Local scheduling and visible delivery state | Treating push/SMS/email provider delivery as guaranteed; automatic bill payment |
| Document workflows (mod_43, mod_50, mod_51, mod_101) | User review, field provenance, secure processing and cleanup | Automatic authenticity certification, unreviewed OCR commits, unsafe file parsing |
| AI/education/translation (mod_48, mod_50, mod_54, mod_97) | Bounded guidance and editable drafts | Unsupported factual guarantees, professional advice, remote device control, automatic message sending |
| Voice workflows (mod_52) | User-initiated recording, permission, correction and retention control | Unapproved cloud speech processing or hidden audio retention |
| Emergency contacts (mod_62) | Contact storage and explicit controlled sharing | Guaranteed emergency response, automatic emergency-service dispatch, unreviewed alert escalation |
| QR/barcode (mod_99) | Decode and preview content before action | Automatically opening arbitrary links or trusting payloads |
| File conversion (mod_101) | Allowlisted, resource-limited processing | Arbitrary executable formats, unbounded file size, unsafe parser execution |

## 4. Sequencing implications

- S0/S1 platform foundations must precede public release of any candidate: identity and access, secure data, privacy lifecycle, contracts, localisation, accessibility, offline and low-bandwidth behaviour.
- Reminder and family-sharing foundations should precede modules that depend on those behaviours.
- Document/OCR/speech/import-export services should be implemented only when a selected module needs them and their security controls are testable.
- Backup/restore, monitoring, support, admin privilege separation and release rollback are platform release gates.
- External/high-risk adapters must not be on the critical path for a local-first Stable candidate unless explicitly approved and proven.

## 5. Gaps and follow-up work

| Gap | Why it matters | Follow-up |
|---|---|---|
| 12 of 20 candidates lack detailed module specifications | Dependencies and acceptance criteria remain provisional | Complete specs for chosen shortlist before estimates are baselined |
| Product and engineering owners unassigned | No accountable decision or delivery estimates | Assign named accountable roles and capacity |
| No final Stable platform target | Android/web scope changes test and release burden | Decide launch platform and supported device/browser baseline |
| Local versus cloud processing undecided | Affects privacy, cost, offline support and provider eligibility | Run technical proof of concept and data-flow review |
| Offline behaviour not tested | Capability mapping is not implementation evidence | Create per-action offline and conflict acceptance tests |
| Provider eligibility remains open | Optional adapters may not be legally or technically available | Use provider register and approval gates before enabling adapters |
| Operational objectives unassigned | Recovery and availability claims cannot be substantiated | Set SLO, RPO/RTO, incident and support ownership |
| Locale quality evidence absent | Language support is not validated merely by listing locales | Build language/script test corpus and human review process |

## 6. Review checklist

Reviewers should confirm:
- Every mapped capability is necessary, optional or conditional for the exact bounded workflow.
- No hidden module-to-module dependency or direct database coupling is introduced.
- Data classification, permission, retention and offline behaviour are coherent.
- External actions have explicit confirmation and truthful pending/unknown/failure states.
- The module can be delivered without any provider that is still unidentified or unapproved.
- Accessibility, language, support and operational obligations are estimable.
- Candidate ordering reflects capacity and risk rather than only user value.

## 7. Disposition

**WP-04 Batch 02 documentation is complete; review remains pending.** The dependency matrix is suitable for structured estimation and review, not a release commitment. Final Stable scope, platform target, capability delivery plan, named owners and release gates remain open.
