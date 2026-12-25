# Services Catalogue and Discovery UX

- Status: Proposed discovery experience for the approved 102-module planning scope

## 1. Goals

Help users find the right service quickly without requiring knowledge of internal module IDs or technical categories.

## 2. Catalogue structure

- Search all services by everyday language.
- Browse category hubs and curated collections.
- Show recently used, pinned and recommended services.
- Support voice-assisted discovery through AI Mitra.
- Allow filters for category, availability, offline support and user-selected favourites.

## 3. Service card content

Each card should include:
- Clear service name and plain-language purpose.
- Category and concise benefit.
- Availability state.
- Offline capability label where relevant.
- Optional pinned/favourite state.
- Accessible open action.

Do not show a service as available if its required provider or feature is not enabled. Distinguish planned, in development, available, limited and unavailable states.

## 4. Search behaviour

Support Bengali, Banglish, Hindi, Hinglish and English queries, common spelling variants and carefully evaluated transliteration. Provide suggestions without silently changing the query. Search results must respect user permissions and must not reveal private record titles to unauthorised users.

## 5. Taxonomy and module identity

Maintain stable module IDs in the catalogue data, but do not expose IDs as the main user-facing label. Categories are navigational groupings and can include multiple modules. Keep module metadata separate from shared platform capabilities.

## 6. Discovery recommendations

Recommendations may use explicit favourites, recent use and user-selected interests. Provide controls to dismiss or disable recommendations. Do not infer health, religion, political views, financial distress or other sensitive traits to drive recommendations.

## 7. Empty and unavailable states

Explain whether no result exists, the module is not yet released, a provider is unavailable or the user's region/account is unsupported. Offer a safe alternative or help route where possible.

## 8. Acceptance criteria

A first-time user can find a service using search or categories, understand what it does and whether it is available, identify offline limits, and reach the same destination through navigation or AI Mitra.
