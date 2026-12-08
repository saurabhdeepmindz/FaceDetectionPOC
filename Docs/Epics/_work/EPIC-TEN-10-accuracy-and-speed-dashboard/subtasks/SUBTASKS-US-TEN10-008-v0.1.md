# Sub-tasks US-TEN10-008 Accuracy and speed epic test pack: isolation, roles, no live accuracy, build checks

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-008. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-008 Accuracy and speed epic test pack: isolation, roles, no live accuracy, build checks (INT) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S7 (6.7); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 2 cards (ST-TEN10-008-IN-01 to ST-TEN10-008-IN-02) |
| Contracts | none owned; uses none |
| Test cases | 6 (4 security) |
| Test-pack card | ST-TEN10-008-IN-01 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-008.1 | AC-TEN-17-02 | {blue}Given live gate traffic with known outcomes, when the dashboard figures are read, then FAR, FRR, APCER and BPCER do not move; only a stored run changes them.{/blue} | TC-TEN10-008-P01, TC-TEN10-008-E01 | ST-TEN10-008-IN-01, ST-TEN10-008-IN-02 |
| TEN10-008.2 | AC-SEC-TEN-17-01 | Given users of two tenants, when each tries the other's gate, run id or figures on every call, then nothing of the other tenant is returned and every attempt is recorded. | TC-TEN10-008-S01 | ST-TEN10-008-IN-01 |
| TEN10-008.3 | AC-SEC-TEN-17-03 | {blue}Given a Viewer, when any call that stores, starts or changes an evaluation run or a target is tried, then the server refuses it; reading and exporting work.{/blue} | TC-TEN10-008-S02 | ST-TEN10-008-IN-01 |
| TEN10-008.4 | AC-SEC-TEN-17-04 | {blue}Given a Platform Super Admin or Platform Support user, when they call the tenant routes, then the server refuses them.{/blue} | TC-TEN10-008-S03 | ST-TEN10-008-IN-01 |
| TEN10-008.5 | AC-SEC-TEN-17-16 | Given the chart library added for the graphs (Recharts, MIT, suggested in HLD 20.4), when the build runs, then it comes only from the approved registry, is locked in the lock file, is in the bill of materials, and critical and high findings with a fix stop the build. | TC-TEN10-008-S04 | ST-TEN10-008-IN-01 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| none beyond the story's own cards | - | - |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-008-IN-01 | TC-TEN10-008-P01, TC-TEN10-008-S01, TC-TEN10-008-S02, TC-TEN10-008-S03, TC-TEN10-008-S04 | the test file `backend/tests/security/telemetry/test_accuracy_speed_role_matrix.py` itself (red) |
| 2 | ST-TEN10-008-IN-02 | TC-TEN10-008-E01 | the test file `frontend/tests/e2e/monitoring/accuracy-speed-isolation.spec.ts` itself (red) |

## 5. The sub-tasks

### ST-TEN10-008-IN-01 test_accuracy_speed_role_matrix.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/telemetry/test_accuracy_speed_role_matrix.py` (New) |
| Classes and methods | `TestAccuracySpeedRoleMatrix`, `TestNoLiveAccuracy`, `TestAccuracySpeedDependencyAudit` (two tenants, Viewer, platform roles, console and key calls; live traffic does not move FAR or FRR; dependency audit). Contract: C-TEN10-01 to C-TEN10-07 |
| What to do | 1. Create `backend/tests/security/telemetry/test_accuracy_speed_role_matrix.py` (New) before any code card is started.<br>2. Write these cases, red first: two tenants, Viewer, platform roles, console and key calls; live traffic does not move FAR or FRR; dependency audit.<br>3. Name each case with its id: TC-TEN10-008-P01, TC-TEN10-008-S01, TC-TEN10-008-S02, TC-TEN10-008-S03, TC-TEN10-008-S04.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-008-P01, TC-TEN10-008-S01, TC-TEN10-008-S02, TC-TEN10-008-S03, TC-TEN10-008-S04. Pack card: ST-TEN10-008-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), file table row ST-TEN10-008-IN-01 |
| OWASP | A06 · AC-SEC-TEN-17-16 · Recharts comes only from the approved registry, is in the lock file and the bill of materials; critical and high findings with a fix stop the build; A01 · AC-SEC-TEN-17-01 · proves the control built in ST-TEN10-001-BE-03: A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused; A01 · AC-SEC-TEN-17-03 · proves the control built in ST-TEN10-001-BE-02: A Viewer can read and export but no call stores, starts or changes a run or a target (none exists; write methods are refused); A01 · AC-SEC-TEN-17-04 · proves the control built in ST-TEN10-001-BE-03: Platform Super Admin and Platform Support are refused on the tenant routes until a decision gives them a right |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-008-P01, TC-TEN10-008-E01, TC-TEN10-008-S01, TC-TEN10-008-S02, TC-TEN10-008-S03, TC-TEN10-008-S04); the security test(s) `TC-TEN10-008-S04` of AC-SEC-TEN-17-16 pass, and `@owasp A06 AC-SEC-TEN-17-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-008-IN-02 accuracy-speed-isolation.spec.ts

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/tests/e2e/monitoring/accuracy-speed-isolation.spec.ts` (New) |
| Classes and methods | Playwright: other tenant's gate or run id gives a plain message and nothing else. Contract: C-TEN10-01, C-TEN10-02 |
| What to do | 1. Create `frontend/tests/e2e/monitoring/accuracy-speed-isolation.spec.ts` (New) before any code card is started.<br>2. Write these cases, red first: Playwright: other tenant's gate or run id gives a plain message and nothing else.<br>3. Name each case with its id: TC-TEN10-008-E01.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/e2e-playwright/. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-008-E01. Pack card: ST-TEN10-008-IN-01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S7 (6.7), file table row ST-TEN10-008-IN-02 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-008-IN-01 | TEN10-008.1, TEN10-008.2, TEN10-008.3, TEN10-008.4, TEN10-008.5 | TC-TEN10-008-P01, TC-TEN10-008-S01, TC-TEN10-008-S02, TC-TEN10-008-S03, TC-TEN10-008-S04 | `backend/tests/security/telemetry/test_accuracy_speed_role_matrix.py` | S7 (6.7) |
| ST-TEN10-008-IN-02 | TEN10-008.1 | TC-TEN10-008-E01 | `frontend/tests/e2e/monitoring/accuracy-speed-isolation.spec.ts` | S7 (6.7) |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists; until then build from the LLD steps named on the card, and copy the pseudo-code into the file when it arrives.
- Test first: write the cases of the test-pack card as red tests, then build.
- Update the LLD with the code in the same change; `@status` goes pseudo -> elaborated -> built.
- Where the decision register differs from the LLD, the register wins; the card says which DR.
- No password, hash, token, link or secret in any log or reply; the secure coding baseline applies to every card.
- Reuse the platform class named on the card; never rebuild it.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | none raised for this story | - | - |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-008 (2 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
