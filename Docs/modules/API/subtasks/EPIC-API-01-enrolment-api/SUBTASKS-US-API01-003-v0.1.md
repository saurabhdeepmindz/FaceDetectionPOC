# Sub-tasks US-API01-003: Integrator developer is stopped from enrolling a photo of a photo or a phone screen

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want a spoofed photo (print or phone screen) to be refused at enrolment, and a replayed challenge to be refused, so that no one can be enrolled with someone else's picture.*

| Item | Value |
|---|---|
| Story | US-API01-003 Integrator developer is stopped from enrolling a photo of a photo or a phone screen (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 6 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06) |
| Test-pack card | ST-API01-003-BE-06 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-003-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-003-01 | AC-API-01-04 | Given the call is sent with a challenge_id, when the challenge is unknown, expired (older than 45 seconds) or already used, then the call is refused with INVALID_OR_REPLAYED_CHALLENGE and nothing is stored. | TC-API01-003-J01 (unit, `backend/libs/pipeline/policies/test_enrol_requirement_policy.py`); TC-API01-003-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-003-BE-01, ST-API01-003-BE-05, ST-API01-003-BE-06 |
| AC-US-API01-003-02 | AC-API-01-07 | Given a photo of a photo or of a phone screen, when it is enrolled, then it is refused with SPOOF_DETECTED_PASSIVE_PAD (single photo), SPOOF_DETECTED_MULTI_FRAME_PAD, STATIC_REPLAY_DETECTED or SCREEN_GLARE_SPOOF_SUSPECTED (burst), or IR_NO_LIVE_FACE or IR_FLAT_SURFACE_SPOOF (infrared), and no template is computed or stored. | TC-API01-003-J02 (unit, `backend/libs/pipeline/policies/test_enrol_requirement_policy.py`); TC-API01-003-P02 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-003-BE-05, ST-API01-003-BE-01, ST-API01-003-BE-03, ST-API01-003-BE-06 |
| {blue}AC-US-API01-003-03{/blue} | {blue}AC-SEC-API-01-14{/blue} | {blue}Given a caller who sets require_liveness to false, sends fewer photos than the tenant policy needs, or adds any field that would loosen a check, when the call is made, then the photo and live-person refusals that the tenant policy requires still apply; a caller can only make the checks stricter.{/blue} | TC-API01-003-S01 (security test, `backend/tests/security/`) | ST-API01-003-BE-05, ST-API01-003-BE-06 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-003-BE-06 | all cases of the story as placeholders: TC-API01-003-J01/TC-API01-003-P01, TC-API01-003-J02/TC-API01-003-P02, TC-API01-003-S01 | tests of backend/libs/pipeline/policies/test_enrol_requirement_policy.py |
| 2 | ST-API01-003-BE-01 | TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02 | backend/libs/pipeline/ports/live_person_port.py |
| 3 | ST-API01-003-BE-02 | cases of the test-pack card stay green | backend/libs/pipeline/ports/live_person_fakes.py |
| 4 | ST-API01-003-BE-03 | TC-API01-003-J02, TC-API01-003-P02 | backend/libs/pipeline/ports/policy_reader_port.py |
| 5 | ST-API01-003-BE-04 | cases of the test-pack card stay green | backend/libs/pipeline/ports/policy_fakes.py |
| 6 | ST-API01-003-BE-05 | TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02, TC-API01-003-S01 | backend/libs/pipeline/policies/enrol_requirement_policy.py |

## 5. The sub-tasks

