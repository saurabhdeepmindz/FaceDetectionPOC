# Sub-tasks US-API03-003 Integrator developer gets one clear reason code for every spoof

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As an integrator developer, I want the burst decision rules to be applied in order and each spoof to be refused with its own reason code, so that the terminal can tell the person what to do and the log shows what was tried.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API03-003 Integrator developer gets one clear reason code for every spoof |
| Epic | EPIC-API-03 Live-person check |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-03-live-person-check-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: none; uses: C-API03-01 |
| Sub-tasks | 6 (`ST-API03-003-BE-01` to `ST-API03-003-BE-06`) |
| Test cases | 8 (C, J, P, S) |
| Test-pack card | `ST-API03-003-BE-05` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API03-003-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-003-01 | AC-API-03-02 | the rules of HLD 12.2 are applied in order and the first rule that fires decides: frozen frames, then appearance, then flat rigid motion, then borderline score with little movement, then screen glare; otherwise the burst is ... | `TC-API03-003-J01` unit (pytest); `TC-API03-003-P01` API (pytest + httpx) | `ST-API03-003-BE-01`, `ST-API03-003-BE-03`, `ST-API03-003-BE-04`, `ST-API03-003-BE-05` |
| AC-US-API03-003-02 | AC-API-03-05 | the reply is HTTP 422 rejected with SPOOF_DETECTED_MULTI_FRAME_PAD (appearance), STATIC_REPLAY_DETECTED (frozen or duplicated frames) or SCREEN_GLARE_SPOOF_SUSPECTED (glare), a message and a hint; no template is computed and ... | `TC-API03-003-J02` unit (pytest); `TC-API03-003-P02` API (pytest + httpx) | `ST-API03-003-BE-02`, `ST-API03-003-BE-04`, `ST-API03-003-BE-06` |
| AC-US-API03-003-03 | AC-API-03-06 | the code is PLANAR_MOTION_SPOOF_DETECTED or BORDERLINE_LOW_MOTION_SPOOF (HLD 12.2 rules 3 and 4; not named in FR-017.4, see Appendix B). | `TC-API03-003-J03` unit (pytest); `TC-API03-003-P03` API (pytest + httpx) | `ST-API03-003-BE-04` |
| {blue}AC-US-API03-003-04{/blue} | AC-SEC-API-03-17 | {blue}they carry the reason code, a short message and a hint, and no threshold value, model name or internal score limit; the detailed signals go to the log and, as the design decides, to administrator-scope keys (Appendix B).{/blue} | `TC-API03-003-S01` security (pytest) | `ST-API03-003-BE-04`, `ST-API03-003-BE-06` |
| Contract of the story | C-API03-01 | Reply and errors match the OpenAPI file | `TC-API03-003-C01` contract (pytest) | `ST-API03-001-BE-09` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API03-002-BE-02` Burst signals port | this epic, slice 6.0 (story US-API03-002) | Built first so the cards below can call it and the tests can run |
| Reuse BaseApiException (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse AppSettings (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse RejectionReplyPolicy (EPIC-API-01 stand-in; list owned by EPIC-API-05) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API03-003-BE-05` | all test cases of the story: TC-API03-003-C01, TC-API03-003-J01, TC-API03-003-J02, TC-API03-003-J03, TC-API03-003-P01, TC-API03-003-P02, TC-API03-003-P03, TC-API03-003-S01 | no production code yet: placeholders only |
| 2 | `ST-API03-003-BE-01` | `TC-API03-003-J01`, `TC-API03-003-P01` | LivePassCode |
| 3 | `ST-API03-003-BE-06` | `TC-API03-003-J02`, `TC-API03-003-P02`, `TC-API03-003-S01` | RejectionReplyPolicy.reply_for |
| 4 | `ST-API03-003-BE-02` | `TC-API03-003-J02`, `TC-API03-003-P02` | SpoofRejectedException.__init__ |
| 5 | `ST-API03-003-BE-03` | `TC-API03-003-J01`, `TC-API03-003-P01` | LivenessSettings |
| 6 | `ST-API03-003-BE-04` | `TC-API03-003-J01`, `TC-API03-003-P01`, `TC-API03-003-J02`, `TC-API03-003-P02`, `TC-API03-003-J03`, `TC-API03-003-P03`, `TC-API03-003-S01` | BurstDecisionPolicy.decide; BurstDecisionPolicy._rule_frozen; BurstDecisionPolicy._rule_ap |

## 5. The sub-tasks

