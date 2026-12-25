# AI Mitra Conversational and Voice UX

- Status: Proposed interaction specification for the integrated assistant

## 1. Entry points

AI Mitra is available from primary navigation, the home dashboard, contextual help and eligible service screens. It must remain an integrated assistant, not a separate service module.

## 2. Conversation layout

Provide:
- Text input and send action.
- Push-to-talk control with clear listening state.
- Visible transcript and correction option.
- Suggested prompts based on current screen.
- Source/context indicators where relevant.
- Cancel, stop, retry and clear controls.
- Action review panel before consequential execution.

## 3. Multilingual experience

Support Bengali, Banglish, Hindi, Hinglish and English. Allow users to select a preferred language and switch during a conversation. Confirm ambiguous names, dates, amounts and identifiers in text before high-impact actions. Do not assume speech recognition is correct.

## 4. Onboarding and progressive learning

First-use guidance should explain:
1. What AI Mitra can help with.
2. How voice and text input work.
3. Which tasks need internet.
4. When information may be sent to an AI provider.
5. Why permissions or confirmations are requested.
6. How to cancel, correct or reach human support.

Teach features progressively, not through a long compulsory tutorial.

## 5. Guided workflows

Use a clear step sequence: understand request, gather only necessary details, show requirements, prepare draft, review exact action, obtain confirmation if needed, execute through authorised service and report verified status.

## 6. Trust and action language

Use explicit labels such as “Draft prepared”, “Ready for your review”, “Waiting for provider”, “Confirmed by provider” and “Could not verify”. Never use “Done” for an external action based only on model output or a local save.

## 7. Accessibility

Provide large microphone controls, visible listening indicators, keyboard alternatives, text transcript, repeat and slower playback options where supported. Do not rely on sound alone for alerts.

## 8. Failure handling

When speech is unclear, ask for a focused repeat or offer text entry. On network/provider failure, preserve safe drafts and explain what did not happen. Do not automatically retry non-idempotent actions.

## 9. Acceptance tests

Test multilingual recognition, code-switching, noisy environments, interruption, cancellation, transcription correction, prompt injection, sensitive-action confirmation and truthful provider status.
