# Sub-tasks US-TEN10-006 Evaluation run is stored as counts only by the evaluation command

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-006. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-006 Evaluation run is stored as counts only by the evaluation command (INT) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S6 (6.6); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 11 cards (ST-TEN10-006-IN-01 to ST-TEN10-006-IN-11) |
| Contracts | none owned; uses none |
| Test cases | 7 (3 security) |
| Test-pack card | ST-TEN10-006-IN-11 |
| Register overrides on cards | 0 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-006.1 | AC-TEN-17-06 | Given a run on ABC's labelled pictures, when the run is stored, then FAR and FRR are stored at the chosen match threshold together with the curve points. | TC-TEN10-006-P01, TC-TEN10-006-E01 | ST-TEN10-006-IN-01, ST-TEN10-006-IN-06, ST-TEN10-006-IN-07, ST-TEN10-006-IN-11 |
| TEN10-006.2 | AC-TEN-17-07 | Given a run that includes spoof attempts, when the run is stored, then APCER on the burst check and BPCER are stored with the curve points. | TC-TEN10-006-P02, TC-TEN10-006-E02 | ST-TEN10-006-IN-01, ST-TEN10-006-IN-07, ST-TEN10-006-IN-08, ST-TEN10-006-IN-11 |
| TEN10-006.3 | AC-SEC-TEN-17-11 | {blue}Given an evaluation run is finished, when the run is stored, then no test picture and no template made from it stays in the tenant's data; only the run, its results and its points are stored (rollback test: a failure part way leaves no partial run).{/blue} | TC-TEN10-006-S01 | ST-TEN10-006-IN-01, ST-TEN10-006-IN-11 |
| TEN10-006.4 | AC-SEC-TEN-17-12 | {blue}Given a stored evaluation result, when anyone tries to change it through the console or the API, then it is refused; results are written only by the evaluation command, and a change made behind the application is detected.{/blue} | TC-TEN10-006-S02 | ST-TEN10-006-IN-08, ST-TEN10-006-IN-11 |
| TEN10-006.5 | AC-SEC-TEN-17-13 | {blue}Given an evaluation run, when it starts, then an audit entry records who started it, when, the data set and the model versions.{/blue} | TC-TEN10-006-S03 | ST-TEN10-006-IN-01, ST-TEN10-006-IN-11 |

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Reuse AuditService (EPIC-SEC-01) | platform class named in the LLD (8.1); method names assumed until the platform LLD lands | test principal or fake |
| Port `LabelledDatasetPort` (`read_trials()`, `describe()`) | ABC pictures (Annex E.3, E.10) | `SyntheticLabelledDataset` (trigger: ABC names who supplies the pictures and when (Q-005)) |
| Port `TrialRunnerPort` (`run_trial(sample)`) | `libs/pipeline` | `FakeTrialRunner` (trigger: Pipeline built (EPIC-API-02)) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-006-IN-09 | supporting cases | the test file `backend/libs/telemetry/services/test_evaluation_scoring_service.py` itself (red) |
| 2 | ST-TEN10-006-IN-10 | supporting cases | the test file `backend/libs/telemetry/services/test_evaluation_recorder_service.py` itself (red) |
| 3 | ST-TEN10-006-IN-11 | TC-TEN10-006-P01, TC-TEN10-006-P02, TC-TEN10-006-S01, TC-TEN10-006-S02, TC-TEN10-006-S03 | the test file `backend/tests/accuracy/test_evaluate_command_accuracy.py` itself (red) |
| 4 | ST-TEN10-006-IN-04 | smoke case | `backend/libs/telemetry/ports/trial_runner_port.py`: TrialRunnerPort: run_trial(sample) -> score, decision |
| 5 | ST-TEN10-006-IN-05 | smoke case | `backend/libs/telemetry/ports/labelled_dataset_port.py`: LabelledDatasetPort: read_trials(), describe() (TBD-Future: ABC's ... |
| 6 | ST-TEN10-006-IN-03 | smoke case | `backend/apps/control_panel/utils/pipeline_trial_runner_util.py`: PipelineTrialRunner: run_trial(sample) (adapter over libs.pipeline) |
| 7 | ST-TEN10-006-IN-06 | TC-TEN10-006-P01, TC-TEN10-006-E01 | `backend/libs/telemetry/services/folder_labelled_dataset_service.py`: FolderLabelledDatasetService: read_trials, describe (folder of ... |
| 8 | ST-TEN10-006-IN-07 | TC-TEN10-006-P01, TC-TEN10-006-E01, TC-TEN10-006-P02, TC-TEN10-006-E02 | `backend/libs/telemetry/services/evaluation_scoring_service.py`: EvaluationScoringService: score(trials, threshold), ... |
| 9 | ST-TEN10-006-IN-08 | TC-TEN10-006-P02, TC-TEN10-006-E02, TC-TEN10-006-S02 | `backend/libs/telemetry/services/evaluation_recorder_service.py`: EvaluationRecorderService: store_run(run, results, points) (one ... |
| 10 | ST-TEN10-006-IN-01 | TC-TEN10-006-P01, TC-TEN10-006-E01, TC-TEN10-006-P02, TC-TEN10-006-E02, TC-TEN10-006-S01, TC-TEN10-006-S03 | `backend/apps/control_panel/commands/evaluate_command.py`: EvaluateCommand: run(dataset, model_versions), _score, _store, ... |
| 11 | ST-TEN10-006-IN-02 | smoke case | `backend/apps/control_panel/main.py`: register the evaluate command |

## 5. The sub-tasks

### ST-TEN10-006-IN-01 EvaluateCommand: run, _score, _store, _cleanup

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/control_panel/commands/evaluate_command.py` (New; `commands/` has only .gitkeep) |
| Classes and methods | `EvaluateCommand`: `run(dataset, model_versions)`, `_score`, `_store`, `_cleanup` [security] |
| What to do | 1. Create `backend/apps/control_panel/commands/evaluate_command.py`.<br>2. Add the command `EvaluateCommand`, `run`, `_score`, `_store`, `_cleanup`. It is run by the team, not by a console user; every step is audited as the steps say.<br>3. LLD S6, EvaluateCommand.run, step 1: Read the data set and the model versions; write the start audit entry (who started it, when, data set, model versions).<br>4. LLD S6, EvaluateCommand.run, step 2: Run every labelled trial through the pipeline.<br>5. LLD S6, EvaluateCommand.run, step 3: Count wrong acceptances, wrong rejections, accepted attacks and refused live people at the chosen threshold; sweep thresholds and live-person scores for the two curves.<br>6. LLD S6, EvaluateCommand.run, step 4: Open a transaction; insert the run, the results and the points with their digest; commit or roll back (no partial run).<br>7. LLD S6, EvaluateCommand.run, step 5: Delete the pictures and templates of the run; only counts, rates and points stay.<br>8. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>9. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-006-IN-05 (`LabelledDatasetPort.describe`); Reuse AuditService (EPIC-SEC-01); ST-TEN10-006-IN-04 (`TrialRunnerPort.run_trial`); ST-TEN10-006-IN-03 (`PipelineTrialRunner.run_trial`); ST-TEN10-006-IN-07 (`EvaluationScoringService.score`); ST-TEN10-006-IN-07 (`EvaluationScoringService.curve_points`); ST-TEN10-006-IN-08 (`EvaluationRecorderService.store_run`); ST-TEN10-006-IN-11 (tests written first) |
| Test first | From the test pack ST-TEN10-006-IN-11: TC-TEN10-006-P01, TC-TEN10-006-E01, TC-TEN10-006-P02, TC-TEN10-006-E02, TC-TEN10-006-S01, TC-TEN10-006-S03. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `EvaluateCommand.run`` |
| OWASP | A02 · AC-SEC-TEN-17-11 · No test picture and no template made from it stays in the tenant's data after a run; A09 · AC-SEC-TEN-17-13 · The start of an evaluation run is audited: who, when, data set, model versions |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-006-S01` of AC-SEC-TEN-17-11, `TC-TEN10-006-S03` of AC-SEC-TEN-17-13 pass, and `@owasp A02, A09 AC-SEC-TEN-17-11, AC-SEC-TEN-17-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests TC-TEN10-006-S01. |

### ST-TEN10-006-IN-02 register the evaluate command

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/main.py` (Extend (exists, skeleton). Skeleton `create_app` raises NotImplementedError) |
| Classes and methods | register the `evaluate` command |
| What to do | 1. Extend `backend/apps/control_panel/main.py`.<br>2. Extend `create_app`: add the include or register lines the LLD names. Order matters where paths overlap.<br>3. The LLD gives no separate steps for this file: build what the file row says (register the `evaluate` command).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-006-IN-11 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-006-IN-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN10-006-IN-02 |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-03 PipelineTrialRunner: run_trial

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/utils/pipeline_trial_runner_util.py` (New; `libs.pipeline` has only its door today) |
| Classes and methods | `PipelineTrialRunner`: `run_trial(sample)` (adapter over `libs.pipeline`) |
| What to do | 1. Create `backend/apps/control_panel/utils/pipeline_trial_runner_util.py`.<br>2. Add the helper `PipelineTrialRunner`, `run_trial`, `libs.pipeline`: small, one purpose, no business rule.<br>3. LLD S6, EvaluateCommand.run, step 2: Run every labelled trial through the pipeline.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-006-IN-04 (`TrialRunnerPort.run_trial`); ST-TEN10-006-IN-11 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-006-IN-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `EvaluateCommand.run`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-04 TrialRunnerPort: run_trial -> score, decision

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/trial_runner_port.py` (New) |
| Classes and methods | `TrialRunnerPort`: `run_trial(sample) -> score, decision` |
| What to do | 1. Create `backend/libs/telemetry/ports/trial_runner_port.py`.<br>2. Add the port `TrialRunnerPort`, `run_trial` (Protocol) so the real service can be swapped in later without touching the callers.<br>3. LLD S6, EvaluateCommand.run, step 2: Run every labelled trial through the pipeline.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | port `TrialRunnerPort` (stand-in in LLD 8.2); ST-TEN10-006-IN-11 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-006-IN-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `EvaluateCommand.run`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-05 LabelledDatasetPort: read_trials, describe

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/telemetry/ports/labelled_dataset_port.py` (New) |
| Classes and methods | `LabelledDatasetPort`: `read_trials()`, `describe()` (TBD-Future: ABC's pictures) |
| What to do | 1. Create `backend/libs/telemetry/ports/labelled_dataset_port.py`.<br>2. Add the port `LabelledDatasetPort`, `read_trials`, `describe` (Protocol) so the real service can be swapped in later without touching the callers.<br>3. LLD S6, EvaluateCommand.run, step 1: Read the data set and the model versions; write the start audit entry (who started it, when, data set, model versions).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | port `LabelledDatasetPort` (stand-in in LLD 8.2); Reuse AuditService (EPIC-SEC-01); ST-TEN10-006-IN-11 (tests written first) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-006-IN-11; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `EvaluateCommand.run`` |
| Done when | the smoke case passes and the file stays within the limits; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-06 FolderLabelledDatasetService: read_trials, describe

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/folder_labelled_dataset_service.py` (New) |
| Classes and methods | `FolderLabelledDatasetService`: `read_trials`, `describe` (folder of labelled pictures under a test agreement) |
| What to do | 1. Create `backend/libs/telemetry/services/folder_labelled_dataset_service.py`.<br>2. Add the service `FolderLabelledDatasetService`, `read_trials`, `describe`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S6, EvaluateCommand.run, step 1: Read the data set and the model versions; write the start audit entry (who started it, when, data set, model versions).<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-006-IN-05 (`LabelledDatasetPort.describe`); Reuse AuditService (EPIC-SEC-01); ST-TEN10-006-IN-11 (tests written first) |
| Test first | From the test pack ST-TEN10-006-IN-11: TC-TEN10-006-P01, TC-TEN10-006-E01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `EvaluateCommand.run`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-07 EvaluationScoringService: score, curve_points

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/evaluation_scoring_service.py` (New) |
| Classes and methods | `EvaluationScoringService`: `score(trials, threshold)`, `curve_points(trials)` (pure functions) |
| What to do | 1. Create `backend/libs/telemetry/services/evaluation_scoring_service.py`.<br>2. Add the service `EvaluationScoringService`, `score`, `curve_points`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S6, EvaluateCommand.run, step 3: Count wrong acceptances, wrong rejections, accepted attacks and refused live people at the chosen threshold; sweep thresholds and live-person scores for the two curves.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-006-IN-11 (tests written first) |
| Test first | From the test pack ST-TEN10-006-IN-11: TC-TEN10-006-P01, TC-TEN10-006-E01, TC-TEN10-006-P02, TC-TEN10-006-E02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `EvaluateCommand.run`` |
| Done when | the tests named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-08 EvaluationRecorderService: store_run

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/evaluation_recorder_service.py` (New) |
| Classes and methods | `EvaluationRecorderService`: `store_run(run, results, points)` (one transaction, insert only, writes the digest) [security] |
| What to do | 1. Create `backend/libs/telemetry/services/evaluation_recorder_service.py`.<br>2. Add the service `EvaluationRecorderService`, `store_run`. Follow the numbered steps below; no class passes 250 lines and no method 30.<br>3. LLD S6, EvaluateCommand.run, step 4: Open a transaction; insert the run, the results and the points with their digest; commit or roll back (no partial run).<br>4. This card builds a control (marked [security] in the LLD): see the OWASP row.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-006-IN-11 (tests written first) |
| Test first | From the test pack ST-TEN10-006-IN-11: TC-TEN10-006-P02, TC-TEN10-006-E02, TC-TEN10-006-S02. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), table `Steps: `EvaluateCommand.run`` |
| OWASP | A08 · AC-SEC-TEN-17-12 · Stored evaluation results cannot be changed through the console or the API; a change made behind the application is detected by a digest |
| Done when | the tests named in Test first pass; the security test(s) `TC-TEN10-006-S02` of AC-SEC-TEN-17-12 pass, and `@owasp A08 AC-SEC-TEN-17-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Rollback test: the second write is made to fail and the first is shown undone; tests TC-TEN10-006-S01. |

### ST-TEN10-006-IN-09 test_evaluation_scoring_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/test_evaluation_scoring_service.py` (New) |
| Classes and methods | `TestEvaluationScoringService` (J: FAR, FRR, APCER, BPCER at the threshold; curves) |
| What to do | 1. Create `backend/libs/telemetry/services/test_evaluation_scoring_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: FAR, FRR, APCER, BPCER at the threshold; curves.<br>3. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: supporting cases without their own test id (they carry the story and criterion). Pack card: ST-TEN10-006-IN-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN10-006-IN-09 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-10 test_evaluation_recorder_service.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/telemetry/services/test_evaluation_recorder_service.py` (New) |
| Classes and methods | `TestEvaluationRecorderService` (J: rollback leaves no partial run; digest written) |
| What to do | 1. Create `backend/libs/telemetry/services/test_evaluation_recorder_service.py` (New) before any code card is started.<br>2. Write these cases, red first: J: rollback leaves no partial run; digest written.<br>3. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: supporting cases without their own test id (they carry the story and criterion). Pack card: ST-TEN10-006-IN-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN10-006-IN-10 |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-006-IN-11 test_evaluate_command_accuracy.py

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/accuracy/test_evaluate_command_accuracy.py` (New; `tests/accuracy/` has only .gitkeep) |
| Classes and methods | `TestEvaluateCommandAccuracy` (P, E, S: synthetic labelled set through the command, nothing but counts stored, start audit entry) |
| What to do | 1. Create `backend/tests/accuracy/test_evaluate_command_accuracy.py` (New) before any code card is started.<br>2. Write these cases, red first: P, E, S: synthetic labelled set through the command, nothing but counts stored, start audit entry.<br>3. Name each case with its id: TC-TEN10-006-P01, TC-TEN10-006-P02, TC-TEN10-006-S01, TC-TEN10-006-S02, TC-TEN10-006-S03.<br>4. Use only the stand-ins the LLD names (ports of LLD 8.2); never call a real outside service.<br>5. Save the results under docs/releases/R<n>/sprints/S<nn>/test-results/api-pytest/, docs/releases/R<n>/sprints/S<nn>/test-results/security/.<br>6. This is the test-pack card of the story: it also holds the placeholders of every other case of section 2 and closes them when the last code card is built. |
| Depends on | ST-TEN10-001-BE-20 (test stand-ins, only if the case needs one); no production code: tests come first |
| Test first | This card is the test file: TC-TEN10-006-P01, TC-TEN10-006-P02, TC-TEN10-006-S01, TC-TEN10-006-S02, TC-TEN10-006-S03. Pack card: ST-TEN10-006-IN-11. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S6 (6.6), file table row ST-TEN10-006-IN-11 |
| OWASP | A02 · AC-SEC-TEN-17-11 · proves the control built in ST-TEN10-006-IN-01: No test picture and no template made from it stays in the tenant's data after a run; A08 · AC-SEC-TEN-17-12 · proves the control built in ST-TEN10-006-IN-08: Stored evaluation results cannot be changed through the console or the API; a change made behind the application is detected by a digest; A09 · AC-SEC-TEN-17-13 · proves the control built in ST-TEN10-004-BE-06: A CSV export and a refused request are audited: who, panel, period, when, result |
| Done when | every case of this file exists, failed first for the right reason, and passes when the code cards are built; every id of section 2 passes (TC-TEN10-006-P01, TC-TEN10-006-E01, TC-TEN10-006-P02, TC-TEN10-006-E02, TC-TEN10-006-S01, TC-TEN10-006-S02, TC-TEN10-006-S03); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-006-IN-01 | TEN10-006.1, TEN10-006.2, TEN10-006.3, TEN10-006.5 | TC-TEN10-006-P01, TC-TEN10-006-E01, TC-TEN10-006-P02, TC-TEN10-006-E02, TC-TEN10-006-S01, TC-TEN10-006-S03 | `backend/apps/control_panel/commands/evaluate_command.py` | S6 (6.6) |
| ST-TEN10-006-IN-02 | - | - | `backend/apps/control_panel/main.py` | S6 (6.6) |
| ST-TEN10-006-IN-03 | - | - | `backend/apps/control_panel/utils/pipeline_trial_runner_util.py` | S6 (6.6) |
| ST-TEN10-006-IN-04 | - | - | `backend/libs/telemetry/ports/trial_runner_port.py` | S6 (6.6) |
| ST-TEN10-006-IN-05 | - | - | `backend/libs/telemetry/ports/labelled_dataset_port.py` | S6 (6.6) |
| ST-TEN10-006-IN-06 | TEN10-006.1 | TC-TEN10-006-P01, TC-TEN10-006-E01 | `backend/libs/telemetry/services/folder_labelled_dataset_service.py` | S6 (6.6) |
| ST-TEN10-006-IN-07 | TEN10-006.1, TEN10-006.2 | TC-TEN10-006-P01, TC-TEN10-006-E01, TC-TEN10-006-P02, TC-TEN10-006-E02 | `backend/libs/telemetry/services/evaluation_scoring_service.py` | S6 (6.6) |
| ST-TEN10-006-IN-08 | TEN10-006.2, TEN10-006.4 | TC-TEN10-006-P02, TC-TEN10-006-E02, TC-TEN10-006-S02 | `backend/libs/telemetry/services/evaluation_recorder_service.py` | S6 (6.6) |
| ST-TEN10-006-IN-09 | - | - | `backend/libs/telemetry/services/test_evaluation_scoring_service.py` | S6 (6.6) |
| ST-TEN10-006-IN-10 | - | - | `backend/libs/telemetry/services/test_evaluation_recorder_service.py` | S6 (6.6) |
| ST-TEN10-006-IN-11 | TEN10-006.1, TEN10-006.2, TEN10-006.3, TEN10-006.4, TEN10-006.5 | TC-TEN10-006-P01, TC-TEN10-006-P02, TC-TEN10-006-S01, TC-TEN10-006-S02, TC-TEN10-006-S03 | `backend/tests/accuracy/test_evaluate_command_accuracy.py` | S6 (6.6) |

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
| 1 | TBD-Future (customer): ABC names who supplies the labelled pictures and when (Annex E.10, Q-005) | Port `LabelledDatasetPort`, stand-in `SyntheticLabelledDataset`; the real folder is read once ABC names the supplier. | Open |
| 2 | TBD-Future EPIC-API-09: validation and load test under the acceptance plan (FR-045.2, Annex E) | Port `LoadRunPort`, stand-in `FakeLoadRun`: throughput and error figures show as live only until a load run is stored. | Open |
| 3 | Appendix B point 11: test agreement for the pictures (Q-015) | Point 11: Pictures live only in the command's working folder under the test agreement and are deleted after the run. | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-006 (11 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
