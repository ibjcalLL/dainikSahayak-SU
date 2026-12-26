# Public Service Directory — Detailed Module Specification

- Module ID: mod_96
- Exact catalogue name: Public Service Directory
- Specification version: 0.2
- Status: Draft — WP-07 Wave K first-pass semantic review complete; independent approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open
- Shared capability mapping: WP-07 Wave K first-pass semantic review recorded; 38-ID mapping retained/refined; independent approval pending
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and users
Provide searchable, locality-aware listings of public services and public-facing facilities, such as offices, health facilities, schools, emergency services and utility offices. Users include residents, visitors and authorised directory editors.

## 2. Scope and exclusions
In scope: structured listings, category and locality search, contact/address/hours where verified, accessibility and service notes, source/date, corrections and reports.
Out of scope: emergency dispatch, guaranteed availability, official endorsement of third parties, real-time queue status without a provider, paid placement disguised as ranking, or replacing official government directories.

## 3. Functional requirements
- FR-001 Search by category, locality, service name and supported language.
- FR-002 Display only fields supported by a traceable source; show source, last verified date and confidence/status.
- FR-003 Distinguish official public listings, community-submitted suggestions and unverified entries.
- FR-004 Accept correction reports with moderation and evidence workflow.
- FR-005 Provide directions/contact links only where verified and label user-device/network dependencies.
- FR-006 Allow administrators to expire, suspend or remove stale/unsafe entries with audit trail.
- FR-007 Support offline cache with visible last-updated date.

## 4. Listing lifecycle
Proposed → source checked → published → review due → updated, disputed, suspended or archived. User reports do not automatically change public records. Listings with critical safety/contact errors are promptly hidden pending review.

## 5. Data and validation
Fields: listing name, service category, jurisdiction, address/locality, public contact, hours, accessibility details, source URL/reference, verification date, editor and status. Validate phone/address formats but do not treat format validity as proof. Avoid private staff contact details.

## 6. Data classification and governance
Public listing fields are public; editor accounts, abuse reports and reporter contact details are restricted. Maintain provenance, correction history, retention and takedown process. Do not expose reporter identity to listing owners by default.

## 7. Roles and permissions
Public users search and report. Verified editors propose changes. Moderators approve, suspend or remove entries. Admin actions are audited and require least privilege. No listing owner may self-verify an official designation without evidence.

## 8. Offline and sync
Cache bounded search results and listing metadata with timestamp and expiry. Clearly mark stale/offline results and do not imply live availability. Conflict resolution is moderator-controlled for public records; user report submissions remain queued until acknowledged.

## 9. External sources and integrations
Prefer official department/agency directories and open datasets with permitted reuse. Mapping, geocoding and calling integrations require provider and privacy review. No emergency dispatch or guaranteed response integration is assumed.

## 10. Shared platform capability mapping

The directory provides searchable public-facing listings with source, last-verified date, locality, corrections and moderation. Capability 12 location-aware discovery is Required with manual locality fallback; capability 13 cross-service search is Required. Capabilities 20 and 35 are Not applicable: listing moderation is not autonomous task execution or fraud scoring. Capabilities 27 and 33 remain Conditional for consented remote notices and controlled structured data exchange. No emergency dispatch, guaranteed opening status, paid ranking disguised as relevance or official endorsement.

## 11. UX, accessibility and localisation
Support Bengali, Banglish, Hindi, Hinglish and English search aliases; screen-reader friendly list/map alternatives; low-bandwidth mode; readable addresses and tap-to-copy contacts. Always show verification date near critical contact details.

## 12. Risks and controls
Risks: stale emergency contacts, impersonation, fraudulent listings, discriminatory ranking and location privacy. Controls: source provenance, moderation, report/takedown, freshness expiry, transparent sorting and coarse location by default.

## 13. Acceptance criteria
- Every published listing has provenance and a verification state.
- Unverified submissions are visibly distinguished from official records.
- Stale listings show a warning and last-checked date.
- Corrections are reviewed and auditable.
- No unsupported real-time or emergency-response claim is shown.
- Location is not collected beyond the user's chosen search precision.

## 14. Open decisions and readiness
Confirm directory categories, source licences, moderation staffing, freshness SLAs and location defaults. Public-service, privacy and accessibility review required. Draft only; no implementation, testing or release approval.

## 15. Observability, operations and support

### Operational metrics
Track listing freshness, verification coverage, correction queue age, takedown response, duplicate detection, search failures and offline-cache age. Public analytics must not expose reporter identities or precise user search histories. Alert on expired critical contacts and suspicious bulk listing edits.

### Support and incident handling
Provide public correction reporting and a moderator workflow for urgent safety/contact errors, impersonation and abuse. Maintain provenance and change history. Suspend potentially dangerous entries pending review; do not silently replace official data with unverified community submissions.

## 16. Dependencies, risks and open decisions

- Confirm directory categories, source reuse licences, official-source owners, verification cadence and moderation staffing.
- Define listing identity/deduplication, geographic precision, accessibility metadata and freshness expiry.
- Map search, location, public-source ingestion, moderation, audit, notifications and offline cache capabilities.
- Establish a safety escalation path for incorrect emergency/public-service contacts; no dispatch capability is implied.
- Risks include stale contact details, fraudulent listings, discriminatory ranking and location privacy leakage.

## 17. Release recommendation and readiness

Proposed release tier: Open; no Stable Release commitment. A small curated directory may be piloted only with traceable sources, visible verification dates, moderation capacity, takedown controls and privacy-safe location defaults. Exclude emergency dispatch and unsupported live availability claims. Use source-level disablement and stale-record suppression for rollback.

Specification completion is not implementation, test passage, specialist approval or release authorisation.


## WP-07 Wave K semantic review disposition

WP07-R151 (Open): Public listing, correction and moderation workflows do not establish advanced fraud/risk detection or autonomous task automation; capabilities 20 and 35 are Not applicable. Capability 12 and cross-service search 13 are Required. Verification status must distinguish source-provided, editor-checked and independently confirmed data; stale emergency contacts require expiry/escalation.
