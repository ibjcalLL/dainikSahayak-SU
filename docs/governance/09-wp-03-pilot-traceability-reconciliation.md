# WP-03 Pilot Traceability Reconciliation Report

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-03 — Pilot capability mapping
- Batch: 03
- Version: 0.1
- Status: Draft reconciliation complete; product/domain, architecture and specialist review pending
- Inputs: Eight WP-02 pilot specifications, 38-capability register, initial traceability matrix, module tracker, API/event standards and provider eligibility register.

## 1. Method and limits

Compared the capability IDs explicitly named in each pilot specification with the original pilot matrix rows. Checked whether each mapping is supported by a described workflow, optional/conditional behaviour, or an external integration not yet approved. This is a documentation consistency check—not formal domain, legal, security, clinical, financial or architecture approval. It does not validate implementation, providers, release scope or test execution.

## 2. Summary

- Eight pilot specifications compared.
- Eight matrix pilot rows reconciled and eight tracker mappings updated.
- All 38 capability IDs/names remain unchanged.
- Unsupported or overstated pilot dependencies were removed; cross-cutting platform non-functional requirements remain applicable.
- External adapters are conditional until provider/legal/security gates pass.
- No named platform owners were assigned.

## 3. Pilot-by-pilot findings

### mod_10 — Loan EMI & Total Interest Calculator
**Required:** 02 interface, 03 offline operation, 10 secure local storage, 13 service discovery, 17 privacy/export/deletion, 19 optional pinned dashboard. **Conditional:** 05 for PDF/report rendering. Removed 34 and 37 as direct dependencies; they remain platform-wide NFRs. No lender adapter, live rate feed, credit decision or borrowing recommendation.

### mod_37 — Family Budget & Expense Manager
**Required:** 02, 03, 08, 09, 10, 17. **Conditional:** 33 for supported import/export; 35 optional explainable anomaly signals with human review. Removed 13, 19, 27, 34, 36, 37 as direct dependencies. Family relationship alone grants no ledger access; no payment or bank-feed dependency.

### mod_38 — Medicine & Health Reminder
**Required:** 02, 03, 07, 09, 10, 16, 17. **Optional:** 08 for explicit caregiver grants. **Conditional:** 27 only for remote push/SMS/email. Removed 28 because the draft defines reminders, not an emergency-alert workflow. No dose/timing advice, diagnosis or inferred medication schedule.

### mod_49 — Online Application Assistant
**Required:** 02, 03, 04, 06, 17, 21. **Conditional:** 22 for authorised evidence verification and 24 for a specifically approved agency gateway. Removed 25, 29, 33, 34, 37 as direct dependencies. Manual official-link guidance remains baseline; no portal passwords/OTP or automated submission.

### mod_63 — Family Document Vault
**Required:** 02, 03, 08, 10, 13, 17, 18, 36. **Conditional:** 04 for per-document user-selected AI assistance; 06 for optional OCR with explicit consent. Removed 15, 22, 25, 33, 34, 35, 37, 38 as direct dependencies. No automatic family-wide access, bulk AI ingestion or implied document authenticity.

### mod_71 — Bank Transaction & Account Book
**Required:** 02, 03, 10, 13, 17, 33. **Conditional:** 06 for optional statement OCR; 35 for explainable anomaly review. Removed 34, 36, 37, 38 as direct dependencies. Manual entry and user-selected imports only; no bank credentials, OTP, unrestricted aggregation or live-balance claims.

### mod_95 — Legal Notice & Reply Draft Assistant
**Required:** 02, 03, 04, 05, 17. **Conditional:** 22 only for future verification of a specific evidence item; never certify legal validity. Removed 21, 23, 29, 33, 34, 37 as direct dependencies. No form-autofill, eSign, voice workflow, filing or service claim.

### mod_102 — Village-Specific Products & Artisan Marketplace
**Required:** 02, 03, 12, 13, 17, 27, 31, 32, 35, 36, 38. **Conditional:** 11 for payment experience/policy and 26 for technical UPI adapter, both gated. Removed 09, 18, 19, 33, 34, 37 as direct dependencies. Domestic-first only; international phases remain gated.

## 4. Boundary corrections

| Overlap | Reconciled rule |
|---|---|
| 09 reminders / 27 channel delivery | 09 owns scheduling and reminder semantics; 27 routes remote channels and records delivery evidence. |
| 11 payment integration / 26 UPI adapter | 11 owns payment experience/policy; 26 owns technical adapter execution. Both are conditional; neither alone confirms an order. |
| 22 verification / OCR and storage | OCR and vault storage do not establish authenticity; 22 requires authorised issuer/provider evidence. |
| 24 government gateway / application drafting | Drafting works without gateway access; agency integrations require separate authorisation. |
| 04 AI Q&A / 29 voice workflow | Explanations/retrieval do not imply executable voice workflows; consequential actions use module APIs and exact-payload confirmation. |
| 10 local database / 36 disaster recovery | 10 supplies secure local storage primitives; 36 supplies backup/restore orchestration and operational recovery. |
| 17 privacy rights / 33 import-export | 17 governs user rights/lifecycle; 33 handles structured import/export jobs, validation and provenance. |
| 35 risk detection | Explainable signals for human review only; no silent denial or autonomous accusation. |
| 38 admin console | Privileged control plane; no routine private-content access and not a default dependency of every module. |

## 5. Platform-wide requirements

Accessibility, localisation, secure telemetry, low-bandwidth behaviour, incident response, backup policy and privacy controls may apply as platform-wide NFRs without appearing as direct module integration dependencies. Each module should list only services it invokes and separately reference applicable platform standards.

## 6. Remaining decisions

1. Assign named role-holders and deputies.
2. Obtain product/domain confirmation of Required / Optional / Conditional labels.
3. Approve boundaries for 09/27, 11/26, 10/36 and 17/33.
4. Define versioned API/event contracts and permission scopes for confirmed dependencies.
5. Decide the mod_10 report-rendering path.
6. Confirm whether mod_37 import/export is in initial scope.
7. Confirm mod_38 remote notification need.
8. Confirm mod_49 agency/provider scope.
9. Define mod_63 and mod_102 backup/restore contracts without assuming a cloud provider.
10. Complete specialist reviews for finance, health, legal, vault and marketplace risks.
11. Keep all pilot release placement open until WP-04 approval.

## 7. Acceptance status

| Check | Result |
|---|---|
| Eight pilot specifications compared | Complete at draft-document level |
| Eight matrix rows reconciled | Complete |
| Eight tracker mappings updated | Complete |
| Capability ID/name integrity | Preserved |
| Required/optional/conditional distinctions | Added provisionally |
| Provider availability asserted | No |
| Named owners assigned | No |
| Formal approval and specialist review | Pending |
| Implementation or test evidence | None claimed |

**Disposition:** WP-03 Batch 03 documentation reconciliation is complete as a provisional draft. It is not formal approval, implementation readiness, provider authorisation or release approval.
