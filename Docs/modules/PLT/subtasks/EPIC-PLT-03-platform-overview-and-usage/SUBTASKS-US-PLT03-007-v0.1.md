# Sub-tasks US-PLT03-007 Platform administrator sees 'No tenants yet' and can create the first tenant

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026

## 1. Purpose and status

This document turns story US-PLT03-007 into sub-tasks a developer can pick up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD comes later), so each card points to the LLD steps table of its method.

| Item | Value |
|---|---|
| Story | US-PLT03-007 Platform administrator sees 'No tenants yet' and can create the first tenant (FE) |
| Epic | EPIC-PLT-03 Platform overview and usage |
| Goal | As a Platform Super Administrator, I want a clear page when no tenant exists, with a way to create the first one, so that I know what to do next. |
| Built from | `LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md` (sections 6, 7a, 8, 10); `stories.json` US-PLT03-007; decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22); skeleton `source-code` (path check only) |
| Contracts | owns: none; uses: C-PLT03-03 |
| Sub-tasks | 2 cards (007-FE-01, 007-FE-02) |
| Security criteria | 0 of 1 |
| Version | v0.1, 5 December 2026, draft for review. Blue text is Suggested - to confirm. |

HF page: `HF-PLT-02-platform-overview.html` states no-tenants-yet.

## 2. Acceptance criteria and tests

The full test case id is `TC-PLT03-007-<letter><nn>`. J and P (or J and E, or P and E) count the non-security criteria in order; S counts the security criteria separately.

| Criterion | Epic criterion | Meaning | Unit test J (Vitest) | End-to-end E (Playwright) | Security test S | Made to pass by |
|---|---|---|---|---|---|---|
| AC-US-PLT03-007-01 | AC-PLT-02-06 | Given no tenant exists, when the overview opens, then all counts are zero, the page says 'No tenants yet' and offers Create tenant. | `TC-PLT03-007-J01` | `TC-PLT03-007-E01` | - | `ST-PLT03-007-FE-02` |

Where the tests live (file names marked Suggested are not in the LLD):

| Letter | File | Note |
|---|---|---|
| J | `frontend/src/features/tenants/components/NoTenantsCard/NoTenantsCard.test.tsx` | Suggested name (not in the LLD). |
| E | `frontend/tests/e2e/no-tenants-card-007.spec.ts` | Suggested name (not in the LLD). |
| UX | `frontend/tests/ux/plt-02.spec.ts` | Suggested name (not in the LLD). |

UX cases (one per screen state, Playwright, owned by the test card `ST-PLT03-007-FE-02`): `UX-PLT-02-no-tenants-yet`.

## 3. What must exist first

No sub-task of another story is needed first.

Platform and other-epic classes reused (not rebuilt here; each card names what it calls):

- Reuse EmptyState (EPIC-TEN-01, DR-06)

The test database, the fixed clock and the security test kit of EPIC-SEC-01 must be available before the first test is run.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 0 | `ST-PLT03-007-FE-02` | every test case of this story as a placeholder: J01, E01 | tests only (`frontend/src/features/tenants/components/NoTenantsCard/NoTenantsCard.tsx` and the files of section 2) |
| 1 | `ST-PLT03-007-FE-01` | supporting test beside the file | EmptyState.tsx: EmptyState |
| 2 | `ST-PLT03-007-FE-02` | all placeholders turn real and green | closes the story's tests |

## 5. The sub-tasks

The test-pack card of this story (the card that closes its tests) is `ST-PLT03-007-FE-02`. The card order below is the LLD order.

### ST-PLT03-007-FE-01 EmptyState

