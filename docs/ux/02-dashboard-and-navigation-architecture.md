# Dashboard and Navigation Architecture

- Status: Proposed information architecture
- Clients: Android and responsive web

## 1. Primary navigation

| Destination | Purpose |
|---|---|
| Home | Personalised overview, pinned actions and reminders |
| Services | Browse and search the full service catalogue |
| AI Mitra | Voice/text assistant and guided workflows |
| Family | Family profiles, shared tasks and controlled sharing |
| Profile | Account, preferences, privacy, security and support |

Android uses bottom navigation for primary destinations. Web uses a persistent sidebar at suitable widths and compact navigation on small screens.

## 2. Home dashboard structure

1. Greeting and profile/language context.
2. Global search and quick command entry.
3. AI Mitra prominent entry point.
4. Pinned/frequently used services.
5. Relevant reminders and pending tasks.
6. Contextual category shortcuts.
7. Recent activity with truthful sync/action states.
8. Help and support access.

Personalisation must be explainable and controllable. Avoid exposing sensitive family or financial information on a shared-device home screen by default.

## 3. Category hubs

Provide discoverable hubs for Money, Business, Education, Agriculture, Documents, Health, Family, Government and Village Products. These are navigation groupings, not additional service modules.

## 4. Screen inventory

Initial screen inventory:
- Home dashboard.
- All Services and category view.
- AI Mitra assistant.
- Family Centre.
- Money Manager.
- Business Centre.
- Education Centre.
- Agriculture Centre.
- Document Centre.
- Village Products marketplace.
- Health Centre.
- My Account and settings.
- Notifications, global search, service detail, checkout, subscriptions, helpdesk, sync status and restricted admin console.

Each screen needs loading, empty, error, offline and permission-denied states.

## 5. Navigation rules

- Preserve back-stack and draft state where safe.
- Deep links must authenticate and re-authorise before showing private content.
- Search results and assistant suggestions must route to the same canonical service screen.
- Provide breadcrumbs on web for deep workflows.
- Do not hide critical account, privacy or emergency controls inside nested menus.

## 6. Experience modes

Candidate modes:
- Everyday User: balanced density and shortcuts.
- Senior Citizen: larger controls, simplified language and reduced clutter.
- Business/Professional: efficient records and task-focused dashboards.
- Farmer Mode: contextual agriculture information and offline-aware access.

Modes change presentation and prioritisation, not access rights or security rules.

## 7. Personalisation and privacy

Allow users to pin, reorder or hide non-essential dashboard sections. Do not infer sensitive attributes to personalise the home screen. Respect notification preferences and shared-device privacy.
