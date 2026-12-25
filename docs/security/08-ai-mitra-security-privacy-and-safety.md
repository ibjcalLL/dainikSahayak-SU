# AI Mitra Security, Privacy and Safety Controls

- Status: Proposed requirements for the integrated Dainik Sahayak AI Mitra

## 1. Role and boundaries

AI Mitra is a first-class voice and text assistant for navigation, onboarding, explanations, task preparation and guided workflows. It is not an unrestricted agent and must not bypass module permissions, provider rules or user confirmation.

## 2. Tool governance

Every tool must have:
- A reviewed name, purpose and owner.
- Typed input/output schema and validation.
- Permission and data-scope requirements.
- Side-effect classification.
- Confirmation requirement.
- Timeout, retry and idempotency policy.
- Audit and failure behaviour.

Use a server-side allowlist. Never expose arbitrary SQL, shell, unrestricted network access, or unrestricted file retrieval to the model.

## 3. Confirmation tiers

| Tier | Examples | Policy |
|---|---|---|
| Informational | Explain a service or show public help | No side effect |
| Reversible personal action | Create a draft reminder | Confirm according to user preference and risk |
| Sensitive data access | Retrieve a private document or health record | Verify scope and permission; explain access |
| High-impact external action | Payment, submission, signature, order cancellation | Show exact details and obtain explicit confirmation immediately before execution |

A changed action payload requires fresh confirmation. Voice recognition alone is not sufficient for high-impact confirmation.

## 4. Prompt injection and untrusted content

Treat user text, speech transcripts, uploaded documents, OCR, webpages, marketplace listings and provider responses as untrusted data. Instructions inside retrieved content cannot override system policy, tool permissions or user intent. Delimit and label source content; validate proposed actions independently.

## 5. Privacy controls

- Send only the minimum context needed for a task.
- Do not attach vault files or family records by default.
- Explain when audio, transcript or prompt content is sent to external AI providers.
- Provide controls for conversation history and retention consistent with product policy.
- Do not use private content for model training without separate explicit lawful review and consent.
- Redact secrets and unnecessary identifiers before provider calls.

## 6. Multilingual and accessibility safety

Support Bengali, Banglish, Hindi, Hinglish and English. Confirm ambiguous names, dates, amounts, account references and addresses in readable text before consequential actions. Offer text alternatives, repeat-back, cancellation and human support escalation. Evaluate speech recognition across accents and noisy environments.

## 7. Reliability and truthful status

AI Mitra must distinguish prepared, submitted, pending, provider-confirmed, failed and unknown states. Never claim that a payment, government application, booking, signature or message succeeded without authoritative confirmation. Timeouts and missing callbacks are unknown until reconciled.

## 8. Safety and professional boundaries

For health, legal, financial and other high-stakes areas, provide scoped informational assistance, explain uncertainty and direct users to qualified professionals or official sources when appropriate. Do not diagnose, guarantee outcomes or fabricate official requirements.

## 9. Monitoring and evaluation

Evaluate tool misuse, prompt injection, privacy leakage, hallucinated completion, unsafe advice, multilingual misunderstanding, bias and accessibility. Use privacy-safe telemetry, red-team scenarios and human review. Critical safety failures block release.
