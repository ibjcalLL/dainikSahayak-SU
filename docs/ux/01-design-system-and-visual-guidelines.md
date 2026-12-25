# Design System and Visual Guidelines

- Status: Proposed visual baseline; usability and accessibility validation required
- Product: Dainik Sahayak | Daily Helper — Supreme Ultra

## 1. Design goals

Create a clear, trustworthy, premium but approachable interface for everyday users, senior citizens, families, students, workers, shopkeepers, farmers and artisans. Prioritise task completion, readability, predictable navigation and low cognitive load over decorative complexity.

## 2. Brand and visual direction

| Token | Baseline |
|---|---|
| Navy | #102D59 |
| Teal | #119A9A |
| Gold | #F4B52D |
| Background | #F4F6FA |
| Surface | #FFFFFF |
| Border | Subtle neutral grey |
| Card radius | 12–16px |
| Spacing grid | 8px |

Use navy for structure and trust, teal for primary actions and positive progress, gold sparingly for highlights. Maintain sufficient contrast; never use colour alone to communicate status.

## 3. Typography and scripts

- Page title: 24–28px.
- Section title: 18–20px.
- Card title: 15–17px.
- Body: 14–16px.
- Supporting text: 12–13px, never too small for critical information.
- Use script-capable fonts with full Bengali and Devanagari coverage.
- Test conjuncts, vowel signs, punctuation, numerals, line wrapping and mixed-script text on real Android devices and browsers.
- Do not transliterate or replace user language content without consent.

## 4. Components

Define consistent tokens and states for buttons, cards, input fields, search, tabs, bottom navigation, sidebar, chips, alerts, dialogs, tables, empty states, loading, offline indicators and confirmation summaries.

Buttons and touch targets should be at least 44×44 CSS pixels; prefer larger targets for primary actions and senior mode. Provide clear pressed, focused, disabled, loading, success and error states.

## 5. Layout principles

- Use consistent spacing and alignment.
- Group related actions and keep primary action visually distinct.
- Avoid dense dashboards and excessive simultaneous cards.
- Use progressive disclosure for advanced settings.
- Preserve context when navigating into and out of modules.
- Provide skeletons or explicit loading states, not blank screens.

## 6. Status and feedback

Use text plus iconography for success, warning, pending, offline and error states. Explain what happened, what remains pending and what the user can do next. Never label an action successful before authoritative confirmation.

## 7. Brand assets

The approved logo direction includes Hindi दैनिक सहायक, English DAINIK SAHAYAK and tagline “Your Everyday Digital Helper”, with mic/document/helping-hand concepts and navy, teal and gold. Production assets still require lettering verification and delivery in SVG, app icon, favicon and transparent variants.

## 8. Governance

Maintain design tokens centrally. Changes to colour, typography, navigation or shared components require review against contrast, localisation, accessibility and cross-platform consistency.
