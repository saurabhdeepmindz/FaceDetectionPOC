# Annex G — Security and privacy design (FDAPI)

**Version:** v0.1 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft, belongs to HLD v0.2 (sections 11, 12 and 14)

**Purpose.** A face template is biometric personal data. This annex gathers, in one place, how FDAPI protects it: who holds which role, what can go wrong, which control answers each risk, how privacy duties are met, and what is still open. It supports the secure-coding baseline and the data-protection roadmap (FR-030, OI-003).

> This annex describes design intent. It is **not legal advice**. How India's Digital Personal Data Protection Act, 2023 and its rules apply to ABC and to Deepmindz must be confirmed by ABC's legal counsel (HLD Q-015). No certification (for example ISO 27001) is claimed.

## G.1 Roles

| Party | Cloud-hosted option | On-premise option |
|---|---|---|
| ABC | decides why and how employee faces are used (the "data fiduciary" under the Act, to be confirmed by counsel) | same |
| Deepmindz | runs the service for ABC (a "data processor", to be confirmed); needs a processing agreement | supplies and supports the software; does not hold the data unless asked |
| Employees | the people whose faces are enrolled ("data principals"); have rights to information, correction and erasure | same |

A data-processing agreement between ABC and Deepmindz covers purpose, instructions, sub-processors (the cloud provider), security measures, breach notice, return and deletion of data, and audits.

## G.2 What is protected

| Asset | Sensitivity | Held where |
|---|---|---|
| Face templates (512-number vectors) | high: biometric, cannot be changed if leaked | database only |
| Camera images | high | **not stored**: processed in memory and discarded (FR-028) |
| Employee id, name | medium | database |
| API keys, passwords, second-factor secrets | high | hashed or encrypted; secrets service |
| Check logs and audit logs | medium (contain ids and scores, no images) | database, 3-month retention |
| Models and configuration | medium | container image |

## G.3 Threats and controls

| # | Threat | Control | Where it lives | Checked by |
|---|---|---|---|---|
| T1 | A photo, screen or replayed video is shown to the camera | passive models, burst analysis, single-use challenge, optional infrared | `liveness` (HLD 12.2) | attack test (15.3) |
| T2 | A recorded burst is injected without a real camera | single-use challenge (45 s), request size and rate limits; device trust is the customer's terminal | `access`, `liveness` | replay test |
| T3 | Another tenant's data is read | tenant from the credential, repository filter, row-level security, separate roles | `access`, database | cross-tenant test |
| T4 | A stolen API key | keys stored as hashes, shown once, scoped, rate-limited, revocable at once, last-used shown | `api_keys`, `cache` | key tests |
| T5 | Administrator account takeover | Argon2id, second factor, lock after 5 failures, 15-minute idle timeout, rotating refresh token | `accounts` | sign-in tests |
| T6 | Template theft from the database | encryption at rest, least-privilege roles, access only through the service, audit | database, platform | access review |
| T7 | Template misuse after a model change | versioned templates, old version deleted at the end of a migration | `employees` | migration test |
| T8 | Injection, broken access control and the other common web risks | parameterised queries only, role and scope on every route, input validation, security headers | all apps | secure-coding checks, scans |
| T9 | Denial of service by large or many images | size caps, gzip cap, rate limits, bounded work pool, edge firewall | edge, `ml_runtime` | load test |
| T10 | Secrets in code, images or logs | settings only from the environment, `.env` never in an image, secret service, no biometric or secret data in logs | `config/`, pipeline | structure and secret scans |
| T11 | Vulnerable packages or images | dependency and image scans, bill of materials, pinned versions | pipeline | scan reports |
| T12 | A privileged insider reads biometric data | separate platform role that cannot read templates, audited actions, approval for support access | `accounts`, `audit` | access review |
| T13 | Loss of data | backups, point-in-time recovery, restore tests | platform | quarterly restore test |
| T14 | A model licence or a model fault creates harm | licence rule, accuracy and fairness measured on the customer's data across lighting and conditions | HLD 12.1, 15.3 | validation report |

## G.4 Cryptography and keys

| Use | Method | Key holder |
|---|---|---|
| In transit | TLS 1.2 or higher; HSTS | certificate service |
| Database and backups at rest | volume or service encryption with managed keys (KMS in the cloud, disk encryption on-premise) | key service |
| Passwords | Argon2id with a per-user salt | not reversible |
| API keys | SHA-256 of the full key (the secret is long and random) | not reversible |
| Second-factor secrets | application-level encryption with a key from the key service | key service |
| Webhook signatures | HMAC-SHA256 with a per-tenant secret | secret service |
| Signed update bundle (on-premise) | digital signature checked before install | Deepmindz release key |

