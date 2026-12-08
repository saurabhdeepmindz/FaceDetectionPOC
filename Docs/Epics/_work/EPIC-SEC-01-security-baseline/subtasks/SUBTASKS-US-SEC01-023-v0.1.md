# Sub-tasks US-SEC01-023 Configuration and delivery: secrets scan, dependency audit, lock files and component list - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-023 Configuration and delivery: secrets scan, dependency audit, lock files and component list (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (023-BE-01, 023-BE-02, 023-BE-03, 023-BE-04, 023-BE-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a QA lead I want the pipeline to find no secret in code, images, fixtures or logs, to stop the build on a critical or high finding with a fix, to lock versions with a schedule for updates, and to keep a list of all components for each release.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-023-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-023-01 | AC-SEC-PLT-08 (security) | Given the repository, build images, test fixtures and logs, when they are scanned, then no secret, key, token or password is found. | TC-SEC01-023-S01 | `TC-SEC01-023-S01`: `backend/scripts/test_gate_common.py` (ST-SEC01-023-BE-01) (case names to be fixed from the criterion at pass 2) | ST-SEC01-023-BE-01 |
| AC-SEC01-023-02 | AC-SEC-PLT-31 (security) | Given a build, when the dependency audit runs, then known critical and high findings that have a fix stop the build; findings without a fix are logged with a reason. | TC-SEC01-023-S02 | `TC-SEC01-023-S02`: `backend/scripts/test_gate_dependency_audit.py` (ST-SEC01-023-BE-02) (case names to be fixed from the criterion at pass 2) | ST-SEC01-023-BE-02 |
| AC-SEC01-023-03 | AC-SEC-PLT-32 (security) | {blue}Given the dependency files, when they are read, then versions are locked and updates are done on a schedule.{/blue} | TC-SEC01-023-S03 | `TC-SEC01-023-S03`: `backend/scripts/test_gate_lock_files.py` (ST-SEC01-023-BE-03) (case names to be fixed from the criterion at pass 2) | ST-SEC01-023-BE-03 |
| AC-SEC01-023-04 | AC-SEC-PLT-33 (security) | {blue}Given a release, when asked, then the list of all components, direct and indirect, with versions is available for that exact release.{/blue} | TC-SEC01-023-S04 | `TC-SEC01-023-S04`: `backend/scripts/test_gate_sbom.py` (ST-SEC01-023-BE-04) (case names to be fixed from the criterion at pass 2) | ST-SEC01-023-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-023-BE-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-023-BE-05: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-023-BE-05 | see pack card (all cases of the story, as placeholders) | `Jenkinsfile` |
| 2 | ST-SEC01-023-BE-01 | TC-SEC01-023-S01; unit file `test_gate_common.py` | GateResult, SecretsScanGate |
| 3 | ST-SEC01-023-BE-02 | TC-SEC01-023-S02; unit file `test_gate_dependency_audit.py` | DependencyAuditGate |
| 4 | ST-SEC01-023-BE-03 | TC-SEC01-023-S03; unit file `test_gate_lock_files.py` | LockFileGate |
| 5 | ST-SEC01-023-BE-04 | TC-SEC01-023-S04; unit file `test_gate_sbom.py` | SbomGate |
| 6 | ST-SEC01-023-BE-05 | supporting test only | (pipeline file) |

## 5. The sub-tasks

