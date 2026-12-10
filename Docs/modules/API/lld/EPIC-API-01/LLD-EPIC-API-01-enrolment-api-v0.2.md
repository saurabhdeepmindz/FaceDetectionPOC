# LLD EPIC-API-01 Enrolment (v0.2 - change list)

FaceDetectAPI (FDAPI) - Phase 1. Colour rule: black is stated or agreed; blue is Suggested, to confirm. Paths are relative to `source-code/backend/`. Version 0.2 is a change list over v0.1 (read v0.1 first); the code headers `@lld-synced v0.2` point here.

## 1. What changes and why
Change request CR-FDAPI-0001, story **US-API01-016** (release R105, sprints S209 and S210): the enrolment refuses a face that already belongs to a different active employee of the same tenant. All other enrolment rules of v0.1 are unchanged.

## 2. Reuse and change register
| Item | Action | File |
|---|---|---|
| `DuplicateFaceService` | new: asks the search for the nearest other face; compares with the threshold; raises the refusal | `libs/recognition/services/duplicate_face_service.py` |
| `VectorSearchRepository.nearest_other` | new method on the contract and the database class: closest current template of another active employee of the tenant, all groups, the same employee in the same group excluded; uses the index; the tenant comes from the scope | `libs/recognition/repositories/vector_search/{contract,database}.py` (`OTHER_SQL`) |
| `RecognitionSettings.duplicate_check_enabled`, `duplicate_threshold` | new; default on, 0.52; the threshold may not be below the match threshold | `config/recognition.py` |
| `RejectionCode.DUPLICATE_FACE_DETECTED` | existing reason code, now raised by the guard (hint: contact the administrator) | `libs/common/enums/rejection_code_enum.py`, `libs/common/policies/rejection_reply_policy.py` |
| `EnrollmentPipelineService` | call the guard after the quality and live checks and before the template is stored | `libs/pipeline/services/enrollment_pipeline_service.py` |
| Reason-code list | regenerated | `Docs/integration/REASON-CODES.md` |

## 3. Behaviour
1. Skipped when the guard is off, or in stand-in mode (stand-in faces would give false duplicates).
2. A new photo of the same employee (same group and external id) is never a duplicate of the old one.
3. The reply never names the other employee or group; the audit row holds only the reason code.
4. No per-request override: a caller cannot switch the guard off.

## 4. Test cases
`TC-API01-016-P01` to `P09` (service, wiring, search on real PostgreSQL: `P08`, `P09`) and `S01` to `S07` (tenant isolation, no name in the reply, inactive employees and old templates never returned). Files: `libs/recognition/services/test_duplicate_face_service.py`, `tests/postgres/test_duplicate_face_on_postgres.py`.

## 5. Open points (owner)
On or off by default; per tenant or platform-wide; threshold 0.52 to be tuned on ABC's pictures (action A5).
