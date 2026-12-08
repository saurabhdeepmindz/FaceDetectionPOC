# PRD R49 / S97 - Employee list (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN02-001, US-TEN02-002, US-TEN02-003.

## 2. Goals
A tenant Administrator or Viewer lists, searches and filters the people of the tenant; the Administrator changes a person's name, group and custom details, and deactivates or reactivates a person. The enrolment tables already existed (device API); the console routes did not.

## 3. Decisions applied
- **The list never carries a template, image or vector.** The reply has no such field; it says only whether face data exists (`has_face_data`). The repository returns one fixed row type.
- Page size 50 by default, 200 at most; the cursor is opaque; sort by employee ID or name, ascending or descending, with the internal id as the tie-break so a page never repeats a person.
- Search text (up to 100 characters, no control characters) is matched, ignoring capitals, against the employee ID, the name and the group name. Typed `%`, `_` and back-slash are plain characters.
- A person is named in the path by the **internal id** (a UUID), not by the employee ID: the employee ID is unique only inside a group, so two groups may use the same one. The employee ID cannot be changed here (any such field is refused). (Q-010 asks how ABC writes IDs.)
- Edit: name 1 to 100 characters, group required, custom details up to 500 characters, no `<` or `>` or control characters; custom details are kept inside the person's existing details record under one key. Face data is not in the schema and is never touched.
- **Group rule** (US-TEN04-011 for this form): the new group must be an **active group of the tenant** (the sites table of R48). A person who is already in a group (even a deactivated one, or one that has no entry yet because it came from a terminal) can keep it.
- **Two administrators at once** (B-07): the page sends the `version` it was opened with; a save on a changed row is 409 with the hint `changed` and nothing is saved. The version is the row's change time; it is compared on the locked row.
- The same employee ID already in the new group is 409 with the hint `id_in_group`.
- Deactivate and reactivate are a PATCH with a `state` field (B-10); no reason is asked. The same state again is 409 (`invalid_transition`).
- The tenant comes from the session. A Viewer reads only; a platform person gets 403 on every route; another tenant's person and an unknown one give the same 404.
- Every change is audited with the tenant, the person's internal id and, for an edit, the names of the changed fields only (no name or detail is written to the audit).

## 4. Out of scope
- US-TEN02-004, 008 and 011: starting the permanent removal of a person's face data. The call, the deletion record and the retention rules belong to EPIC-API-07 (privacy); they come with that release.
- US-TEN02-010: recognition skipping a deactivated person is on the device side (EPIC-API-02); the state is written here and is read there.

## 5. Tests carried forward
All tests of S01 to S96: the closing counts of S96 and the R48 release gate.
