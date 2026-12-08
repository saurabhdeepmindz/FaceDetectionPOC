# OWASP web probe plan - FaceDetectAPI (FDAPI) (v0.1)

Version 0.1 | 6 December 2026 | made with create-test-cases-owasp-web v1.0, on top of the security cases v0.4 (S23). Plain words. Blue "Suggested" marks are for the owner to confirm.

[TOC]

## 1. Scope and environment

| Item | Position |
|---|---|
| What is probed | The running admin console and the two APIs (device API `/v1`, console API `/admin/v1`) from outside, with the roles and data of the test data pack (accounts ACC-P1 to ACC-S4, data sets DS-01 to DS-08) |
| Where | Staging owned by the project only. Never a customer production system without written permission (rule 1) |
| When | Per release, after the code controls pass (S23 cases) and before the release gate |
| Tools | pytest with httpx, Playwright, OWASP ZAP baseline scan, Semgrep or Bandit and Ruff security rules, Trivy, pip-audit and npm audit (named in the secure coding baseline section 5; ZAP and Semgrep are Suggested) |
| Status | Nothing has been run: there is no running application yet. Every probe below is Proposed |

## 2. Probes per A-code

| A-code | Probe | Tool | Where in FDAPI | Cases it reuses (S23) |
|---|---|---|---|---|
| A01 Broken access control | Every route with another role and another company; forged ids; direct URL to a hidden page | Playwright and pytest role matrix | Abuse cases: no credential, wrong role or scope, wrong company, forged id (all epics) | TC-SEC01-001-S01, TC-SEC01-002-S01, TC-SEC01-003-S01, TC-SEC01-004-S01, TC-SEC01-028-S01, TC-SEC01-028-S02 (N/A: SC-A01-04) |
| A02 Cryptographic failures | Cookie flags (Secure, HttpOnly, SameSite), TLS only, no secret in replies, no-store on sensitive pages | pytest header check; Playwright cookie read | Sign-in, key creation and export replies; plain HTTP redirect | TC-SEC01-013-S01, TC-SEC01-013-S02, TC-SEC01-017-S01, TC-SEC01-020-S01, TC-SEC01-020-S02, TC-SEC01-021-S01, TC-SEC01-023-S01 |
| A03 Injection | SQL, script, header and log injection strings in every text field and query | pytest with the payload list; ZAP baseline; Playwright for stored markup | Abuse case: injected control characters; route sweep (TC-SEC01-028) | TC-SEC01-005-S01, TC-SEC01-005-S02, TC-SEC01-006-S01, TC-SEC01-006-S02, TC-SEC01-006-S03, TC-SEC01-007-S01, TC-SEC01-008-S01 |
| A04 Insecure design | Abuse of the workflow: skip a step, repeat, race | Playwright journeys; pytest concurrent calls | Journeys of S22; abuse case: repeated attempts; idempotency tests | TC-SEC01-001-S02, TC-SEC01-009-S01, TC-SEC01-010-S01, TC-SEC01-010-S02, TC-SEC01-011-S01, TC-SEC01-025-S01 |
| A05 Security misconfiguration | Header set, error pages without stack traces, default accounts, open ports, CORS, no docs endpoint in production | pytest header check; ZAP baseline; Trivy | Every page and route of staging | TC-SEC01-021-S02, TC-SEC01-021-S03, TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03, TC-SEC01-026-S01 |
| A06 Vulnerable and outdated components | Production dependency audit; component list for the release | pip-audit, npm audit --omit=dev, SBOM check | Pipeline gate (SC-A06-01 to 05) | TC-SEC01-023-S02, TC-SEC01-023-S03, TC-SEC01-023-S04, TC-SEC01-024-S01, TC-SEC01-024-S02 |
| A07 Identification and authentication failures | Lock-out, session expiry, refresh rotation, password rules, reset links, second factor | pytest; Playwright | Sign-in status matrix of EPIC-LGN-01 (54 cells); abuse case: no credential | TC-SEC01-014-S01, TC-SEC01-014-S02, TC-SEC01-014-S03, TC-SEC01-015-S01, TC-SEC01-015-S02, TC-SEC01-016-S01, TC-SEC01-016-S02 (N/A: SC-A07-05) |
| A08 Software and data integrity failures | Pipeline-only image builds, checked model files, audit chain, lock files | static checks; tamper test | SC-A08-01, 02, 03, 06; SC-A08-04, 05, 07 are N/A | TC-SEC01-012-S01, TC-SEC01-018-S01, TC-SEC01-024-S03, TC-SEC01-024-S04 (N/A: SC-A08-04, SC-A08-05, SC-A08-07) |
| A09 Security logging and monitoring failures | Audit record for every sign-in and administrator action; no password, key or template in logs; alert on repeated failures | pytest on the audit store; log scan | SC-A09-01 to 05 | TC-SEC01-017-S02, TC-SEC01-018-S02, TC-SEC01-019-S01, TC-SEC01-019-S02, TC-SEC01-019-S03 |
| A10 Server-side request forgery | Outbound calls only to allow-listed hosts; a web address where an image is expected is refused | pytest with blocked hosts | INVALID_IMAGE case of the device routes; SC-A10-01 is N/A (no feature fetches a user-given address) | TC-SEC01-027-S01, TC-SEC01-027-S02 (N/A: SC-A10-01) |

