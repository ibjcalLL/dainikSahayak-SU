# Privacy, Consent and Personal-Data Governance

- Status: Proposed governance baseline; legal review required before launch
- Jurisdiction: India-first product planning, with other markets assessed before expansion

## 1. Privacy principles

Collect only what a feature needs, explain why, limit use to that purpose, protect it, retain it only as long as justified and give users meaningful control. Privacy obligations must be assessed under applicable law and current rules; this document is not legal advice or a compliance certification.

## 2. Data inventory

Every module must maintain a data inventory recording:
- Data element and classification.
- Purpose and lawful basis/consent mechanism as applicable.
- Source and collection method.
- Data owner and processors.
- Recipients and external transfers.
- Retention and deletion rule.
- Security controls and access roles.
- User rights and support path.

## 3. Consent and permissions

- Separate consent by purpose where required.
- Use plain language and Bengali, Hindi and English explanations.
- Do not bundle unrelated optional permissions.
- Record consent text/version, timestamp, scope and withdrawal.
- Make withdrawal as accessible as granting consent.
- Re-check consent before new or materially changed processing.
- Device permission is not a substitute for product-level consent.

## 4. Sensitive domains

Health, financial, identity, legal, family and private document data require heightened controls. Do not use such content for advertising or unrelated profiling. Do not use it for AI model training unless a separate, explicit, lawful and carefully reviewed choice is introduced.

## 5. AI data governance

Explain when data is sent to an AI provider, what categories may be processed, retention options and available alternatives. Minimise context, redact unnecessary identifiers, restrict provider retention where possible and do not send vault contents by default. User consent does not remove the need for security and purpose limitation.

## 6. User controls

Plan for:
- Access and correction workflows.
- Data export in practical formats.
- Consent review and withdrawal.
- Family sharing review and revocation.
- Account deactivation and deletion requests.
- Notification and communication preferences.
- Support contact and grievance escalation.

## 7. Retention and deletion

Define retention per data class and legal/business need. Deletion workflows must address primary databases, object storage, search indexes, caches, local replicas, processors and backup expiry. Explain any legally required retention or delayed deletion. Keep a minimal deletion audit record where lawful.

## 8. Children and vulnerable users

Assess age assurance, parental/guardian permissions and child-safety requirements before enabling relevant services. Avoid collecting children's data by default. Provide accessible explanations and safe escalation paths.

## 9. Governance and review

Assign a privacy owner, maintain a processing inventory, conduct impact assessments for high-risk features, review processor contracts and cross-border transfers, and re-assess when a new module or integration is added. Obtain qualified India privacy counsel before production launch.
