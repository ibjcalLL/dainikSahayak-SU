# Web Application Architecture

- Status: Proposed responsive web client architecture
- Candidate: React, TypeScript and Vite; final choice subject to proof of concept

## 1. Goals

Provide a responsive browser experience sharing identity, APIs, domain contracts, language resources and design system with Android. Web is a first-class companion client, not a separate product.

## 2. Web layers

- Application shell, routing and navigation.
- Feature modules and reusable workflow components.
- Shared domain types and validation contracts.
- API client and repository layer.
- IndexedDB persistence for eligible offline data.
- Service worker for app shell and explicitly approved cacheable resources.
- Browser capability adapters for files, notifications, speech and location where supported.

## 3. Responsive behaviour

- Mobile: compact navigation and touch-first layouts.
- Tablet: adaptive navigation and two-column content where appropriate.
- Desktop: persistent navigation, wider work areas, data tables and keyboard shortcuts.
- Do not rely on hover as the only way to reveal important actions.
- Respect browser zoom, keyboard navigation, screen readers and reduced motion.

## 4. Offline and storage

- IndexedDB is the current candidate for structured local records.
- Cache only approved static resources and non-sensitive data.
- Do not cache private documents or sensitive API responses by default.
- Use explicit cache invalidation and schema versioning.
- Show whether a workflow is available offline before the user begins.
- Use the shared sync contract; do not invent a separate web conflict policy.

## 5. Browser security

- Use a strict Content Security Policy and secure transport.
- Protect against XSS, CSRF where applicable, clickjacking and unsafe redirects.
- Avoid storing long-lived bearer tokens in script-readable storage.
- Restrict file previews and downloads to safe handling paths.
- Treat browser permissions and APIs as optional capabilities.

## 6. Shared behaviour

The web client must use the same API validation, module availability, consent and workflow confirmation rules as Android. Server-side authorisation remains authoritative.

## 7. Validation

Test supported browsers, responsive breakpoints, keyboard-only navigation, screen readers, low-bandwidth conditions, offline cache behaviour, Bengali and Devanagari typography, file handling and cross-client sync.
