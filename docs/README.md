# Dainik Sahayak Supreme Ultra — Documentation Index

This index tracks the approved planning documents and the next documentation work. Status labels distinguish approved scope from implementation readiness.

## Current baseline documents

| Document | Purpose | Status |
|---|---|---|
| [Master System Architecture](architecture/01-master-system-architecture.md) | System boundaries, layers, quality attributes and open decisions | Approved planning baseline |
| [Architecture Decision Register](architecture/02-architecture-decision-register.md) | Records approved requirements and proposed technical choices | Active |
| [Master Service Module Catalogue](modules/01-master-service-module-catalogue.md) | Stable IDs and names for mod_01–mod_102 | Approved planning scope; detailed review pending |
| [Shared Platform Capability Register](platform/01-shared-platform-capability-register.md) | 38 shared capabilities, separate from service modules | Approved planning scope; detailed review pending |
| [Product Requirements Document](product/01-product-requirements-document.md) | Product vision, requirements, trust and release acceptance | Approved direction; detailed review pending |
| [User Personas and Journeys](product/02-user-personas-and-journeys.md) | Draft personas and key service journeys | Proposed; validate with users |
| [AI Mitra Requirements](product/03-ai-mitra-functional-requirements.md) | Assistant behaviour, workflow and safety requirements | Approved capability; technical design open |
| [Requirements Traceability](product/04-product-requirements-traceability.md) | Trace product needs to modules, capabilities and tests | Initial framework |
| [Module Dependency Matrix](architecture/03-module-dependency-and-integration-matrix.md) | Domain-level shared dependencies and integration gates | Initial matrix; module-level detail pending |
| [Module Prioritisation and Release Classification](delivery/01-module-prioritisation-and-release-classification.md) | Proposed release stages and candidate Stable 1.0 scope | Proposed; approval pending |

| [Database Architecture and Entity Model](architecture/04-database-architecture-and-entity-model.md) | Logical data domains, ownership, classification and sync metadata | Proposed; physical schema pending |
| [Backend and API Architecture](architecture/05-backend-and-api-architecture.md) | Backend boundaries, API conventions and workflow execution | Proposed |
| [Android Application Architecture](architecture/06-android-application-architecture.md) | Android client layers, offline behaviour and native adapters | Proposed |
| [Web Application Architecture](architecture/07-web-application-architecture.md) | Responsive web client, browser security and offline storage | Proposed |
| [Shared Android–Web Architecture](architecture/08-shared-android-web-architecture.md) | Shared contracts and platform-specific boundaries | Proposed |
| [Technology Stack Validation Plan](architecture/09-technology-stack-validation-plan.md) | Candidate stack and proof-of-concept exit criteria | Validation required |
| [Deployment and Environment Architecture](architecture/10-deployment-and-environment-architecture.md) | Environments, CI/CD, deployment and recovery | Proposed; providers open |

| [Security Threat Model](security/01-security-threat-model.md) | Assets, trust boundaries, threats and abuse cases | Initial baseline; review required |
| [Authentication, Authorisation and Roles](security/02-authentication-authorisation-and-roles.md) | Identity, sessions, permissions and family access | Proposed |
| [Privacy, Consent and Data Governance](security/03-privacy-consent-and-data-governance.md) | Data inventory, consent, retention and user controls | Proposed; legal review required |
| [Encryption, Secrets and Document Security](security/04-encryption-secrets-and-document-security.md) | Key management, local protection and secure file handling | Proposed |
| [Offline-First Security and Data Policy](security/05-offline-first-security-and-data-policy.md) | Offline tiers, local data and queued actions | Proposed |
| [Sync, Conflict Resolution and Recovery](security/06-sync-conflict-resolution-and-recovery.md) | Cross-client sync, idempotency and conflict policy | Proposed |
| [Backup, Disaster Recovery and Continuity](security/07-backup-disaster-recovery-and-continuity.md) | Backup controls, restore procedures and recovery objectives | Proposed |
| [AI Mitra Security, Privacy and Safety](security/08-ai-mitra-security-privacy-and-safety.md) | Tool governance, confirmations, privacy and safe status | Proposed |

