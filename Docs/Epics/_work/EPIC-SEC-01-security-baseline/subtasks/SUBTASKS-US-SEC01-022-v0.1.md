# Sub-tasks US-SEC01-022 Configuration and delivery: closed production profile, settings and container - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-022 Configuration and delivery: closed production profile, settings and container (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 3 (022-BE-01, 022-BE-02, 022-BE-03) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As Deepmindz operations I want production to have no default credentials and no debug or documentation endpoints, no production value in the repository, and containers that do not run as the administrator user with only needed cloud permissions.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-022-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-022-01 | AC-SEC-PLT-27 (security) | {blue}Given the production configuration, when it is inspected, then there are no default credentials and no debug or documentation endpoints.{/blue} | TC-SEC01-022-S01 | `TC-SEC01-022-S01`: `backend/tests/security/test_production_profile.py`, `backend/tests/security/test_container_settings.py` (ST-SEC01-022-BE-03): `test_production_profile_is_closed` | ST-SEC01-022-BE-01, ST-SEC01-022-BE-03 |
| AC-SEC01-022-02 | AC-SEC-PLT-29 (security) | {blue}Given the repository, when it is searched, then no production value is stored; each environment reads its own settings.{/blue} | TC-SEC01-022-S02 | `TC-SEC01-022-S02`: `backend/tests/security/test_production_profile.py`, `backend/tests/security/test_container_settings.py` (ST-SEC01-022-BE-03): `test_production_profile_is_closed` | ST-SEC01-022-BE-02, ST-SEC01-022-BE-03 (also ST-SEC01-020-BE-01) |
| AC-SEC01-022-03 | AC-SEC-PLT-30 (security) | {blue}Given a running service or container, when its settings are read, then it does not run as the administrator user and holds only the cloud permissions it needs (no wildcard permissions).{/blue} | TC-SEC01-022-S03 | `TC-SEC01-022-S03`: `backend/tests/security/test_production_profile.py`, `backend/tests/security/test_container_settings.py` (ST-SEC01-022-BE-03) (case names to be fixed from the criterion at pass 2) | ST-SEC01-022-BE-03 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-020-BE-01 | US-SEC01-020 - SecuritySettings | ST-SEC01-022-BE-01 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-022-BE-03 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-022-BE-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-022-BE-03 | TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03 (all cases of the story, as placeholders) | `backend/tests/security/test_production_profile.py` |
| 2 | ST-SEC01-022-BE-01 | TC-SEC01-022-S01; unit file `test_production_profile.py` | ProductionProfileValidator |
| 3 | ST-SEC01-022-BE-02 | supporting test only | (settings files) |

## 5. The sub-tasks

