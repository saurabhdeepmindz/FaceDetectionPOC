# Sub-tasks US-API03-013 Security reviewer sees the service refuse to start with a tampered model or a risky dependency

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As a security reviewer, I want the service to stay not-ready when a live-person model file differs from its checksum and the build to stop for a known critical or high finding, so that checks never run on altered parts.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-013 Security reviewer sees the service refuse to start with a tampered model or a risky dependency |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: none |
| Sub-tasks | 2 (`ST-API03-013-BE-01` to `ST-API03-013-BE-02`) |
| Test cases | 1 (S) |
| Test-pack card | `ST-API03-013-BE-01` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-013-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-013-01 | AC-SEC-API-03-13 | the service does not become ready, or the build stops. | `TC-API03-013-S01` security (pytest) | `ST-API03-013-BE-01`, `ST-API03-013-BE-02` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| Reuse ModelIntegrityService (EPIC-SEC-01; name suggested) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse PipelineGates (EPIC-SEC-01; name suggested) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-013-BE-01` | all test cases of the story: TC-API03-013-S01 | no production code yet: placeholders only |
| 2 | `ST-API03-013-BE-01` | `TC-API03-013-S01` | ModelIntegrityService.verify_all |
| 3 | `ST-API03-013-BE-02` | `TC-API03-013-S01` | PipelineGates.dependency_audit |

## 5. The sub-tasks

### ST-API03-013-BE-01 Wire the model checksum check at start-up

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/ml_runtime/ (EPIC-SEC-01; name suggested). Wired in: main.create_app start-up and readiness; covers the two live-person model files. Action: reuse and wire |
| Classes and methods | ModelIntegrityService.verify_all |
| What to do | Reuse `ModelIntegrityService.verify_all` (backend/libs/ml_runtime/ (EPIC-SEC-01; name suggested)). Do not rebuild it. Call it where the LLD says: main.create_app start-up and readiness; covers the two live-person model files. Write the test that proves the behaviour: The two live-person model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready. |
| Depends on | Reuse ModelIntegrityService (EPIC-SEC-01; name suggested) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-013-S01`. Files: S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A08 · AC-SEC-API-03-13 · The two live-person model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-03-13 passes, and `@owasp A08 AC-SEC-API-03-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-013-BE-02 Wire the dependency audit gate in make check

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: build pipeline gate of `make check` (EPIC-SEC-01; name suggested). Wired in: the build. Action: reuse and wire |
| Classes and methods | PipelineGates.dependency_audit |
| What to do | Reuse `PipelineGates.dependency_audit` (build pipeline gate of `make check` (EPIC-SEC-01; name suggested)). Do not rebuild it. Call it where the LLD says: the build. Write the test that proves the behaviour: The build stops on a critical or high dependency finding that has a fix. |
| Depends on | Reuse PipelineGates (EPIC-SEC-01; name suggested) |
| Test first | `TC-API03-013-S01` (AC-US-API03-013-01). Written in the files named by the test-pack card `ST-API03-013-BE-01` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (no steps table for this method) |
| OWASP | A06 · AC-SEC-API-03-13 · The build stops on a critical or high dependency finding that has a fix |
| Done when | the cases TC-API03-013-S01 pass; the security test S01 of AC-SEC-API-03-13 passes, and `@owasp A06 AC-SEC-API-03-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-013-BE-01` | AC-US-API03-013-01 | TC-API03-013-S01 | ModelIntegrityService.verify_all | LLD 6.6 |
| `ST-API03-013-BE-02` | AC-US-API03-013-01 | TC-API03-013-S01 | PipelineGates.dependency_audit | LLD 6.6 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Model licences may limit commercial or on-premise use (HLD risk 2, Appendix B item 13). | {blue}Complete the legal review before build.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