| [Design System and Visual Guidelines](ux/01-design-system-and-visual-guidelines.md) | Brand tokens, typography, components and visual states | Proposed |
| [Dashboard and Navigation Architecture](ux/02-dashboard-and-navigation-architecture.md) | Home, primary navigation, category hubs and experience modes | Proposed |
| [Screen-by-Screen Functional Specifications](ux/03-screen-by-screen-functional-specifications.md) | Screen inventory, actions, states and acceptance contracts | Initial specification |
| [Services Catalogue and Discovery UX](ux/04-services-catalogue-and-discovery-ux.md) | Search, catalogue, categories and service availability | Proposed |
| [AI Mitra Conversational and Voice UX](ux/05-ai-mitra-conversational-and-voice-ux.md) | Voice/text interaction, onboarding and confirmations | Proposed |
| [Localisation and Script Guidelines](ux/06-localisation-language-and-script-guidelines.md) | Bengali, Banglish, Hindi, Hinglish and English | Proposed |
| [Accessibility and Senior-Citizen Experience](ux/07-accessibility-and-senior-citizen-experience.md) | Inclusive design and simplified experience | Proposed |
| [Responsive Android and Web Standards](ux/08-responsive-android-web-interaction-standards.md) | Platform interaction, forms and responsive behaviour | Proposed |

| [Master Development Roadmap](delivery/02-master-development-roadmap.md) | Phases, workstreams, dependencies and release gates | Proposed |
| [Repository and Source-Code Structure](delivery/03-repository-and-source-code-structure.md) | Target monorepo layout and package boundaries | Proposed; validate with PoC |
| [Development Standards and Coding Conventions](delivery/04-development-standards-and-coding-conventions.md) | TypeScript, Python, API, security and review standards | Proposed |
| [Git Branching, Issues and PR Strategy](delivery/05-git-branching-issues-and-pull-request-strategy.md) | Branches, issue templates, review and batch sizing | Proposed |
| [Testing and Quality Assurance Strategy](delivery/06-testing-and-quality-assurance-strategy.md) | Test layers, critical suites and release gates | Proposed |
| [CI/CD and Build Automation](delivery/07-ci-cd-and-build-automation.md) | PR checks, artifact promotion, secrets and migrations | Proposed; no workflows implemented |
| [Release Management and Versioning](delivery/08-release-management-versioning-and-deployment.md) | Release stages, versioning, rollout and rollback | Proposed |
| [Stable, Advanced and Supreme Ultra Roadmap](delivery/09-stable-advanced-and-supreme-ultra-roadmap.md) | Release tier definitions and readiness criteria | Proposed; exact scope open |

## Planned documentation

| Area | Planned documents |
|---|---|
| Architecture | Database architecture and ER model; API architecture; frontend, Android and web architecture; deployment topology |
| AI and language | AI Mitra technical architecture; voice and speech; multilingual, script and transliteration requirements; safety evaluation |
| Offline | Local data architecture; sync queue; conflict resolution; offline capability matrix |
| Security | Threat model; privacy and consent; identity and access control; data retention, export and deletion |
| Integrations | Payments; government and identity adapters; notifications; document/OCR; domestic and international marketplace |
| UX | Design system; Android screen specifications; responsive web screens; accessibility; prototype and handoff |
| Quality | Test strategy; module acceptance criteria; security and performance testing; release gates |
| Delivery | Repository strategy; CI/CD; PR batching; roadmap; release and maintenance plan |

## Governance

- Preserve module and capability IDs.
- Record material decisions in the architecture decision register.
- Mark unresolved choices as Proposed or Open.
- Treat scope approval separately from specification, implementation, testing and release approval.
- Update this index when documents are added or materially revised.