### ST-API03-003-BE-01 Pass codes enum

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/enums/live_pass_code_enum.py` (New) |
| Classes and methods | LivePassCode (LIVE_MULTI_FRAME_VERIFIED, LIVE_CHALLENGE_FLOW_VERIFIED, LIVE_PASSIVE_VERIFIED) |
| What to do | Write `LivePassCode` with LIVE_MULTI_FRAME_VERIFIED, LIVE_CHALLENGE_FLOW_VERIFIED and LIVE_PASSIVE_VERIFIED. The reason-code list of EPIC-API-05 may replace the enum later (TBD-API03-04). |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API03-003-J01`, `TC-API03-003-P01` (AC-US-API03-003-01). An enum test: three members with these names. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-003-J01, TC-API03-003-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-003-BE-02 SpoofRejectedException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/liveness/errors/spoof_rejected_exception.py` (New) |
| Classes and methods | SpoofRejectedException.__init__ |
| What to do | Write `SpoofRejectedException.__init__`: one class for every spoof outcome. It carries the reason code, a message and a hint, and never a threshold or a model name; it extends the base exception of EPIC-SEC-01.<br>**Per DR-16:** one exception class carries a `RejectionCode`; no file per code. |
| Depends on | Reuse BaseApiException (EPIC-SEC-01); `ST-API03-003-BE-06` |
| Test first | `TC-API03-003-J02`, `TC-API03-003-P02` (AC-US-API03-003-02). Written in the files named by the test-pack card `ST-API03-003-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-003-J02, TC-API03-003-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-003-BE-03 LivenessSettings

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/config/liveness.py` (New) |
| Classes and methods | LivenessSettings (rule thresholds, challenge life 45 s, infrared contrast 14 and brightness 20 to 245, frames 2 to 5) |
| What to do | Write `LivenessSettings` in `config/liveness.py`: every threshold of the five rules (0.45, 0.58, 0.42, 0.88, 1.2, 0.85, 0.78, 0.0022, 0.08, 0.72, 0.14), the frame range 2 to 5, the challenge life 45 s, infrared contrast 14 and brightness 20 to 245. Values are read from configuration; no request field can change one (AC-SEC-PLT-29). |
| Depends on | Reuse AppSettings (EPIC-SEC-01) |
| Test first | `TC-API03-003-J01`, `TC-API03-003-P01` (AC-US-API03-003-01). A settings test: each value has its default and is read from configuration; nothing reads a request. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this method) |
| Done when | the cases TC-API03-003-J01, TC-API03-003-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-003-BE-04 Burst decision policy: five ordered rules

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/libs/liveness/policies/burst_decision_policy.py` (New) |
| Classes and methods | BurstDecisionPolicy.decide; BurstDecisionPolicy._rule_frozen; BurstDecisionPolicy._rule_appearance; BurstDecisionPolicy._rule_planar; BurstDecisionPolicy._rule_borderline; BurstDecisionPolicy._rule_glare |
| What to do | Write `BurstDecisionPolicy.decide` with one small method per rule (`_rule_frozen`, `_rule_appearance`, `_rule_planar`, `_rule_borderline`, `_rule_glare`). The first rule that fires decides; each outcome has one reason code. All values come from `LivenessSettings`. The refusal carries the code, a short message and a hint and no threshold or model name; the figures go to the log only.<br>Steps (from the LLD, plain words):<br>1. Rule 1, frozen or duplicated frames: largest pixel change inside the face below 0.45. [calls BurstDecisionPolicy._rule_frozen (STATIC_REPLAY_DETECTED)]<br>2. Rule 2, appearance: mean real score below 0.58, or any photo below 0.42, or fewer than half the photos real. [calls BurstDecisionPolicy._rule_appearance (SPOOF_DETECTED_MULTI_FRAME_PAD)]<br>3. Rule 3, flat rigid motion: rigidity at or above 0.88, face flow speed at or above 1.2 and mean score below 0.85. [calls BurstDecisionPolicy._rule_planar (PLANAR_MOTION_SPOOF_DETECTED)]<br>4. Rule 4, borderline: score 0.58 to 0.78, landmark movement below 0.0022 and glare above 0.08. [calls BurstDecisionPolicy._rule_borderline (BORDERLINE_LOW_MOTION_SPOOF)]<br>5. Rule 5, screen glare: mean score below 0.72 and glare above 0.14. [calls BurstDecisionPolicy._rule_glare (SCREEN_GLARE_SPOOF_SUSPECTED)]<br>6. None fired: live, with the pass code. Every value above is a setting read from `LivenessSettings` (POC default, calibrated on ABC pictures); a caller can never change one. [calls LivePassCode] |
| Depends on | `ST-API03-003-BE-01`; `ST-API03-003-BE-02`; `ST-API03-003-BE-03`; `ST-API03-002-BE-02` |
| Test first | `TC-API03-003-J01`, `TC-API03-003-P01`, `TC-API03-003-J02`, `TC-API03-003-P02`, `TC-API03-003-J03`, `TC-API03-003-P03`, `TC-API03-003-S01` (AC-US-API03-003-01, AC-US-API03-003-02, AC-US-API03-003-03, AC-US-API03-003-04). Written in the files named by the test-pack card `ST-API03-003-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2, table "Steps: BurstDecisionPolicy.decide: rules in order, first that fires decides (US-API03-003)" |
| OWASP | A02 · AC-SEC-API-03-17 · The refusal message and hint carry no threshold, model name or internal limit; detailed signals go to the log and to administrator-scope keys |
| Done when | the cases TC-API03-003-J01, TC-API03-003-P01, TC-API03-003-J02, TC-API03-003-P02, TC-API03-003-J03, TC-API03-003-P03, TC-API03-003-S01 pass; the security test S01 of AC-SEC-API-03-17 passes, and `@owasp A02 AC-SEC-API-03-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-003-BE-05 Unit tests of the decision rules

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/liveness/policies/test_burst_decision_policy.py` (New) |
| Classes and methods | TestBurstDecision.test_rules_in_order; TestBurstDecision.test_first_rule_wins; TestBurstDecision.test_pass_codes |
| What to do | Write `test_rules_in_order`, `test_first_rule_wins` and `test_pass_codes` first, with a table of figures for each rule and one case where two rules fire. |
| Depends on | `ST-API03-003-BE-04` |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API03-003-C01`, `TC-API03-003-J01`, `TC-API03-003-J02`, `TC-API03-003-J03`, `TC-API03-003-P01`, `TC-API03-003-P02`, `TC-API03-003-P03`, `TC-API03-003-S01`. Files: J cases in `backend/libs/liveness/policies/test_burst_decision_policy.py` (ST-API03-003-BE-05); P cases in `backend/tests/api/test_liveness.py` (file reserved by ST-API03-014-IN-01; the card that needs it first creates it); S cases in {blue}`backend/tests/security/test_liveness_controls.py` (Suggested file: the LLD reserves no security test file for this story){/blue}, saved under `test-results/security/`; C case in `backend/tests/api/test_liveness_contract.py` (ST-API03-001-BE-09). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API03-003-BE-06 Wire RejectionReplyPolicy into the spoof refusal

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | No new file (reuse). Built by: backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05). Wired in: SpoofRejectedException (code, message and hint; no threshold or model name). Action: reuse and wire |
| Classes and methods | RejectionReplyPolicy.reply_for |
| What to do | Reuse `RejectionReplyPolicy.reply_for` (backend/libs/common/policies/rejection_reply_policy.py (EPIC-API-01 stand-in; list owned by EPIC-API-05)). Do not rebuild it. Call it where the LLD says: SpoofRejectedException (code, message and hint; no threshold or model name). Write the test that proves the behaviour: The spoof reply is built from the code, a short message and a hint only, through the one reply policy. Build the spoof reply from the code, a short message and a hint only, through the one reply policy; no threshold, model name or internal limit appears. |
| Depends on | Reuse RejectionReplyPolicy (EPIC-API-01 stand-in; list owned by EPIC-API-05) |
| Test first | `TC-API03-003-J02`, `TC-API03-003-P02`, `TC-API03-003-S01` (AC-US-API03-003-02, AC-US-API03-003-04). Written in the files named by the test-pack card `ST-API03-003-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this method) |
| OWASP | A05 · AC-SEC-API-03-17 · The spoof reply is built from the code, a short message and a hint only, through the one reply policy |
| Done when | the cases TC-API03-003-J02, TC-API03-003-P02, TC-API03-003-S01 pass; the security test S01 of AC-SEC-API-03-17 passes, and `@owasp A05 AC-SEC-API-03-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API03-003-BE-01` | AC-US-API03-003-01 | TC-API03-003-J01, TC-API03-003-P01 | backend/libs/liveness/enums/live_pass_code_enum.py | LLD 6.0 |
| `ST-API03-003-BE-02` | AC-US-API03-003-02 | TC-API03-003-J02, TC-API03-003-P02 | backend/libs/liveness/errors/spoof_rejected_exception.py | LLD 6.0 |
| `ST-API03-003-BE-03` | AC-US-API03-003-01 | TC-API03-003-J01, TC-API03-003-P01 | backend/config/liveness.py | LLD 6.0 |
| `ST-API03-003-BE-04` | AC-US-API03-003-01, AC-US-API03-003-02, AC-US-API03-003-03, AC-US-API03-003-04 | TC-API03-003-J01, TC-API03-003-P01, TC-API03-003-J02, TC-API03-003-P02, TC-API03-003-J03, TC-API03-003-P03, TC-API03-003-S01 | backend/libs/liveness/policies/burst_decision_policy.py | LLD 6.2 |
| `ST-API03-003-BE-05` | AC-US-API03-003-01 | TC-API03-003-J01, TC-API03-003-P01 | backend/libs/liveness/policies/test_burst_decision_policy.py | LLD 6.2 |
| `ST-API03-003-BE-06` | AC-US-API03-003-02, AC-US-API03-003-04 | TC-API03-003-J02, TC-API03-003-P02, TC-API03-003-S01 | RejectionReplyPolicy.reply_for | LLD 6.2 |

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
| 1 | PLANAR_MOTION_SPOOF_DETECTED and BORDERLINE_LOW_MOTION_SPOOF are not in FR-017.4 (Appendix B item 1). | {blue}Add the two codes to FR-017.4 and Annex D D.5; the cards use them as the LLD does.{/blue} | - |
| 2 | All thresholds are POC defaults (Appendix B item 11). | {blue}Keep them as settings; calibrate on ABC pictures before go-live.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
