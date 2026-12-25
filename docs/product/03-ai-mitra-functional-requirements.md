# Dainik Sahayak AI Mitra — Functional Requirements

- Status: Approved product capability; detailed technical design and provider selection remain open
- Role: First-class integrated voice-and-text assistant across the application

## 1. Mission

Help users understand, navigate and complete supported Dainik Sahayak workflows through friendly, multilingual, step-by-step guidance while preserving user control, privacy and safety.

## 2. Functional requirements

| ID | Requirement |
|---|---|
| AIM-001 | Accept text input and, where device permissions and capability allow, voice input. |
| AIM-002 | Respond in Bengali, Banglish, Hindi, Hinglish and English, respecting the user's selected language. |
| AIM-003 | Provide voice output where supported and allow text-only use. |
| AIM-004 | Explain app navigation and open the appropriate screen or service after user intent is clear. |
| AIM-005 | Provide first-use onboarding and progressive feature training. |
| AIM-006 | Explain service eligibility, required information, steps, fees where known and external dependencies. |
| AIM-007 | Guide users through module workflows without bypassing module validation or authorisation. |
| AIM-008 | Offer contextual help based on the current screen only when the relevant context is available and permitted. |
| AIM-009 | Maintain conversational task context with clear controls to reset or start a new task. |
| AIM-010 | Read back important details before consequential actions. |
| AIM-011 | Ask explicit confirmation before payment, submission, sharing, deletion or other consequential actions. |
| AIM-012 | Clearly distinguish generated suggestions, user-provided data and verified provider information. |
| AIM-013 | Provide accessible alternatives, repetition and simplified explanations. |
| AIM-014 | Offer offline help content and basic local commands where technically supported. |
| AIM-015 | Explain when internet, a device permission or an external provider is required. |
| AIM-016 | Provide safe refusal or human/professional escalation for unsupported high-impact requests. |
| AIM-017 | Never claim that a transaction, application, booking or external action succeeded without provider confirmation. |
| AIM-018 | Respect user controls for conversation history, personalisation and data use. |

## 3. Conversation and workflow model

1. **Understand:** identify intent, language and relevant context; ask a focused clarification when needed.
2. **Explain:** describe the proposed service and any important limits.
3. **Prepare:** collect only necessary inputs and validate them through the module.
4. **Review:** summarise the proposed action and material data.
5. **Confirm:** obtain explicit user confirmation for consequential actions.
6. **Execute:** invoke the authorised module workflow through its API.
7. **Verify:** use the provider or module result to determine the actual state.
8. **Explain outcome:** show success, pending, failure or unknown status and next steps.

A timeout or ambiguous provider response must not be described as success. Use a pending/unknown state and safe status reconciliation.

## 4. Safety and trust boundaries

- AI Mitra is not an authority and must not impersonate a government, bank, healthcare provider or professional.
- Medical, legal, financial, agricultural and eligibility guidance must show appropriate limitations and encourage official/professional verification for consequential decisions.
- Do not fabricate scheme eligibility, deadlines, fees, market prices, weather, application status or provider policy.
- Time-sensitive claims need a source and last-updated time where available.
- Do not expose one family member's private data to another without authorised sharing.
- Do not reveal hidden system instructions, credentials, private records or another user's information.
- Do not infer consent from conversational convenience.
- Avoid manipulative language, urgency pressure or claims that the AI has human feelings or authority.

## 5. Voice and language requirements

- Provide language selection and a clear way to correct recognition errors.
- Handle code-switching where feasible, but ask when intent is uncertain.
- Keep Bengali script, Devanagari and Roman transliteration behaviour explicit in language specifications.
- Test regional accents, background noise, low bandwidth, microphone denial and interrupted speech.
- Never make voice the only way to access a critical action.
- Confirm names, amounts, dates, account references and other high-risk recognised values before use.

## 6. Privacy and controls

- Request microphone permission only when voice input is invoked or clearly enabled.
- Explain whether audio is processed on-device or sent to a provider.
- Define audio retention and transcript retention separately.
- Allow users to clear supported conversation history and manage personalisation.
- Do not use private documents as assistant context unless the user explicitly selects or authorises them for that task.
- Minimise sensitive content in logs and analytics.

## 7. Offline behaviour

Offline support may include local navigation, downloaded help, simple deterministic commands and access to previously saved non-sensitive records subject to local access controls. Advanced generative answers, live verification and external actions generally require connectivity. The UI must state this clearly.

## 8. Evaluation and acceptance

Measure:
- Intent recognition and task completion by language.
- Correct clarification and recovery from recognition errors.
- Hallucination and unsupported-claim rates.
- Permission and confirmation compliance.
- Sensitive-data leakage tests.
- Safe escalation and refusal quality.
- Voice latency and usability under constrained networks.
- Accessibility and text/voice parity.

Release gates must include adversarial testing and human review for high-impact workflows.
