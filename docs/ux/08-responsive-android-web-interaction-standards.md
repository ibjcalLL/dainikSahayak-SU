# Responsive Android and Web Interaction Standards

- Status: Proposed cross-platform interaction baseline

## 1. Shared principles

Android and web should provide consistent terminology, information hierarchy, workflow states, validation and confirmation behaviour while respecting platform conventions. Do not force pixel-identical layouts.

## 2. Responsive breakpoints

Use content-driven breakpoints rather than designing for a single device:
- Compact mobile: one-column, touch-first layout.
- Large mobile and small tablet: adaptive panels where space permits.
- Tablet and small desktop: two-column workflows when helpful.
- Wide desktop: persistent navigation and broader work areas with controlled line length.

Exact breakpoints must be established through device testing and design tokens.

## 3. Android interaction

- Respect system back behaviour and safe areas.
- Use platform permission prompts only after contextual explanation.
- Support app lifecycle interruption and restoration.
- Provide native share/file/camera interactions through reviewed adapters.
- Avoid placing primary actions behind gestures alone.

## 4. Web interaction

- Support keyboard operation, visible focus and semantic landmarks.
- Do not make hover the only way to reveal actions.
- Use browser history and deep links predictably.
- Handle refresh, multiple tabs and expired sessions safely.
- Use responsive tables or labelled cards without losing context.

## 5. Forms and workflow patterns

- Label fields persistently; do not rely on placeholders.
- Explain required versus optional data.
- Validate inline and summarise errors accessibly.
- Preserve drafts safely.
- Show progress for multi-step tasks and allow review before submission.
- Confirm consequential actions with the exact payload.

## 6. Network and offline interaction

Display connectivity and sync state in context. Distinguish locally saved from server-confirmed. Provide retry only for safe/idempotent operations and explain when a task requires connectivity.

## 7. Visual and interaction consistency

Use shared design tokens and component contracts. Platform-specific components may differ but must preserve semantics, labels, status and expected outcomes.

## 8. Acceptance criteria

Validate representative phone, tablet and desktop sizes; portrait/landscape; keyboard and touch; browser zoom; text enlargement; offline transitions; app interruption; deep links; and multilingual content.