### ST-SEC01-023-BE-01 - GateResult, SecretsScanGate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/scripts/gate_common.py` - New<br>`backend/scripts/gate_secrets_scan.py` - New<br>`.gitleaks.toml` - New<br>`backend/scripts/test_gate_common.py` - New (unit test beside the class) |
| Classes and methods | **GateResult**, **SecretsScanGate**: `GateResult.ok/fail`; `run(paths)` runs the secrets scan on the repository, built images, fixtures and logs |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_common.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_common.py`; Create `backend/scripts/gate_secrets_scan.py`; Create `.gitleaks.toml`.<br>3. Build what the LLD names: GateResult, SecretsScanGate: `GateResult.ok/fail`; `run(paths)` runs the secrets scan on the repository, built images, fixtures and logs.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_gate_common.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).<br>`TC-SEC01-023-S01` (AC-SEC-PLT-08) in `backend/scripts/test_gate_common.py` (card ST-SEC01-023-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| OWASP | A02 · AC-SEC-PLT-08 · No secret in repository, images, fixtures or logs (SecretsScanGate.run) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-08` passes, and `@owasp A02 AC-SEC-PLT-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-023-BE-02 - DependencyAuditGate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/gate_dependency_audit.py` - New<br>`backend/scripts/test_gate_dependency_audit.py` - New (unit test beside the class) |
| Classes and methods | **DependencyAuditGate**: `run()` pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_dependency_audit.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_dependency_audit.py`.<br>3. Build what the LLD names: DependencyAuditGate: `run()` pip-audit and npm audit; critical or high with a fix stops the build; without a fix it is logged with a reason.<br>4. Steps of `DependencyAuditGate.run` (LLD 6.5): 1. Run `pip-audit` and `npm audit`; **a critical or high finding with a fix stops the build; one without a fix is written to the report with its reason**<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-023-BE-01 (GateResult) |
| Test first | Unit test beside the class: `backend/scripts/test_gate_dependency_audit.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).<br>`TC-SEC01-023-S02` (AC-SEC-PLT-31) in `backend/scripts/test_gate_dependency_audit.py` (card ST-SEC01-023-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`DependencyAuditGate.run`) |
| OWASP | A06 · AC-SEC-PLT-31 · Dependency audit: critical and high with a fix stop the build (DependencyAuditGate.run) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-31` passes, and `@owasp A06 AC-SEC-PLT-31` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-023-BE-03 - LockFileGate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/gate_lock_files.py` - New<br>`renovate.json` - New<br>`backend/scripts/test_gate_lock_files.py` - New (unit test beside the class) |
| Classes and methods | **LockFileGate**: `run()` lock files exist and are in step with the dependency files; update schedule file present |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_lock_files.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_lock_files.py`; Create `renovate.json`.<br>3. Build what the LLD names: LockFileGate: `run()` lock files exist and are in step with the dependency files; update schedule file present.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_gate_lock_files.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).<br>`TC-SEC01-023-S03` (AC-SEC-PLT-32) in `backend/scripts/test_gate_lock_files.py` (card ST-SEC01-023-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| OWASP | {blue}A06 · AC-SEC-PLT-32 · Locked versions and a scheduled update (LockFileGate.run){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-32` passes, and `@owasp A06 AC-SEC-PLT-32` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-023-BE-04 - SbomGate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/gate_sbom.py` - New<br>`backend/scripts/test_gate_sbom.py` - New (unit test beside the class) |
| Classes and methods | **SbomGate**: `run(release)` writes the component list (direct and indirect, with versions) to `build/sbom/<release>/` |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_sbom.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_sbom.py`.<br>3. Build what the LLD names: SbomGate: `run(release)` writes the component list (direct and indirect, with versions) to `build/sbom/<release>/`.<br>4. Steps of `SbomGate.run` (LLD 6.5): 1. Write `bom.json` for back end and console under `build/sbom/<release>/`<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_gate_sbom.py` (supporting, no TC id; carries US-SEC01-023 and the criterion).<br>`TC-SEC01-023-S04` (AC-SEC-PLT-33) in `backend/scripts/test_gate_sbom.py` (card ST-SEC01-023-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`SbomGate.run`) |
| OWASP | {blue}A06 · AC-SEC-PLT-33 · Component list per release (SbomGate.run){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S04` of `AC-SEC-PLT-33` passes, and `@owasp A06 AC-SEC-PLT-33` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-023-BE-05 - (pipeline file)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `Jenkinsfile` - New |
| Classes and methods | (pipeline file): stages: structure, static rules, secrets, audit, lock files, install with hashes, tests, security suite, SBOM, log scan, image scan, image build |
| What to do | 1. Create `Jenkinsfile`.<br>2. Build what the LLD names: (pipeline file): stages: structure, static rules, secrets, audit, lock files, install with hashes, tests, security suite, SBOM, log scan, image scan, image build. |
| Depends on | none inside this epic; skeleton files only |
| Test first | This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-023-S01, TC-SEC01-023-S02, TC-SEC01-023-S03, TC-SEC01-023-S04. They run through the suite this card builds; it is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-023-BE-01 | AC-SEC01-023-01 | TC-SEC01-023-S01 | `backend/scripts/gate_common.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-023-BE-02 | AC-SEC01-023-02 | TC-SEC01-023-S02 | `backend/scripts/gate_dependency_audit.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-023-BE-03 | AC-SEC01-023-03 | TC-SEC01-023-S03 | `backend/scripts/gate_lock_files.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-023-BE-04 | AC-SEC01-023-04 | TC-SEC01-023-S04 | `backend/scripts/gate_sbom.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-023-BE-05 | - | - | `Jenkinsfile` | EPIC-SEC-01 LLD 6.5 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | No open point for this story beyond the LLD. | - | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