### ST-SEC01-022-BE-01 - ProductionProfileValidator

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/production_profile.py` - New<br>`backend/config/test_production_profile.py` - New (unit test beside the class) |
| Classes and methods | **ProductionProfileValidator**: `validate(settings)` stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link |
| What to do | 1. Write the unit test file `backend/config/test_production_profile.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/config/production_profile.py`.<br>3. Build what the LLD names: ProductionProfileValidator: `validate(settings)` stops start-up on debug, documentation endpoints, default credentials, wildcard origin, plain database or cache link.<br>4. Steps of `ProductionProfileValidator.validate` (LLD 6.5): 1. **control:** Stop start-up in production when: debug on; `/docs`, `/redoc` or `/openapi.json` on; a secret equals an example value; a wildcard origin; database `sslmode` below `verify-full`; Redis without TLS; HSTS off<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-020-BE-01 (SecuritySettings) - story 020 |
| Test first | Unit test beside the class: `backend/config/test_production_profile.py` (supporting, no TC id; carries US-SEC01-022 and the criterion).<br>`TC-SEC01-022-S01` (AC-SEC-PLT-27) in `backend/tests/security/test_production_profile.py`, `backend/tests/security/test_container_settings.py` (card ST-SEC01-022-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`ProductionProfileValidator.validate`) |
| OWASP | {blue}A05 · AC-SEC-PLT-27 · Production profile: no default credentials, no debug, no documentation endpoints (ProductionProfileValidator.validate){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-27` passes, and `@owasp A05 AC-SEC-PLT-27` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-022-BE-02 - (settings files)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/Dockerfile` - Extend (exists in skeleton)<br>`.dockerignore` - Extend (exists in skeleton)<br>`.env.example` - Extend (exists in skeleton)<br>`docker-compose.yml` - Extend (exists in skeleton)<br>`scripts/db/init_roles.sql` - New |
| Classes and methods | (settings files): non-root `USER`; `.env` never copied; names only in `.env.example` (`JWT_SECRET` removed); local roles `fdapi_app` (no BYPASSRLS) and `fdapi_platform` |
| What to do | 1. Extend `backend/Dockerfile`; Extend `.dockerignore`; Extend `.env.example`; Extend `docker-compose.yml`; Create `scripts/db/init_roles.sql`.<br>2. Build what the LLD names: (settings files): non-root `USER`; `.env` never copied; names only in `.env.example` (`JWT_SECRET` removed); local roles `fdapi_app` (no BYPASSRLS) and `fdapi_platform`. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a pytest unit test beside the class{/blue} that carries US-SEC01-022; the story's cases are closed in ST-SEC01-022-BE-03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| OWASP | A05 · AC-SEC-PLT-29 · settings only from the environment: names only in `.env.example`, no production value in the repository (control class `SecuritySettings.from_environment` is ST-SEC01-020-BE-01) ({blue}LLD 7a has no row for this card; Suggested{/blue}) |
| Done when | the security test `S02` of `AC-SEC-PLT-29` passes, and `@owasp A05 AC-SEC-PLT-29` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-022-BE-03 - TestProductionProfile, ContainerSettingsCheck

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_production_profile.py` - New<br>`backend/tests/security/test_container_settings.py` - New |
| Classes and methods | **TestProductionProfile**, **ContainerSettingsCheck**: `test_production_profile_is_closed`; `verify(dockerfile, policy_files)` non-root user, no `*` permission |
| What to do | 1. Create `backend/tests/security/test_production_profile.py`, `backend/tests/security/test_container_settings.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`.<br>3. Steps of `ContainerSettingsCheck.verify` (LLD 6.5): 1. **control:** Fail when the Dockerfile has no non-root `USER`, or a policy file under `infra/` has `"Action": "*"` or `"Resource": "*"` |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-022-S01` (AC-SEC-PLT-27): `test_production_profile_is_closed`<br>`TC-SEC01-022-S02` (AC-SEC-PLT-29): `test_production_profile_is_closed`<br>`TC-SEC01-022-S03` (AC-SEC-PLT-30): see Classes and methods<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`ContainerSettingsCheck.verify`) |
| OWASP | {blue}A05 · AC-SEC-PLT-30 · Container runs as a non-root user; no wildcard cloud permission (ContainerSettingsCheck.verify){/blue} |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03; the security test `S03` of `AC-SEC-PLT-30` passes, and `@owasp A05 AC-SEC-PLT-30` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-022-BE-01 | AC-SEC01-022-01 | TC-SEC01-022-S01 | `backend/config/production_profile.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-022-BE-02 | AC-SEC01-022-02 | - | `backend/Dockerfile` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-022-BE-03 | AC-SEC01-022-01, AC-SEC01-022-02, AC-SEC01-022-03 | TC-SEC01-022-S01, TC-SEC01-022-S02, TC-SEC01-022-S03 | `backend/tests/security/test_production_profile.py` | EPIC-SEC-01 LLD 6.5 |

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
| 1 | AC-SEC-PLT-29 has no row for this story's cards in LLD section 7a; the OWASP row on ST-SEC01-022-BE-02 is added so that every criterion is named on a control card. | {blue}Add the row to 7a in LLD v0.2{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