## 3. Abuse cases by epic (the A01, A03, A04 and A07 probes run these)

| Abuse case | Epic and case id |
|---|---|
| No credential | API-01 TC-API01-014-S06; API-02 TC-API02-016-S07; API-03 TC-API03-016-S06; API-04 TC-API04-007-S04; API-05 TC-API05-015-S01; API-06 TC-API06-011-S05; API-07 TC-API07-013-S04; API-08 TC-API08-015-S04; LGN-01 TC-LGN01-023-S04; PLT-01 TC-PLT01-014-S05; PLT-02 TC-PLT02-012-S07; PLT-03 TC-PLT03-014-S09; PLT-04 TC-PLT04-016-S08; TEN-01 TC-TEN01-018-S10; TEN-02 TC-TEN02-012-S09; TEN-03 TC-TEN03-011-S09; TEN-04 TC-TEN04-012-S10; TEN-05 TC-TEN05-014-S09; TEN-06 TC-TEN06-014-S09; TEN-07 TC-TEN07-015-S08; TEN-08 TC-TEN08-008-S07; TEN-09 TC-TEN09-009-S07; TEN-10 TC-TEN10-008-S07 |
| Wrong role or scope | API-01 TC-API01-014-S07; API-02 TC-API02-016-S08; API-03 TC-API03-016-S07; API-04 TC-API04-007-S05; API-05 TC-API05-015-S02; API-06 TC-API06-011-S06; API-07 TC-API07-013-S05; API-08 TC-API08-015-S05; LGN-01 TC-LGN01-023-S05; PLT-01 TC-PLT01-014-S06; PLT-02 TC-PLT02-012-S08; PLT-03 TC-PLT03-014-S10; PLT-04 TC-PLT04-016-S09; TEN-01 TC-TEN01-018-S11; TEN-02 TC-TEN02-012-S10; TEN-03 TC-TEN03-011-S10; TEN-04 TC-TEN04-012-S11; TEN-05 TC-TEN05-014-S10; TEN-06 TC-TEN06-014-S10; TEN-07 TC-TEN07-015-S09; TEN-08 TC-TEN08-008-S08; TEN-09 TC-TEN09-009-S08; TEN-10 TC-TEN10-008-S08 |
| Wrong company | API-01 TC-API01-014-S08; API-02 TC-API02-016-S09; API-03 TC-API03-016-S08; API-04 TC-API04-007-S06; API-05 TC-API05-015-S03; API-06 TC-API06-011-S07; API-07 TC-API07-013-S06; API-08 TC-API08-015-S06; LGN-01 TC-LGN01-023-S06; PLT-01 TC-PLT01-014-S07; PLT-02 TC-PLT02-012-S09; PLT-03 TC-PLT03-014-S11; PLT-04 TC-PLT04-016-S10; TEN-01 TC-TEN01-018-S12; TEN-02 TC-TEN02-012-S11; TEN-03 TC-TEN03-011-S11; TEN-04 TC-TEN04-012-S12; TEN-05 TC-TEN05-014-S11; TEN-06 TC-TEN06-014-S11; TEN-07 TC-TEN07-015-S10; TEN-08 TC-TEN08-008-S09; TEN-09 TC-TEN09-009-S09; TEN-10 TC-TEN10-008-S09 |
| Forged id in the path | API-01 TC-API01-014-S09; API-02 TC-API02-016-S10; API-03 TC-API03-016-S09; API-04 TC-API04-007-S07; API-05 TC-API05-015-S04; API-06 TC-API06-011-S08; API-07 TC-API07-013-S07; API-08 TC-API08-015-S07; LGN-01 TC-LGN01-023-S07; PLT-01 TC-PLT01-014-S08; PLT-02 TC-PLT02-012-S10; PLT-03 TC-PLT03-014-S12; PLT-04 TC-PLT04-016-S11; TEN-01 TC-TEN01-018-S13; TEN-02 TC-TEN02-012-S12; TEN-03 TC-TEN03-011-S12; TEN-04 TC-TEN04-012-S13; TEN-05 TC-TEN05-014-S12; TEN-06 TC-TEN06-014-S12; TEN-07 TC-TEN07-015-S11; TEN-08 TC-TEN08-008-S10; TEN-09 TC-TEN09-009-S10; TEN-10 TC-TEN10-008-S10 |
| Repeated attempts | API-01 TC-API01-014-S10; API-02 TC-API02-016-S11; API-03 TC-API03-016-S10; API-04 TC-API04-007-S08; API-05 TC-API05-015-S05; API-06 TC-API06-011-S09; API-07 TC-API07-013-S08; API-08 TC-API08-015-S08; LGN-01 TC-LGN01-023-S08; PLT-01 TC-PLT01-014-S09; PLT-02 TC-PLT02-012-S11; PLT-03 TC-PLT03-014-S13; PLT-04 TC-PLT04-016-S12; TEN-01 TC-TEN01-018-S14; TEN-02 TC-TEN02-012-S13; TEN-03 TC-TEN03-011-S13; TEN-04 TC-TEN04-012-S14; TEN-05 TC-TEN05-014-S13; TEN-06 TC-TEN06-014-S13; TEN-07 TC-TEN07-015-S12; TEN-08 TC-TEN08-008-S11; TEN-09 TC-TEN09-009-S11; TEN-10 TC-TEN10-008-S11 |
| Oversized and malformed input | API-01 TC-API01-014-S11; API-02 TC-API02-016-S12; API-03 TC-API03-016-S11; API-04 TC-API04-007-S09; API-05 TC-API05-015-S06; API-06 TC-API06-011-S10; API-07 TC-API07-013-S09; API-08 TC-API08-015-S09; LGN-01 TC-LGN01-023-S09; PLT-01 TC-PLT01-014-S10; PLT-02 TC-PLT02-012-S12; PLT-03 TC-PLT03-014-S14; PLT-04 TC-PLT04-016-S13; TEN-01 TC-TEN01-018-S15; TEN-02 TC-TEN02-012-S14; TEN-03 TC-TEN03-011-S14; TEN-04 TC-TEN04-012-S15; TEN-05 TC-TEN05-014-S14; TEN-06 TC-TEN06-014-S14; TEN-07 TC-TEN07-015-S13; TEN-08 TC-TEN08-008-S12; TEN-09 TC-TEN09-009-S12; TEN-10 TC-TEN10-008-S12 |
| Injected control characters | API-01 TC-API01-014-S12; API-02 TC-API02-016-S13; API-03 TC-API03-016-S12; API-04 TC-API04-007-S10; API-05 TC-API05-015-S07; API-06 TC-API06-011-S11; API-07 TC-API07-013-S10; API-08 TC-API08-015-S10; LGN-01 TC-LGN01-023-S10; PLT-01 TC-PLT01-014-S11; PLT-02 TC-PLT02-012-S13; PLT-03 TC-PLT03-014-S15; PLT-04 TC-PLT04-016-S14; TEN-01 TC-TEN01-018-S16; TEN-02 TC-TEN02-012-S15; TEN-03 TC-TEN03-011-S15; TEN-04 TC-TEN04-012-S16; TEN-05 TC-TEN05-014-S15; TEN-06 TC-TEN06-014-S15; TEN-07 TC-TEN07-015-S14; TEN-08 TC-TEN08-008-S13; TEN-09 TC-TEN09-009-S13; TEN-10 TC-TEN10-008-S13 |

## 4. Rules

1. A finding is a defect: severity from DEFECT-SEVERITY, an evidence file, and the control it breaks (SC-Axx-nn). S1 and S2 stop the release.
2. A tool warning that is not a real defect is logged as an accepted risk with a reason, never deleted.
3. A probe that needs the real environment (headers behind the load balancer, certificates, container user) runs on staging; where it cannot, it is a named skip with the owner below.

## 5. Report per release (filled after each run)

| A-code | Probes run | Findings | Skips and owner |
|---|---|---|---|
| A01 | not run | none yet | none |
| A02 | not run | none yet | Certificates and headers at the load balancer: DevOps engineer |
| A03 | not run | none yet | none |
| A04 | not run | none yet | none |
| A05 | not run | none yet | Open ports and container user: DevOps engineer |
| A06 | not run | none yet | Component list per release: Team lead |
| A07 | not run | none yet | none |
| A08 | not run | none yet | Branch rules and runner settings: Team lead |
| A09 | not run | none yet | Log store settings and alert delivery: DevOps engineer |
| A10 | not run | none yet | none |
