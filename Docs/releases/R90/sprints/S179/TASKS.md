# Tasks R90 / S179 - Privacy proofs as tests

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R90 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S178 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R89.
  - Completed: 2026-12-10 - baseline = R89 gate (backend 3819, Vitest 1337, Playwright 290, PostgreSQL 84)

- [x] Task 2: Proof: no photo is written to disk (source scan of every folder a photo passes through; watch on the temp and working folder during device calls) (P0)  [US-API07-005]
  - Tests first: `test_no_image_on_disk.py` (`TC-API07-005-S01`..`S03`)
  - Files: `tests/security/test_no_image_on_disk.py`
  - Acceptance: a new way of writing a file on the photo path fails the test.
  - Completed: 2026-12-10 - built

- [x] Task 3: Proof: what is stored (no image column; a face is numbers with its model version; hashes for keys and passwords; encrypted second-factor secret; deletion record without a name) (P0)  [US-API07-005, US-API07-007, US-API07-010]
  - Tests first: `test_stored_data_shape.py` (`TC-API07-005-S10`, `TC-API07-007-S10`, `TC-API07-010-S10`, `S11`, `TC-API07-003-S10`)
  - Files: `tests/security/test_stored_data_shape.py`
  - Acceptance: a new image-like column fails the test until it is looked at.
  - Completed: 2026-12-10 - built

- [x] Task 4: Proof: no described reply names a template, vector, image, password or key hash (P0)  [US-API07-008]
  - Tests first: `test_reply_has_no_template.py` (`TC-API07-008-S01`..`S03`)
  - Files: `tests/security/test_reply_has_no_template.py`
  - Acceptance: both APIs pass; the walk reads real fields.
  - Completed: 2026-12-10 - built

- [x] Task 5: Offboarding also deletes the photos held for an unfinished bulk upload (found while writing the proofs) (P0)  [US-API07-004]
  - Tests first: `test_erasure_on_postgres.py` (`TC-API07-004-P81`)
  - Files: `employee_erasure/database.py`, `contract.py`
  - Acceptance: no held photo is left for an offboarded tenant.
  - Completed: 2026-12-10 - built
