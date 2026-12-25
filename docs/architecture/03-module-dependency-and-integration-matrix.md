# Module Dependency and Integration Matrix

- Status: Initial planning matrix; validate during detailed module specifications
- Scope: mod_01–mod_102 and 38 shared platform capabilities
- Purpose: identify shared platform dependencies, integration risks and sequencing constraints

## 1. Dependency notation

- **Core:** identity, permissions, audit, common API and storage.
- **Docs:** document/file/OCR services.
- **AI/Voice:** AI Mitra, language and speech services.
- **Notify:** reminders and notification delivery.
- **Offline:** local persistence, queue and synchronisation.
- **Pay:** payment adapter and transaction ledger.
- **Gov:** authorised government/identity integration adapters.
- **Location:** location and service discovery.
- **Commerce:** seller, catalogue, order, fulfilment and dispute services.
- **Search:** cross-service and directory search.
- **Admin:** moderation, support and platform administration.

Dependencies below are logical requirements, not proof that an external provider integration exists.

## 2. Module group mapping

| Module IDs | Domain group | Shared capabilities commonly required | Likely external dependencies |
|---|---|---|---|
| mod_01–mod_09 | Letters, documents, billing and business records | Core, Docs, AI/Voice, Offline, Notify | Optional email, statutory/tax services |
| mod_10–mod_15 | Financial and agriculture calculators | Core, Offline, AI/Voice | Current rates/prices only when explicitly offered |
| mod_16–mod_26 | Applications, certificates and workplace/school requests | Core, Docs, AI/Voice, Offline, Notify | Relevant official portals only where authorised |
| mod_27–mod_36 | Personal records, identity helpers, land, vehicle and schemes | Core, Docs, AI/Voice, Offline, Gov, Notify | Authorised identity, government or transport services |
| mod_37–mod_45 | Family, household, health reminders and public assistance | Core, Offline, Notify, AI/Voice, Docs, Location | Optional emergency, health or local service providers |
| mod_46–mod_50 | Jobs, exams, study, applications and translation | Core, Search, Notify, Docs, AI/Voice, Offline | Job, exam or learning content providers |
| mod_51–mod_54 | OCR, dictation, safety and troubleshooting | Core, Docs, AI/Voice, Offline | Device OS capabilities; optional security feeds |
| mod_55–mod_61 | Crop, weather, inputs, equipment, livestock, farmer marketplace and fisheries/poultry | Core, Location, Search, Notify, Offline, AI/Voice, Commerce | Weather, market data, agriculture and logistics providers |
| mod_62–mod_69 | Family, household, travel, goals and occasions | Core, Offline, Notify, Location, AI/Voice | Optional map/travel providers |
| mod_70–mod_76 | Debt, account book, tax records, stock, suppliers, CRM and sales | Core, Offline, Docs, Notify, AI/Voice, Search | User-authorised financial data, tax/accounting providers |
| mod_77–mod_81 | Learning, exam preparation, interviews, careers and attendance | Core, Offline, Notify, Docs, AI/Voice, Search | Learning/exam/job content providers |
| mod_82–mod_86 | Appointments, health records, vaccination, insurance and wellness | Core, Docs, Offline, Notify, AI/Voice | Healthcare, insurer and appointment providers |
| mod_87–mod_91 | Land, crop, irrigation, labour, insurance and cooperatives | Core, Location, Offline, Notify, Docs, AI/Voice | Weather, agriculture, insurer and cooperative providers |
| mod_92–mod_96 | Government status, RTI, consumer complaints, legal drafts and directories | Core, Docs, Gov, Search, Notify, AI/Voice | Official portals, public directories and legal information providers |
| mod_97–mod_101 | Email/messages, editing, QR/barcode, account safety and file conversion | Core, Docs, AI/Voice, Offline, Notify | Device OS, email provider only when user connects it |
| mod_102 | Village-specific products and artisan marketplace | Core, Commerce, Search, Docs, Notify, Pay, Location, Admin | Payment, logistics, tax/export and identity providers by phase |

## 3. Cross-cutting dependency rules

1. Every module depends on authenticated identity or an explicitly documented guest mode, permission enforcement, common error handling and audit policy.
2. Every module that stores user changes must declare its offline capability and sync contract.
3. Any module using documents must use the shared document classification, access control and retention rules.
4. Any module sending notifications must respect user preferences, quiet hours and platform permission status.
5. Any module using AI Mitra must expose validated workflow actions; the assistant cannot write directly around module rules.
6. Any financial workflow must use transaction idempotency, clear review, explicit confirmation and provider reconciliation.
7. Government and identity workflows must use authorised channels and must not promise acceptance or approval.
8. Location access must be optional unless essential to the requested feature; manual location entry should be offered where practical.
9. Public listings require verification, moderation, reporting and abuse handling.
10. Sensitive data must not be copied into analytics, logs or AI context without a documented lawful purpose and consent.

## 4. External integration register (initial)\n\nThis group-level overview is supplemented by the provider-by-provider governance and evidence checklist in [External Provider Eligibility and Integration Governance Register](../platform/04-external-provider-eligibility-and-integration-register.md). The detailed register is authoritative for provider status; all providers remain unidentified until evidence is recorded.

| Integration family | Candidate modules | Required controls |
|---|---|---|
| UPI/payment provider | Payment-related workflows and mod_102 | Provider eligibility, user confirmation, signed callbacks, idempotency, reconciliation, refunds/disputes |
| Government portals and DigiLocker | mod_18–mod_21, mod_29–mod_32, mod_42–mod_44, mod_92–mod_96 | Official authorisation, consent, scope limits, source traceability, no credential harvesting |
| Weather and market data | mod_15, mod_55–mod_57, mod_87–mod_90 | Source attribution, timestamp, location relevance, stale-data warning |
| Maps and travel | mod_67, mod_96, rural discovery | Permission minimisation, location accuracy and provider terms |
| Messaging/email | mod_97 and notification capability | Explicit account connection, scoped permissions, send confirmation and audit |
| Healthcare/insurance | mod_82–mod_86 | Sensitive-data protection, provider authorisation and professional boundaries |
| Logistics/export | mod_102 staged phases | Service coverage, tracking, customs, returns and dispute handling |

## 5. Sequencing constraints

- Establish identity, consent, audit, API conventions and local data foundations before modules that handle sensitive records.
- Establish document storage and access controls before document vault or health-record workflows.
- Establish durable offline queue and idempotency before offline financial/business records.
- Establish payment ledger, provider callbacks and reconciliation before accepting real payments.
- Establish seller verification, moderation, order states and dispute handling before marketplace transactions.
- Establish source provenance and freshness handling before live weather, market, government-status or directory claims.
- Establish AI tool permissions and evaluation before AI Mitra can execute workflows.

## 6. Detailed dependency mapping still required

For every individual module, create a specification-level row containing:
- Direct module-to-module dependencies.
- Required shared capability IDs (01–38).
- API contracts and events consumed/published.
- Data entities owned and referenced.
- Permission scopes and audit events.
- Offline tier and conflict strategy.
- External provider, authorisation and fallback.
- Release prerequisites and acceptance tests.

This initial group matrix must not be treated as a substitute for module-by-module dependency analysis.
