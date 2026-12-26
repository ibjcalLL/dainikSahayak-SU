# WP-07 — R3 High Semantic Review, Wave C

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Capability traceability and specification reconciliation
- Review wave: R3 High, Wave C (five modules)
- Review date: 2026-12-26
- Status: First-pass semantic review and proposed mapping refinements recorded; independent approval pending
- Modules: mod_11, mod_12, mod_13, mod_15 and mod_18

## 1. Scope and method

Reviewed the five current module specifications against their stated workflows, exclusions, data model, integration boundaries and corresponding proposed 38-capability R/O/C/N rows. The review removed assignments that treated document/report export as structured data exchange, or treated official links and editable drafts as provider integrations.

This is an internal first-pass semantic review. It is not financial/tax/agriculture/legal advice, government authorisation, domain-specialist sign-off, security certification, provider approval, implementation validation or release authorisation.

## 2. Module dispositions

| Module | Proposed refinements | Principal boundary / remaining gate |
|---|---|---|
| mod_11 Post Office RD / SIP Savings Estimator | Capability 33 moved C → N. | Estimate/report export is not structured data import/export. RD official rates require dated verified sources; SIP returns remain user-entered hypothetical scenarios, never recommendations or guarantees. |
| mod_12 GST Tax & Shop Profit Margin Calculator | Capability 33 moved C → N. | Itemised calculation/report export is not structured data exchange. No GST portal, filing, payment, statutory classification or compliance guarantee. Current rates and rules require authoritative dated sources and tax/accounting review. |
| mod_13 Gold Loan Value & Interest Estimator | Capability 33 moved C → N. | Scenario output export is not structured data exchange. No gold authentication, guaranteed price, lender eligibility/approval, credit recommendation, application or transaction. |
| mod_15 Mandi Harvest Profit & Transport Calculator | Capability 33 moved C → N. | Harvest scenario/report export is not structured data exchange. Live mandi prices, route distances and market fees require dated source provenance; no sale execution or guaranteed price. |
| mod_18 Ration Card Member Add / Name Correction | Capabilities 21, 22, 24 and 25 moved C → N. | Editable draft/checklist and official-link handoff do not define form-autofill, authenticity verification, authorised government API gateway or DigiLocker retrieval. West Bengal/state-specific procedure needs specialist and source validation. |

## 3. Findings added to the consolidated remediation register

### WP07-R110 — Savings scenario export is not structured data exchange (mod_11)

- The module separates verified Post Office RD scheme calculations from hypothetical SIP return illustrations using user-entered assumptions.
- Capability 33 is proposed N because exporting an estimate/document is not a defined structured import/export workflow.
- RD rates require verified source/effective dates and eligibility caveats; SIP downside/zero-return scenarios, fee/tax exclusions and formula assumptions must remain visible.
- No investment recommendation, suitability assessment, guaranteed return, account access or transaction execution.

### WP07-R111 — GST/margin reports do not justify structured data exchange (mod_12)

- Current scope is configurable tax arithmetic, margin/markup calculations and itemised reports based on user inputs.
- Capability 33 is proposed N; document/report output is distinct from structured data exchange.
- Jurisdiction, tax year, rates, classification, exemptions, place-of-supply and rounding require authoritative dated evidence and qualified tax/accounting review.
- No GST filing, registration determination, return submission, payment or compliance guarantee.

### WP07-R112 — Gold-loan estimate export is not structured data exchange (mod_13)

- Current scope estimates hypothetical loan scenarios using user-entered weight, purity, valuation and lender terms.
- Capability 33 is proposed N; no structured schema exchange is defined.
- Inputs may be assumed/unverified; no gold authentication, valuation certificate, lender approval, credit recommendation or transaction.
- Clearly separate market-price assumptions from lender terms and show sensitivity/uncertainty.

### WP07-R113 — Harvest-profit reports do not justify structured data exchange (mod_15)

- Current scope is user-entered harvest quantity, grade, price, deductions, transport and handling cost scenarios.
- Capability 33 is proposed N because estimate/document export is not structured data import/export.
- Live mandi price, market fee, route distance and weather information require geography, unit, retrieval time, effective date and stale/unavailable state.
- No guaranteed price, buyer verification, official weighment, sale execution or financial recommendation.

### WP07-R114 — Ration-card preparation does not imply four external adapters (mod_18)

- The workflow separates add-member and name-correction preparation, provides source-dated checklists, validates completeness and prepares editable drafts.
- Capabilities 21 (form autofill), 22 (document authenticity verification), 24 (government integration gateway) and 25 (DigiLocker) are proposed N because no corresponding workflow/provider is specified.
- Opening a verified official link is a user-initiated handoff, not an API gateway or submission. Optional document-vault handoff is only through explicit user consent.
- Do not collect OTPs, portal credentials, full identity numbers by default, or infer household consent. No eligibility adjudication or official record change.

## 4. Positive controls retained

- mod_11: separate RD and SIP calculation semantics, user-entered assumptions, zero/downside scenarios, dated scheme source and no guaranteed return.
- mod_12: user-selected classification/rates clearly distinguished from verified law, margin vs markup, effective dates, tax rounding and no filing claim.
- mod_13: gross/net weight, purity assumptions, valuation provenance, lender-entered terms, sensitivity and no authentication/approval claim.
- mod_15: quantity/unit integrity, source/date/geography for market data, cost components, break-even arithmetic and no sale execution.
- mod_18: distinct add/correction workflows, source-dated jurisdiction checklist, masked card reference, adult household member consent, acting-on-behalf authority, no auto-submit and official-handoff state distinct from submission.
- All five: least privilege, explicit export/share/delete confirmation, privacy-safe telemetry, offline/sync integrity, source freshness and no false provider-success claims.

## 5. Artefact and tracker reconciliation

- Updated five module specification capability sections and first-pass review status.
- Updated five mapping rows in WP-07 Batch 02; each row retains all 38 unique capability IDs exactly once.
- Updated tracker rows to record first-pass R3 High Wave C semantic review complete; specification status remains Draft and release decisions remain Open.
- Updated capability-to-module matrix consumer lists.
- Added WP07-R110–R114 to the consolidated remediation register; all remain Open.

## 6. Acceptance and closure conditions

- [x] Five R3 High module drafts and mapping rows reviewed against actual scope.
- [x] Unsupported capability assignments refined with explicit rationale.
- [x] All five mapping rows retain 38 unique capability IDs with no overlap or omission.
- [x] Specifications, tracker and traceability artefacts reconciled.
- [ ] Product/domain and engineering owners assigned.
- [ ] Independent financial, tax/accounting, agriculture, West Bengal/public-distribution, legal, security and privacy specialists sign off.
- [ ] Official scheme, tax, market and government-procedure source evidence accepted.
- [ ] Calculation golden vectors, synthetic tests, abuse tests, localisation/accessibility and recovery evidence accepted.
- [ ] Residual risk owners and final risk tiers confirmed.

**Disposition:** First-pass R3 High semantic review complete for mod_11, mod_12, mod_13, mod_15 and mod_18. WP07-R110–R114 are Open. WP07-R005 remains Open. No module is approved, implemented, tested or released by this review.