| Row | Detail |
|---|---|
| Relative size | Small (one short file, no branching) |
| Files | `frontend/src/components/console/EmptyState/EmptyState.tsx` - Reuse (built by EPIC-TEN-01). LLD says New if absent (folder has .gitkeep only); the register wins (DR-06) |
| Classes and methods | EmptyState |
| What to do | 1. Do not build `EmptyState` here. Use the component of EPIC-TEN-01 (`components/console/EmptyState`): title, one line of text, an optional action button.<br>2. Check that it accepts a title, a text and one action (Create tenant on the overview; none on the report). If it does not, ask EPIC-TEN-01 for the prop; do not copy it (DR-01).<br>3. If EPIC-TEN-01 is not built when story 007 is taken, the sprint plan moves this card after it; no private stand-in. |
| Depends on | Nothing inside this epic (platform classes only) |
| Test first | Supporting test with no TC id of its own: `frontend/src/components/console/EmptyState/EmptyState.test.tsx`; it carries story US-PLT03-007 and the criteria of the cards that use it. The card is covered by `ST-PLT03-007-FE-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (row ST-PLT03-007-FE-01); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: No tenants yet card and Create tenant (state no-tenants-yet); No checks in this period (state no-data-for-period). UX test ids: `UX-PLT-02-no-tenants-yet` (spec owned by `ST-PLT03-007-FE-02`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

### ST-PLT03-007-FE-02 NoTenantsCard

| Row | Detail |
|---|---|
| Relative size | Small (one small component) |
| Files | `frontend/src/features/tenants/components/NoTenantsCard/NoTenantsCard.tsx` - New (not in the skeleton) |
| Classes and methods | NoTenantsCard |
| What to do | 1. Build `NoTenantsCard` in `NoTenantsCard.tsx`. Uses EmptyState; Create tenant button (link only, EPIC-PLT-01).<br>2. Props in, markup out. Text from the server is shown as plain text (`SafeText` of EPIC-SEC-01); never `dangerouslySetInnerHTML`.<br>3. Add `NoTenantsCard.test.tsx` beside it and the export in `index.ts`. |
| Depends on | `ST-PLT03-007-FE-01`; Reuse EmptyState (EPIC-TEN-01, DR-06) |
| Test first | This card closes the story's tests. Written first, as placeholders from the Given/When/Then of each criterion: J: `TC-PLT03-007-J01` in `frontend/src/features/tenants/components/NoTenantsCard/NoTenantsCard.test.tsx`; E: `TC-PLT03-007-E01` in `frontend/tests/e2e/no-tenants-card-007.spec.ts`; UX: `UX-PLT-02-no-tenants-yet` in `frontend/tests/ux/plt-02.spec.ts` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.6 file table (row ST-PLT03-007-FE-02); no separate steps table |
| HF reference | File `HF-PLT-02-platform-overview.html`. Draws: No tenants yet card and Create tenant (state no-tenants-yet). UX test ids: `UX-PLT-02-no-tenants-yet` (spec owned by `ST-PLT03-007-FE-02`); the card is done only when its states match (or an accepted difference is recorded). |
| Done when | the tests J01, E01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the UX test of its states passes (or an accepted difference is recorded). |
| Prevention checks | Not applicable here: branch table, rollback, date rule, identifiers in the path, credential question, late call (no such call or shape in this file) |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-PLT03-007-FE-01` | - | supporting | `frontend/src/components/console/EmptyState/EmptyState.tsx` | 6.0 Foundation (shared, thin) |
| `ST-PLT03-007-FE-02` | AC-US-PLT03-007-01 | J01, E01 | `frontend/src/features/tenants/components/NoTenantsCard/NoTenantsCard.tsx` | 6.6 Slice F - Overview page (US-PLT03-006, 007, 008, front end) |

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
| 1 | `ST-PLT03-007-FE-01`: LLD says New if absent (folder has .gitkeep only); the register (DR-06) says EPIC-TEN-01 builds `EmptyState`. | {blue}Follow the register; the LLD v0.2 folds it in.{/blue} | - |
| 2 | Test file names for P, E and UX cases are not in the LLD. | {blue}As in section 2; rename at sprint planning if the project test folders differ.{/blue} | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft of the sub-tasks from the LLD v0.1 (pass 1) and decision register v0.1 |
