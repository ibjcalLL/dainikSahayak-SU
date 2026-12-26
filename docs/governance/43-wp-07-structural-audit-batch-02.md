# WP-07 — Specification Structural Audit, Batch 02

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-07 — Consolidated remediation and architecture readiness
- Batch: 02 — Repository-wide numbered-section structure audit
- Date: 2026-12-26
- Status: Structural inventory completed; remediation and semantic review remain open
- Source baseline: Canonical template at `docs/modules/module-specification-template.md`

## 1. Audit method and limits

Fetched and inspected the heading structure of every Markdown file under `docs/modules/specifications/` from the GitHub main branch. The recursive tree contained 102 specification files. For each file, the audit counted numbered level-two headings (`## 1.`, etc.) and checked the sequence of section numbers.

The canonical template has 17 numbered sections, plus document control, Definition of Ready and Definition of Done subsections. This batch is a structural heading audit only. It does not establish that section content is complete, accurate, sufficiently tailored, or approved. It also does not constitute a full audit of every document-control field, exact catalogue-name value, risk tier, or substantive acceptance criterion.

## 2. Verified result

| Structural class | Count | Disposition |
|---|---:|---|
| Canonical 17 numbered sections, sequential 1–17 | 85 | Structurally aligned; content quality still requires review |
| Legacy 11 numbered sections, sequential 1–11 | 8 | Migrate to canonical template or approve a section-by-section equivalence map |
| Compact 14 numbered sections, sequential 1–14 | 9 | Map to canonical template; add missing sections or mark N/A with rationale |
| **Total** | **102** | All files inventoried |

All 102 files had a sequential numbered-section pattern in the structural check. No missing or duplicated section number was observed within the numbered sequences reported above. This does not mean every required section is substantively present.

## 3. Exact non-canonical inventory

### 3.1 Legacy 11-section specifications (8)

| Module | File |
|---|---|
| mod_01 | `mod_01-leave-application-school-office.md` |
| mod_07 | `mod_07-cash-memo-gst-ready-retail-bill.md` |
| mod_18 | `mod_18-ration-card-member-add-name-correction.md` |
| mod_29 | `mod_29-aadhaar-pan-voter-id-helper.md` |
| mod_42 | `mod_42-government-scheme-discovery-assistant.md` |
| mod_55 | `mod_55-crop-disease-identification-assistant.md` |
| mod_83 | `mod_83-health-record-medical-report-vault.md` |
| mod_92 | `mod_92-government-application-status-tracker.md` |

### 3.2 Compact 14-section specifications (9)

| Module | File |
|---|---|
| mod_91 | `mod_91-farmer-cooperative-group-manager.md` |
| mod_93 | `mod_93-rti-application-drafting-assistant.md` |
| mod_94 | `mod_94-consumer-rights-complaint-assistant.md` |
| mod_96 | `mod_96-public-service-directory.md` |
| mod_97 | `mod_97-email-message-drafting-assistant.md` |
| mod_98 | `mod_98-image-document-editing-studio.md` |
| mod_99 | `mod_99-qr-code-barcode-utility.md` |
| mod_100 | `mod_100-password-digital-account-safety-manager.md` |
| mod_101 | `mod_101-digital-file-converter-compressor.md` |

### 3.3 Reconciliation with earlier WP-06 statements

The earlier WP-06 Batch 08 report described mod_91–mod_94 and mod_96–mod_101 as ten compact drafts requiring migration/equivalence review. The structural audit confirms that all ten are non-canonical, but mod_92 is specifically an 11-section legacy draft, not a 14-section draft. The union of all non-canonical documents across the repository is therefore 17 files: eight 11-section and nine 14-section specifications.

WP-06 Batch 01 also identified mod_100 as a 14-section compact draft. This is consistent with the present audit.

## 4. Required remediation

1. Migrate each of the 17 non-canonical files to the 17-section template, or produce a reviewed section-by-section equivalence map.
2. Preserve all existing module-specific requirements, boundaries, workflows, safety controls and acceptance criteria.
3. Do not insert generic filler merely to satisfy heading counts. Add meaningful content, or mark a section Not applicable with a domain-specific reason and reviewer.
4. Ensure each file retains the exact catalogue ID/name and document-control status.
5. Recheck all 102 files after remediation, including numbered heading sequence and required document-control fields.
6. Link every migrated file and reviewer decision to WP07-R001/WP07-R002 and the relevant module-specific remediation items.

## 5. Remediation sequencing

| Wave | Modules | Suggested handling |
|---|---|---|
| Wave A | mod_83, mod_55, mod_92, mod_100 | Highest-risk domain-sensitive drafts; specialist review must accompany migration |
| Wave B | mod_01, mod_07, mod_18, mod_29, mod_42 | Preserve public-service, identity, tax/billing and financial workflow boundaries |
| Wave C | mod_91, mod_93, mod_94, mod_96, mod_97, mod_98, mod_99, mod_101 | Migrate with module-specific provenance, communications, evidence and security controls |

This is a proposed sequencing aid only; no reviewer or owner is assigned by this table.

## 6. WP-07 acceptance checklist

- [x] Recursive repository tree contains 102 module specification files.
- [x] All 102 files fetched and their numbered level-two section headings inspected.
- [x] 85 files have sequential numbered sections 1–17.
- [x] Eight legacy files have sequential numbered sections 1–11.
- [x] Nine compact files have sequential numbered sections 1–14.
- [x] Exact list of 17 non-canonical files recorded.
- [x] Earlier Batch 08 compact inventory reconciled: mod_92 is 11-section; remaining nine are 14-section.
- [ ] All 17 non-canonical files migrated or approved by documented equivalence.
- [ ] All 102 files pass full document-control and semantic quality audit.
- [ ] Domain, security/privacy, legal, accessibility and product reviews completed where applicable.

**Disposition:** Structural inventory is complete. 17 specifications require canonical-template remediation or a reviewed equivalence map. The other 85 are structurally aligned only; none is thereby approved. All 102 remain draft specifications pending their required governance and specialist reviews.
