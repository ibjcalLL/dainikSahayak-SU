# WP-07 Canonical Specification Migration — Wave C

**Date:** 2026-12-26  
**Status:** Structural migration committed and verified; substantive review remains open.

## Scope

Wave C completes the third migration wave for the eight remaining compact specifications identified by the WP-07 Batch 02 structural audit:

| Module | Specification |
|---|---|
| mod_91 | Farmer Cooperative & Group Manager |
| mod_93 | RTI Application Drafting Assistant |
| mod_94 | Consumer Rights & Complaint Assistant |
| mod_96 | Public Service Directory |
| mod_97 | Email & Message Drafting Assistant |
| mod_98 | Image & Document Editing Studio |
| mod_99 | QR Code & Barcode Utility |
| mod_101 | Digital File Converter & Compressor |

## Changes made

Each specification was advanced from version 0.1 to 0.2 and its status updated to identify the WP-07 canonical migration. The original module-specific requirements, workflows, data controls, permission boundaries, offline behaviour, integrations, AI Mitra limits, UX, risks, acceptance criteria and open decisions were retained.

Three numbered sections were added to complete the 17-section sequential structure:
- **15. Observability, operations and support** — module-specific operational signals, privacy-safe metrics, incident handling and safe-disable paths.
- **16. Dependencies, risks and open decisions** — remaining domain, platform, provider, security and ownership gates.
- **17. Release recommendation and readiness** — explicitly open release status and conditional, bounded evaluation paths.

The additions preserve important module boundaries: cooperative ledgers are not statutory audits or payment systems; RTI and consumer workflows remain draft/guidance tools rather than legal representation or assumed filing integrations; directory listings require provenance and freshness; message sending remains confirmation-gated; document editing preserves originals and requires effective redaction; QR decoding is not safety or payment verification; and file conversion requires hardened parsers, resource limits and local-first processing.

## Verification

All eight updated files were fetched again from the repository after commit. Each contains exactly 17 numbered section headings in sequential order (1–17), and each reports specification version 0.2.

This is a structural migration check only. It does not establish that requirements are complete, that all 38 shared capabilities have been reconciled for these modules, that domain/legal/security/privacy/accessibility reviews have passed, or that any module is approved for Stable Release or implementation.

## Remaining governance work

- Run a repository-wide structural audit of all 102 specifications after Waves A, B and C.
- Reconcile the final inventory against the 17 files identified by the original audit.
- Update the consolidated remediation register with evidence-backed closure or remaining status; do not close substantive findings merely because headings conform.
- Complete module-level 102 × 38 capability traceability, assign owners and obtain specialist reviews.
- Keep release decisions open pending formal evidence and authorised approval.

## Commit evidence

- mod_91: c6d8c774fff2b6c7d07f4c3df8f4b69dee538948
- mod_93: 9f9caf30242f208585e4d46bfd14bf29b9b343c0
- mod_94: da244ea31704d47e96775f50403344b8943e4f77
- mod_96: c850d9d37ea6e8d16ca06ab7d0c50b2856919957
- mod_97: cde45e5a33a0ccfb51e1392883460fd5fcd32768
- mod_98: a0a373a72ab33c8c2e2c4155437f59f3d56baa16
- mod_99: 61a90115c3247ecdaf546cdcf43dd77e40433c6d
- mod_101: 95a2552c52e3b081ede47d2e9229f280afe46d0c

