# Screen-by-Screen Functional Specifications

- Status: Initial screen inventory and functional contract; detailed wireframes pending

## 1. Common screen contract

Every screen specification must define: purpose, entry points, user roles, data shown, primary/secondary actions, validation, permissions, offline tier, loading/empty/error states, accessibility, analytics events and acceptance tests.

## 2. Core screens

| Screen | Core content | Key actions |
|---|---|---|
| Home | Greeting, search, AI Mitra, pinned services, reminders | Open service, ask assistant, manage shortcuts |
| All Services | Search, categories, filters, module cards | Browse, pin, open service |
| Service detail | Purpose, eligibility, requirements, steps, availability | Start workflow, save draft, get help |
| AI Mitra | Conversation, voice controls, suggested prompts, action summary | Ask, dictate, review, confirm or cancel |
| Family Centre | Family members, invitations, shared tasks and grants | Invite, manage grant, revoke access |
| Money Manager | User-entered/imported records and summaries | Add record, import statement, export |
| Business Centre | Stock, suppliers, customers and performance | Create/update business record |
| Education Centre | Learning, exams, attendance and career tools | Plan, track, practise |
| Agriculture Centre | Crop, land, irrigation and labour tools | Plan, record, view guidance |
| Document Centre | Private files, folders, scan and status | Capture, upload, organise, share |
| Health Centre | User-managed records, appointments and reminders | Add record, prepare visit |
| Village Products | Seller discovery, listings, provenance and order status | Browse, enquire, purchase where enabled |
| My Account | Profile, language, security, consent and export | Update settings, manage privacy |
| Notifications | Reminder and delivery history | Open related task, change preferences |
| Search | Unified results with category and permission-aware filtering | Open result, refine query |
| Sync status | Pending operations, failures and conflicts | Retry safe operation, resolve conflict |
| Helpdesk | Help articles, ticket and contact options | Find help, submit ticket |

## 3. Workflow screens

Sensitive workflows require a review screen that presents exact action, recipient, amount or data scope, provider, fees where known and reversibility. Provide edit, cancel and explicit confirm actions. Confirmation must bind to the exact payload/version.

## 4. Screen states

Every screen must cover:
- Initial and refresh loading.
- No data and first-use guidance.
- Partial data and provider unavailable.
- Offline and pending sync.
- Validation error and recoverable failure.
- Access denied and permission not granted.
- Conflict and user resolution.
- Completed state backed by authoritative result.

## 5. Responsive behaviour

Define mobile, tablet and desktop layouts. Dense tables may become stacked cards on mobile, but retain labels and meaningful reading order. Do not make essential actions hover-only.

## 6. Delivery rule

This document is not a substitute for detailed wireframes or module specifications. Each of the 102 modules must receive a module-specific screen and workflow design before implementation.
