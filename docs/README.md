# Dainik Sahayak Supreme Ultra — Documentation Index

This index tracks the approved planning documents and the next documentation work. Status labels distinguish approved scope from implementation readiness.

## Current baseline documents

| Document | Purpose | Status |
|---|---|---|
| [Master System Architecture](architecture/01-master-system-architecture.md) | System boundaries, layers, quality attributes and open decisions | Approved planning baseline |
| [Architecture Decision Register](architecture/02-architecture-decision-register.md) | Records approved requirements and proposed technical choices | Active |
| [Master Service Module Catalogue](modules/01-master-service-module-catalogue.md) | Stable IDs and names for mod_01–mod_102 | Approved planning scope; detailed review pending |
| [Shared Platform Capability Register](platform/01-shared-platform-capability-register.md) | 38 shared capabilities, separate from service modules | Approved planning scope; detailed review pending |

## Planned documentation

| Area | Planned documents |
|---|---|
| Product | Product Requirements Document; personas; user journeys; onboarding and AI Mitra interaction model |
| Architecture | Module dependency and integration matrix; database architecture and ER model; API architecture; frontend, Android and web architecture |
| AI and language | AI Mitra architecture; voice and speech; multilingual, script and transliteration requirements; safety and evaluation |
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
