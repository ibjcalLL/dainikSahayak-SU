# Technology Stack Validation Plan

- Status: Candidate stack, not a final technology commitment
- Goal: prove suitability before building the full product

## 1. Candidate stack

| Area | Candidate | Validation question |
|---|---|---|
| Web UI | React + TypeScript + Vite | Bundle size, accessibility, ecosystem and maintainability |
| Android delivery | Capacitor + native plugins | Offline reliability, native capability coverage and performance |
| Backend | Python + FastAPI | API throughput, validation, async jobs and team maintainability |
| Server database | PostgreSQL | Data integrity, migrations, indexing and operational support |
| Android local DB | SQLite | Encryption, migrations and offline transaction reliability |
| Web local store | IndexedDB | Quota, transaction behaviour and browser compatibility |
| API contract | OpenAPI | Client generation, compatibility and contract tests |
| AI integration | Provider-independent adapter | Model portability, tool controls, cost and evaluation |
| Testing | Vitest, Playwright, Pytest | Unit, browser, API and integration coverage |
| CI/CD | GitHub Actions | Reproducibility, secret handling and release controls |

## 2. Proof-of-concept scenarios

1. Build and deploy a minimal web shell.
2. Package the same experience as an Android test app.
3. Implement sign-in using a replaceable identity adapter.
4. Render Bengali, Banglish, Hindi, Hinglish and English UI text.
5. Save a simple task offline on both clients.
6. Synchronise the task and demonstrate conflict detection.
7. Capture and safely store a sample document.
8. Demonstrate microphone permission and speech-to-text fallback.
9. Invoke one constrained AI Mitra tool with confirmation.
10. Run automated unit, API, browser and device tests.

## 3. Evaluation criteria

Score each candidate against:
- User experience and accessibility.
- Android native integration quality.
- Offline and sync behaviour.
- Performance on lower-end devices.
- Security and privacy controls.
- Ecosystem maturity and maintenance.
- Developer productivity.
- Hosting and operational cost.
- Long-term portability and lock-in.
- Testability and observability.

## 4. Decision process

- Record alternatives and evaluation evidence.
- Run a small prototype rather than deciding from preference alone.
- Document results and trade-offs in the architecture decision register.
- Approve or replace each technology explicitly.
- Avoid premature microservices, complex event infrastructure or multiple databases without demonstrated need.

## 5. Exit criteria

The stack can be approved when the vertical slice works on target Android devices and supported browsers, offline/sync tests pass, accessibility and multilingual rendering are acceptable, security review identifies no unresolved critical issue, and build/deployment processes are repeatable.
