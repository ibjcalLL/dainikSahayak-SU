# Dashboard blueprint and implementation decision — 29 December 2026

## Decision

The 29 December 2026 “Dainik Sahayak: Everyday Life Simplified” dashboard design is the primary visual reference for the next dashboard implementation. The earlier Supreme Ultra dashboard remains a secondary source for the lotus identity, premium navy/blue and gold brand character, and a prominent dedicated AI Mitra experience.

This is a design and engineering direction. It does not certify implementation of all dashboard features, country coverage, service integrations, or any of the 140 release-scope items.

## Required experience

1. Retain the official lotus brand mark and the established navy/blue/gold identity.
2. Use the latest design's spacious hierarchy, clear hero, regional experience selector, readable service categories, and responsive layout.
3. Put the real, purpose-built AI Mitra workflow in the primary dashboard experience; do not substitute a decorative teaser card for the actual workflow.
4. Provide meaningful service discovery and search, and keep purpose-built module workflows/dashboard experiences for individual services.
5. Treat India domestic and international as configurable experience contexts. Country-specific availability, legal coverage, payment methods, provider integrations, currencies, taxes, language/RTL and support must be independently implemented and verified. A selector alone never implies launch readiness.
6. Do not show invented people, rewards, usage totals, task histories, provider endorsements, uptime/security claims, or other unsupported production facts. Empty task state is preferable to seeded synthetic personal activity.
7. Preserve mobile-first responsive behaviour, keyboard accessibility, visible focus, reduced-motion support, multilingual rendering, and lightweight loading.
8. Label prototype/local-only capabilities honestly. Never imply that local data is encrypted, uploaded, synchronized, or backed up unless those properties are implemented and verified.

## Implementation sequence

- Align the unified dashboard shell and navigation to this visual hierarchy.
- Promote the actual AI Mitra workflow and retain its capability boundaries.
- Improve service search, category discovery, and routes into implemented module workflows.
- Persist regional preferences only with an explicit, privacy-reviewed storage contract; do not infer a user's legal country or eligibility from the selected context.
- Build country configuration behind evidence-backed country dossiers and provider/legal/security gates.
- Validate responsive layouts, accessibility, multilingual text, performance budgets, and real-device behaviour.
- Maintain separate evidence for each SR-03 capability and SR-04 module. Dashboard presentation does not change an item's implementation or acceptance status.

## Current code changes in this batch

- Replaced seeded sample tasks with an honest empty task state when no user tasks exist, avoiding fictional personal activity.
- Promoted the existing purpose-built AI Mitra component into the primary dashboard content grid instead of displaying only a decorative companion teaser; retained a single mounted instance.
- Added responsive layout rules for the promoted workflow.
- Existing domestic/international selector remains a context selector only and explicitly disclaims automatic country-service, payment, or legal enablement.

## Acceptance boundary

This batch is a dashboard experience improvement, not acceptance of any of the 140 SR-03/SR-04 items. Module-specific workflows, service availability, integrations, and production readiness require their own implementation and independent evidence. Do not sign or publish v1.0.0 until all 140 items pass their individual acceptance gates.
