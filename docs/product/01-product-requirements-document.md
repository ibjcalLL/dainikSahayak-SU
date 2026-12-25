# Product Requirements Document (PRD)

- Product: Dainik Sahayak | Daily Helper
- Edition: Supreme Ultra
- Status: Approved product direction; detailed requirements and release allocation require review
- Platform: Android-first, web-compatible
- Scope baseline: 102 service modules and 38 shared platform capabilities

## 1. Product vision

Provide one trusted, multilingual digital helper for everyday personal, family, education, work, small-business, agriculture, rural-community and artisan needs. The platform should make useful services easier to discover and complete through a coherent app, shared account, clear workflows and Dainik Sahayak AI Mitra.

## 2. Product goals

1. Reduce friction in everyday tasks and access to information.
2. Support people with different levels of digital literacy.
3. Make core local tools usable without continuous internet access.
4. Provide consistent identity, navigation, documents, notifications and privacy controls.
5. Help users understand workflows rather than silently taking consequential actions.
6. Support independent service modules on a common platform.
7. Expand from a useful domestic product toward a broader digital ecosystem in stages.

## 3. Non-goals and boundaries

- The app is not a government authority, bank, insurer, hospital, law firm or licensed professional.
- AI Mitra does not replace official sources or qualified professionals.
- The platform does not guarantee that external providers expose APIs or approve integrations.
- Offline capability does not mean every service works without connectivity.
- Approval of 102 modules for planning does not make all 102 Stable Release requirements.
- International commerce is staged and is not assumed to be part of the first stable release.

## 4. Users and contexts

The product must support everyday individuals, families, senior citizens, students, job seekers, employees, shopkeepers, small-business owners, farmers, artisans, self-help groups and community organisations. Detailed personas and journeys are in the user journey document.

## 5. Platforms and experience

### Android
- Primary delivery target.
- Touch-first responsive layouts and native integrations where justified.
- Camera, microphone, files, notifications and location access only with clear permission requests.
- Local persistence and visible sync state.

### Web
- Responsive browser experience using shared APIs and domain contracts.
- Keyboard and pointer support.
- Browser storage and notification capabilities only where supported.
- Web must not be a reduced or unrelated product; it should share the same account and core workflows.

## 6. Functional requirements

| ID | Requirement |
|---|---|
| FR-001 | Users can register, authenticate, recover access and manage sessions securely. |
| FR-002 | Users can choose supported interface and assistant languages. |
| FR-003 | Users can discover, search, filter and open available services. |
| FR-004 | The dashboard can surface relevant services, tasks, reminders and sync status. |
| FR-005 | Users can maintain a profile and, where enabled, controlled family profiles. |
| FR-006 | Users can create, view, organise and export supported documents and records. |
| FR-007 | Users can use supported tools offline and see which actions require connectivity. |
| FR-008 | Local changes can sync safely with visible pending, success, failure and conflict states. |
| FR-009 | Users can create reminders and receive notifications subject to device and provider permissions. |
| FR-010 | AI Mitra can answer questions, navigate, explain services and guide workflows within permission boundaries. |
| FR-011 | Sensitive or irreversible actions require clear review and confirmation. |
| FR-012 | Users can review, export and request deletion of their data subject to legal retention obligations. |
| FR-013 | Users can access help, feedback and support channels. |
| FR-014 | External provider actions show provider-confirmed status and traceable references where available. |
| FR-015 | Administrative functions enforce least privilege and audit sensitive operations. |
| FR-016 | Modules declare language, accessibility, data, offline and integration requirements. |

## 7. Cross-cutting requirements

- **Language:** Bengali, Banglish, Hindi, Hinglish and English; final locale and script rules must be specified and tested.
- **Accessibility:** scalable text, adequate contrast, screen-reader semantics, keyboard access on web, large touch targets and simplified senior-friendly mode.
- **Privacy:** purpose limitation, data minimisation, clear consent, user controls and private-by-default records.
- **Security:** secure transport, protected local storage, least privilege, session controls, audit events and secure secret handling.
- **Reliability:** recoverable workflows, retry safety, duplicate prevention and graceful failure.
- **Offline:** feature-level capability declarations, durable local writes and conflict-safe sync.
- **AI safety:** disclose uncertainty, avoid fabricated facts, preserve user control and escalate high-impact decisions.
- **Performance:** usable on lower-cost devices and constrained networks; targets to be established by proof of concept.
- **Observability:** operational logs, metrics, traces and service health without unnecessary sensitive data.

## 8. Trust and consent requirements

Before using microphone, camera, location, contacts, files, notifications or external accounts, explain the purpose and request only the required permission. Family sharing is opt-in and scoped. Never expose private vault content to family members or administrators by default.

Before a payment, submission, deletion, external message, sharing change or other consequential action, show the action, destination, key data and consequences and request explicit confirmation. Never report completion until confirmed by the relevant system.

## 9. Monetisation and commercial principles

Subscription tiers, paid services, marketplace commissions and transaction fees are not finalised. Any future charge must be disclosed before commitment, with clear renewal, cancellation, refund and invoice information as applicable. No hidden charge or misleading free-trial design.

## 10. Success measures

Define measurable baselines during alpha and beta. Candidate measures:
- Task completion and abandonment by workflow.
- Time to find and complete common tasks.
- Onboarding completion and successful first service use.
- Assistant answer usefulness and safe escalation rates.
- Offline task completion and sync recovery success.
- Crash-free sessions and API availability.
- Accessibility and language defect rates.
- User trust, support resolution and complaint rates.
- Marketplace seller verification and dispute resolution performance.

Do not optimise solely for time spent, notification volume or AI usage.

## 11. Release and acceptance

Each release candidate must have:
- Approved scope and module acceptance criteria.
- Functional, integration, regression and accessibility testing.
- Security and privacy review appropriate to data sensitivity.
- Offline and sync tests for affected workflows.
- Provider sandbox and reconciliation tests for integrations.
- Operational monitoring, backup and recovery procedures.
- User-facing help, privacy notices and support process.

## 12. Open product decisions

- Exact Stable Release 1.0 module selection.
- Account verification and recovery methods.
- Subscription and commercial model.
- AI usage limits, provider selection and model evaluation.
- Data residency and retention requirements.
- Support staffing and escalation model.
- Final accessibility and performance targets.
- Provider availability and legal eligibility for each integration.