### ST-API01-003-BE-01 LivePersonPort.consume_challenge

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/live_person_port.py` (New) |
| Classes and methods | LivePersonPort.consume_challenge; LivePersonPort.check |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>Steps (from LLD 6.2, CaptureStageService.run (US-API01-002 and 003)):<br>1. If a challenge_id was sent, consume it once; unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE and nothing else runs (LivePersonPort.consume_challenge)<br>2. Run the live-person check for the tier. A failed infrared check overrides a pass. A spoof returns its code and stops (LivePersonPort.check) |
| Depends on | None (no other card needed) |
| Test first | TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02 (written first in ST-API01-003-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: CaptureStageService.run (US-API01-002 and 003)" |
| Prevention checks | Date rule: challenge expiry compared with the shared clock helper; test with the clock at 23:00 local time. |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-003-BE-02 FakeLivePerson.check

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/live_person_fakes.py` (New) |
| Classes and methods | FakeLivePerson.check; FakeLivePerson.consume_challenge |
| What to do | Write the stand-in. It is bound only when `PIPELINE_STAND_INS=true` (development and test; the production profile refuses to start with it) and marks the reply data `stand_in: true` where the LLD says so.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-003-BE-06 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-003-BE-03 PolicyReaderPort.read

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/policy_reader_port.py` (New) |
| Classes and methods | PolicyReaderPort.read; TenantCheckPolicy (threshold, min_threshold, presence_check_on, liveness_check_on, min_photos, standalone_liveness_on, infrared_on, weaker_tier_allowed, candidates_to_device) |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>Steps (from LLD 6.2, EnrolRequirementPolicy.effective (AC-SEC-API-01-14, blue)):<br>1. Read the tenant policy: live-person on or off and the minimum number of photos (PolicyReaderPort.read) |
| Depends on | None (no other card needed) |
| Test first | TC-API01-003-J02, TC-API01-003-P02 (written first in ST-API01-003-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: EnrolRequirementPolicy.effective (AC-SEC-API-01-14, blue)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-003-BE-04 DefaultPolicyReader.read

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/pipeline/ports/policy_fakes.py` (New) |
| Classes and methods | DefaultPolicyReader.read |
| What to do | Write the stand-in. It is bound only when `PIPELINE_STAND_INS=true` (development and test; the production profile refuses to start with it) and marks the reply data `stand_in: true` where the LLD says so.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-003-BE-06 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-003-BE-05 EnrolRequirementPolicy.effective

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/policies/enrol_requirement_policy.py` (New) |
| Classes and methods | EnrolRequirementPolicy.effective |
| What to do | Write the policy class as a small pure function with no database or network call.<br>Steps (from LLD 6.2, EnrolRequirementPolicy.effective (AC-SEC-API-01-14, blue)):<br>1. Read the tenant policy: live-person on or off and the minimum number of photos (PolicyReaderPort.read)<br>2. Take the caller's require_liveness. The result is on when the tenant says on, or when the caller says on (EnrolRequirementPolicy.effective)<br>3. A caller that sends fewer photos than the tenant minimum is refused with 400 naming frames; nothing loosens a check (EnrolRequirementPolicy.effective)<br>Controls built here: {blue}The server decides the liveness requirement; the caller's flag can only make checks stricter{/blue} / {blue}A caller cannot switch a check off or send fewer photos than the tenant policy needs{/blue} |
| Depends on | ST-API01-003-BE-03 |
| Test first | TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02, TC-API01-003-S01 (written first in ST-API01-003-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: EnrolRequirementPolicy.effective (AC-SEC-API-01-14, blue)" |
| OWASP | A01, A04 · AC-SEC-API-01-14 · {blue}The server decides the liveness requirement; the caller's flag can only make checks stricter{/blue} / {blue}A caller cannot switch a check off or send fewer photos than the tenant policy needs{/blue} |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-01-14` passes, and `@owasp A01, A04 AC-SEC-API-01-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-003-BE-06 TestEnrolRequirement.test_caller_cannot_loosen

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/policies/test_enrol_requirement_policy.py` (New) |
| Classes and methods | TestEnrolRequirement.test_caller_cannot_loosen; TestEnrolRequirement.test_caller_can_tighten |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-003-J01/TC-API01-003-P01, TC-API01-003-J02/TC-API01-003-P02, TC-API01-003-S01; named tests: TestEnrolRequirement.test_caller_cannot_loosen; TestEnrolRequirement.test_caller_can_tighten |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-003-BE-01 | AC-US-API01-003-01, AC-US-API01-003-02 | TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02 | backend/libs/pipeline/ports/live_person_port.py | 6.0 |
| ST-API01-003-BE-02 | supporting | covered by ST-API01-003-BE-06 | backend/libs/pipeline/ports/live_person_fakes.py | 6.0 |
| ST-API01-003-BE-03 | AC-US-API01-003-02 | TC-API01-003-J02, TC-API01-003-P02 | backend/libs/pipeline/ports/policy_reader_port.py | 6.0 |
| ST-API01-003-BE-04 | supporting | covered by ST-API01-003-BE-06 | backend/libs/pipeline/ports/policy_fakes.py | 6.0 |
| ST-API01-003-BE-05 | AC-US-API01-003-01, AC-US-API01-003-02, AC-US-API01-003-03 | TC-API01-003-J01, TC-API01-003-P01, TC-API01-003-J02, TC-API01-003-P02, TC-API01-003-S01 | backend/libs/pipeline/policies/enrol_requirement_policy.py | 6.2 |
| ST-API01-003-BE-06 | supporting | covered by ST-API01-003-BE-06 | backend/libs/pipeline/policies/test_enrol_requirement_policy.py | 6.2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-API01-01 (EPIC-API-03 live-person and EPIC-API-04 presence gate ports) | {blue}Stand-in `FakeLivePerson`, `FakePresenceGate`; tenant policy by `DefaultPolicyReader` behind `LivePersonPort`, `PresenceGatePort` in `libs/pipeline/ports` until: Those epics reach their LLD or build{/blue} | |
| 2 | LLD open point 3: require_liveness and other caller fields. Annex D lets the caller send require_liveness; FR-011.2 says spoofed photos are blocked. | {blue}The tenant policy decides; a caller may only make checks stricter. See AC-SEC-API-01-14 (blue).{/blue} | |
| 3 | LLD open point 5: Challenge at enrolment. Annex D and HLD 5.5 have POST /v1/sessions/challenge and a challenge_id on enrolment, but FR-031.1 does not list that endpoint and no requirement says whether the challenge is required. | {blue}Add a requirement for the challenge; decide required or optional per tier. See EPIC-API-03.{/blue} | |
| 4 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
