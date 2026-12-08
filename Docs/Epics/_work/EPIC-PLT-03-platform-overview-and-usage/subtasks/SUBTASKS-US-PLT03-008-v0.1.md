# Sub-tasks US-PLT03-008 Platform View-only Support reads the overview without management actions

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-008 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-008 Platform View-only Support reads the overview without management actions (FE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform View-only Support user, I want to read the overview and be told what my role cannot do, so that I am not offered actions that will be refused. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-008; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT03-03 |
| Sub-tasks | 1 cards (008-FE-01) |
| Security criteria | 1 of 2 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-02-platform-overview.html` states main (View-only Support variant).

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-008-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-008-01 | AC-PLT-02-07 | Given a View-only Support user, when they open the overview, then they read the page, the page says that creating, suspending, offboarding, limits and administrators are not available to their role, and Create tenant is not shown (decision P-D7). | `TC-PLT03-008-J01` | `TC-PLT03-008-E01` | - | `ST-PLT03-008-FE-01` |
| AC-US-PLT03-008-02 | AC-SEC-PLT-02-03 | Given a View-only Support user, when a Create tenant or Limits change is called directly, then the server refuses it (the hidden button is not the control) and the page shows the standard refusal message. | - | - | `TC-PLT03-008-S01` | `ST-PLT03-008-FE-01` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/tenants/components/ViewOnlyNote/ViewOnlyNote.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/view-only-note-008.spec.ts` | Suggested name (not in the LLD). |
| S | `frontend/src/features/tenants/components/ViewOnlyNote/ViewOnlyNote.test.tsx` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-02.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT03-008-FE-01`): `UX-PLT-02-main-view-only-support`.

## 3. What must exist first

No sub-task of another story is needed first.

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-008-FE-01` | every test case of this story as a placeholder: J01, E01, S01 | tests only (`frontend/src/features/tenants/components/ViewOnlyNote/ViewOnlyNote.tsx` and the files of section 2) |
| 1 | `ST-PLT03-008-FE-01` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-008-FE-01`. The card order below is the LLD order.

### ST-PLT03-008-FE-01 ViewOnlyNote

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/components/console/ViewerNote/ViewerNote.tsx` - Reuse (built by EPIC-TEN-01). LLD says New `ViewOnlyNote` in `features/tenants/components/ViewOnlyNote`; the register wins (DR-06, DR-01) |
| Classes and methods | ViewerNote |
| What to do | 1. Use `ViewerNote` of EPIC-TEN-01 on the overview page for a View-only Support user, with the wording of the HF Support variant (read-only note).<br>2. In `PlatformOverviewPage` show the note and hide the Create tenant button and the Limits buttons when the session role is View-only Support. The hidden button is a convenience; the server refusal (story 014, AC-SEC-PLT-02-03) is the control.<br>3. No new file is created by this card; it adds the use of the shared note and its test. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-008-J01` in `frontend/src/features/tenants/components/ViewOnlyNote/ViewOnlyNote.test.tsx`; E: `TC-PLT03-008-E01` in `frontend/tests/e2e/view-only-note-008.spec.ts`; S: `TC-PLT03-008-S01` in `frontend/src/features/tenants/components/ViewOnlyNote/ViewOnlyNote.test.tsx` (security suite, saves under `test-results/security/`); UX: `UX-PLT-02-main-view-only-support` in `frontend/tests/ux/plt-02.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-008-FE-01); no separate steps table |
| OWASP | A01 · AC-SEC-PLT-02-03 · tested here (built in ST-PLT03-014-IN-01): View-only Support cannot call Create tenant or Limits change; the hidden button is not the control |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: View-only Support note, Create tenant hidden (state main (Support variant)). UX test ids: `UX-PLT-02-main-view-only-support` (spec owned by `ST-PLT03-008-FE-01`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01, S01 pass; the security test `TC-PLT03-008-S01` of `AC-SEC-PLT-02-03` passes, and `@owasp A01 AC-SEC-PLT-02-03` is in the class block of the pseudo-code (`/dev` does not mark the class built before that); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-008-FE-01` | AC-US-PLT03-008-01, AC-US-PLT03-008-02 | J01, E01, S01 | `frontend/src/components/console/ViewerNote/ViewerNote.tsx` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |

## 7. Rules for the developer

- Start each card from the copied pseudo-code once pass 2 exists; until then build from the LLD steps table named on the card.
- Test first: write the card's tests from the test pack, see them fail, then write the code.
- Update the LLD with the code: a changed file, class or method is written back to `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (next version) in the same change.
- Status values of the pseudo-code header: pseudo, elaborated, built. A security card is not built until its `S` test passes and `@owasp` is in the class block.
- No secret, password, link, personal value or full e-mail address in a log, a test name or a failure body (mask e-mail addresses).
- Classes stay under 250 lines and methods under 30; only repositories touch the database; read settings only through `config/`.
- One owner per class and per route (DR-01): where a card says Reuse, call the owner's class; never copy it.

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | `ST-PLT03-008-FE-01`: LLD says New `ViewOnlyNote` in `features/tenants/components/ViewOnlyNote`; the register (DR-06, DR-01) says there is one read-only notice, named `ViewerNote`, built by EPIC-TEN-01 (the name `ReadOnlyNotice` is retired); no second copy. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
