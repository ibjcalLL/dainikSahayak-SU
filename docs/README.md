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