Keys are rotated on a schedule and on suspicion; rotation of a data key does not need a re-enrolment. Application-level encryption of the template vector is not used because it would stop the index from searching; the protection is G.3 T3, T6 and T12 together (HLD decision G.1-03, to be confirmed with ABC).

## G.5 Privacy design

| Principle | How FDAPI supports it |
|---|---|
| Notice and consent | the tenant records consent per employee and purpose (`consent_records`, Phase 3); the console shows the status; withdrawal triggers deletion |
| Purpose limitation | templates are used only for the tenant's checks; no cross-tenant or secondary use; no training of models on customer data |
| Data minimisation | no images stored; only the template, quality figures and the customer's own id and name |
| Accuracy | enrolment quality gate; re-enrolment is easy; employee records editable |
| Storage limitation | check logs 3 months; templates until the employee is deleted or the tenant leaves; retention jobs run daily |
| Security safeguards | G.3 and G.4 |
| Rights of the individual | the tenant administrator can find, correct and delete an employee; deletion removes templates and records and writes a deletion record (FR-027); an export of what is held about a person is part of the roadmap (FR-030) |
| Children | not intended; enrolment of minors is a customer decision and would need a consent rule (open) |
| Data location | cloud option stays in India (Mumbai region), subject to ABC's answer (Q-011) |
| Breach handling | G.7 |

## G.6 Deletion and leaving

| Event | What is removed | When |
|---|---|---|
| An employee is deleted | templates, consent records, employee row; the person's outside ID is cleared from earlier check rows of that tenant and group (R127), the match score stays as a number alone | at once, by a queued job; deletion record kept |
| Consent withdrawn | same as above | on withdrawal |
| Check logs reach 3 months | log partitions | daily job |
| A tenant is offboarded | all tenant data after an agreed hand-over period (an export is offered first) | per agreement; ABC's rule is open (Q-016) |
| Backups | deleted data leaves backups when the backup expires (7 days) | automatic |

A deletion certificate (a signed statement of what was deleted and when) is part of the Phase 3 compliance work (FR-030).

## G.7 Incident response (outline)

1. Detect: alerts on failed sign-ins, unusual key use, error rates, access by privileged roles.
2. Contain: revoke keys, lock accounts, suspend the tenant, isolate the instance.
3. Assess: what data, which tenants, how many people, whether biometric data was exposed.
4. Notify: the processor tells the customer without delay and as the agreement and law require; the customer notifies the regulator and individuals where required.
5. Recover and learn: restore from backup if needed, write the cause and the fix, repeat the relevant test.

Contacts, timing and roles are fixed in the processing agreement; they are open until ABC answers.

## G.8 Logging and audit rules

* A request id on every call; the tenant id on every log row.
* **Never** logged: images, templates, passwords, keys, second-factor codes, tokens.
* Logged: the check outcome, reason code, scores, tier, timings, matched employee id; every administrator action (who, what, when, from where).
* Audit rows are append-only for the application; only the retention job deletes them. A tenant administrator can read and export its own rows.

## G.9 Secure development

Structure and import rules enforced by a checker; header, lint and type checks; unit and API tests; dependency, image and secret scans in the pipeline; a software bill of materials per release; code review on every change; the secure-coding controls of HLD section 11 mapped to tests. A penetration test is **not** in the build scope; if ABC requires one before go-live it is priced separately (Q-SEC-01).

## G.10 Open items

| # | Item | Needed from |
|---|---|---|
| 1 | Legal position of ABC and Deepmindz under the Act; processing agreement | ABC counsel, Deepmindz legal |
| 2 | Consent model and when the privacy features are needed (OI-003, Q-015) | ABC |
| 3 | Keep source photos after enrolment, or templates only (HLD G.1-04) | ABC |
| 4 | Template protection beyond disk encryption (HLD G.1-03) | ABC security |
| 5 | Attack level to defend against (print, screen, mask) and independent testing | ABC |
| 6 | Identity provider and password policy of ABC (Q-IAM-01, Q-IAM-02) | ABC |
| 7 | Data ownership and deletion when the agreement ends (Q-016) | ABC |
| 8 | Whether minors may be enrolled | ABC |
| 9 | Penetration test before go-live and who arranges it | ABC |
