# Sub-tasks US-TEN10-014 Read-only view for a Viewer, refusals and end of session

{blue}Draft v0.1. Blue text is Suggested (to confirm); black text is stated in the epic, the story, the LLD or the decision register.{/blue}

## 1. Purpose and status

This document gives the developer one card per sub-task of US-TEN10-014. IDs are those the LLD reserved; none is changed.

| Item | Value |
|---|---|
| Story | US-TEN10-014 Read-only view for a Viewer, refusals and end of session (FE) |
| Epic | EPIC-TEN-10 (M007 Audit, Monitoring and Reporting and M012 Non-Functional Requirements (Tenant Admin console)) |
| Built from | `LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md` slice(s) S11 (6.11); decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (wins where it differs) |
| Sub-task count | 3 cards (ST-TEN10-014-FE-01 to ST-TEN10-014-FE-03) |
| Contracts | none owned; uses C-TEN10-01, C-TEN10-04 |
| Test cases | 8 (4 security) |
| Test-pack card | ST-TEN10-014-FE-03 |
| Register overrides on cards | 1 |
| Version | v0.1, 5 December 2026 |

Pseudo-code does not exist yet (pass 2 of the LLD). Each card names the LLD table its steps come from; when pass 2 exists the card gains the pseudo-code file path.

## 2. Acceptance criteria and tests

Every criterion has its test cases named. J = unit (pytest or Vitest), P = API (pytest), E = end to end (Playwright), C = contract, S = security (one per `AC-SEC` criterion).

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN10-014.1 | AC-TEN-17-19 | {blue}Given a Viewer, when they open the page, then the notice You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9). is shown, they can read, switch and export, and nothing on the page changes data.{/blue} | TC-TEN10-014-J01, TC-TEN10-014-E01 | ST-TEN10-014-FE-01, ST-TEN10-014-FE-03, ST-TEN10-013-FE-03 |
| TEN10-014.2 | AC-SEC-TEN-17-01 | Given the server refuses a call because an identifier is not the tenant's, when the page receives the refusal, then it shows a plain message and nothing of another tenant. | TC-TEN10-014-S01 | ST-TEN10-013-FE-03 |
| TEN10-014.3 | AC-SEC-TEN-17-03 | {blue}Given a Viewer, when the page is shown, then it has no control that stores, starts or changes an evaluation run or a target; a refused call is shown as a plain message.{/blue} | TC-TEN10-014-S02 | ST-TEN10-013-FE-03 |
| TEN10-014.4 | AC-SEC-TEN-17-04 | {blue}Given a platform user reaches the page, when the server refuses the calls, then the page shows a plain message and no tenant figure.{/blue} | TC-TEN10-014-S03 | ST-TEN10-013-FE-03 |
| TEN10-014.5 | AC-SEC-TEN-17-15 | Given any failure of a telemetry call, when the page shows it, then only the plain message and the request id are shown, never a stack, query or path. | TC-TEN10-014-S04 | ST-TEN10-013-FE-03 |

Contract tests:

| Contract | Test case | Made to pass by |
|---|---|---|
| C-TEN10-01 | TC-TEN10-014-C01 | ST-TEN10-013-FE-03 |
| C-TEN10-04 | TC-TEN10-014-C04 | ST-TEN10-013-FE-03 |

Tests of this story that live in a file of another card of the same slice: ST-TEN10-013-FE-03.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (no `ST-TEN10-000-..` ids). The prerequisites below are reached through platform classes and ports with stand-ins (LLD section 8).

| Prerequisite | Source | Stand-in until it exists |
|---|---|---|
| Foundation (LLD 6.0): Ported stylesheet `hf-tokens.css`, `hf-ui.css` (`.page-head`, `.card`, `.tbl`, `.alert`, `.btn`, `.pill`, chart colours) | HF source `docs/HF-Mockups/HighFidelityMockups/03-Tenant-Admin/assets/`; target `frontend/tokens/` and Tailwind classes (F11) | `tokens/`, `styles/` exist, empty |
| Foundation (LLD 6.0): `TenantShell`, `SideMenu` (Administrator and Viewer see Accuracy and speed), `TopBar`, `Breadcrumbs` | `frontend/src/components/layout/`, `app/(tenant)/layout.tsx` | Not in the repo |
| Foundation (LLD 6.0): `Button`, `Card`, `Table`, `Alert`, `Pill`, `PageHeader` | `frontend/src/components/ui/` | Not in the repo |
| Foundation (LLD 6.0): `EmptyState` | `frontend/src/components/console/` | Not in the repo |
| Foundation (LLD 6.0): `api-client.ts`, `errors.ts`; session store (role) | `frontend/src/lib/`, `frontend/src/store/` | Not in the repo |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-TEN10-014-FE-01 | TC-TEN10-014-J01 | `frontend/src/components/console/ViewerNote/`: ViewerNote (shared; the one read-only notice) |
| 2 | ST-TEN10-014-FE-02 | smoke case | `frontend/src/components/console/RequestErrorNotice/`: RequestErrorNotice (shared) |
| 3 | ST-TEN10-014-FE-03 | TC-TEN10-014-J01, TC-TEN10-014-E01 | `frontend/src/features/monitoring/components/AccuracySpeedPage/`: AccuracySpeedPage: renderRefusal, renderViewerNotice, 401 handling ... |

## 5. The sub-tasks

### ST-TEN10-014-FE-01 ViewerNote

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/ViewerNote/` (Reuse (shared console piece; owner EPIC-TEN-01)). **Register DR-06:** The name `ReadOnlyNotice` is retired; the one read-only notice is `ViewerNote`, built by EPIC-TEN-01. |
| Classes and methods | `ViewerNote` (shared; the one read-only notice). Contract: C-TEN10-01, C-TEN10-04 (LLD says: `ReadOnlyNotice` (shared)) |
| What to do | 1. Register DR-06: The name `ReadOnlyNotice` is retired; the one read-only notice is `ViewerNote`, built by EPIC-TEN-01.<br>2. Do not rebuild `frontend/src/components/console/ViewerNote/`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>3. What this story needs from it: `ViewerNote` (shared; the one read-only notice).<br>4. LLD S11, AccuracySpeedPage, step 3: Viewer: `ViewerNote`; no control that stores, starts or changes a run or a target exists on the page; reading, switching and exporting work.<br>5. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-014-FE-03 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-014-FE-03: TC-TEN10-014-J01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: States of `AccuracySpeedPage` (stories US-TEN10-013, 014)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): all. UX test ids: none for this part. |
| Done when | the tests named in Test first pass; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-014-FE-02 RequestErrorNotice

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/components/console/RequestErrorNotice/` (Reuse (shared console piece; New if built here first). Shared console piece) |
| Classes and methods | `RequestErrorNotice` (shared). Contract: C-TEN10-01, C-TEN10-04 |
| What to do | 1. Do not rebuild `frontend/src/components/console/RequestErrorNotice/`: it belongs to another epic or is shared. Call it and test the behaviour this story needs; if it is not in the repo yet, use the stand-in named in LLD 8.2 and say so in the pull request.<br>2. What this story needs from it: `RequestErrorNotice` (shared).<br>3. LLD S11, AccuracySpeedPage, step 4: 403 (other tenant's id, platform user): plain message and nothing else; 401: go to sign-in; other failures: plain message and request id only.<br>4. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-014-FE-03 (tests written first); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | Supporting test, no own test id: the smoke case of the file (imports resolve, the app starts) in the pack ST-TEN10-014-FE-03; behaviour is proved by the cases of the cards that call it. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: States of `AccuracySpeedPage` (stories US-TEN10-013, 014)` |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01. |
| Done when | the smoke case passes and the file stays within the limits; the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no identifier in a path, no credential form, no session end in this card. |

### ST-TEN10-014-FE-03 AccuracySpeedPage: renderRefusal, renderViewerNotice, 401 handling

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/features/monitoring/components/AccuracySpeedPage/` (New; Same folder as S8) |
| Classes and methods | `AccuracySpeedPage`: `renderRefusal`, `renderViewerNotice`, 401 handling (same folder as S8). Contract: C-TEN10-01, C-TEN10-04 |
| What to do | 1. Add to `frontend/src/features/monitoring/components/AccuracySpeedPage/` (the file is created by ST-TEN10-009-FE-03; if that card is not done yet, create the file with this part only).<br>2. Build the component `AccuracySpeedPage`, `renderRefusal`, `renderViewerNotice`. Data only through the hook and service (F8); text is shown as text, never as markup.<br>3. LLD S11, AccuracySpeedPage, step 1: No run for the tenant: show `NoEvaluationState` (no accuracy figure, no status for FAR, FRR, APCER, BPCER, ABC supplies the pictures before go-live); keep the live speed panel.<br>4. LLD S11, AccuracySpeedPage, step 2: Run older than 90 days: show the banner with the run date; the figures of that run stay.<br>5. LLD S11, AccuracySpeedPage, step 3: Viewer: `ViewerNote`; no control that stores, starts or changes a run or a target exists on the page; reading, switching and exporting work.<br>6. LLD S11, AccuracySpeedPage, step 4: 403 (other tenant's id, platform user): plain message and nothing else; 401: go to sign-in; other failures: plain message and request id only.<br>7. This is the test-pack card of the story. The Playwright file is `frontend/tests/e2e/monitoring/accuracy-states.spec.ts` of ST-TEN10-013-FE-03 (same slice); this card adds the cases of US-TEN10-014 to it.<br>8. Keep to the limits: class up to 250 lines, method up to 30 lines, tags `@status` and `@owasp` where the Coding Standard asks. |
| Depends on | ST-TEN10-013-FE-01 (`NoEvaluationState`); ST-TEN10-011-FE-01 (`StepTimeBar`); ST-TEN10-013-FE-02 (`EvaluationAgeBanner`); ST-TEN10-014-FE-01 (`ViewerNote`); ST-TEN10-014-FE-02 (`RequestErrorNotice`); Foundation 6.0: ui kit, shell, `api-client.ts` (DR-06: base by EPIC-LGN-01, shells by EPIC-PLT-03 and EPIC-TEN-01) |
| Test first | From the test pack ST-TEN10-014-FE-03: TC-TEN10-014-J01, TC-TEN10-014-E01. Write them (red) before the code. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD S11 (6.11), table `Steps: States of `AccuracySpeedPage` (stories US-TEN10-013, 014)` |
| OWASP | A01 · AC-SEC-TEN-17-01 · proves the control built in ST-TEN10-001-BE-03: A user of tenant A cannot read tenant B: the tenant comes from the session; another tenant's gate is refused; A01 · AC-SEC-TEN-17-03 · proves the control built in ST-TEN10-001-BE-02: A Viewer can read and export but no call stores, starts or changes a run or a target (none exists; write methods are refused); A01 · AC-SEC-TEN-17-04 · proves the control built in ST-TEN10-001-BE-03: Platform Super Admin and Platform Support are refused on the tenant routes until a decision gives them a right; A05 · AC-SEC-TEN-17-15 · proves the control built in ST-TEN10-001-BE-01: Any failure answers with the standard failure body, no stack, query or path |
| HF reference | `HF-TEN-17-accuracy-and-speed-dashboard.html`, state(s): main (not drawn by this card; it supports the screen). UX test ids: UX-TEN17-01. |
| Done when | the tests named in Test first pass; every id of section 2 passes (TC-TEN10-014-J01, TC-TEN10-014-E01, TC-TEN10-014-S01, TC-TEN10-014-S02, TC-TEN10-014-S03, TC-TEN10-014-S04, TC-TEN10-014-C01, TC-TEN10-014-C04); the UX test of the card's HF states passes (or an accepted difference is recorded); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: uses the shared day helper `IstDayService`; a test with the clock at 23:00 local time (day 7 / day 90 edge); tests ST-TEN10-014-FE-03. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-TEN10-014-FE-01 | TEN10-014.1 | TC-TEN10-014-J01 | `frontend/src/components/console/ViewerNote/` | S11 (6.11) |
| ST-TEN10-014-FE-02 | - | - | `frontend/src/components/console/RequestErrorNotice/` | S11 (6.11) |
| ST-TEN10-014-FE-03 | TEN10-014.1 | TC-TEN10-014-J01, TC-TEN10-014-E01 | `frontend/src/features/monitoring/components/AccuracySpeedPage/` | S11 (6.11) |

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
| 1 | Appendix B points 8 and 13: Viewer role and platform roles on this screen | Point 8: Platform roles refused; a benchmark run is shown to no tenant; Viewer reads and exports. Point 13: Role names aligned in the HLD. | Open |
| 2 | Register DR-06 over the LLD: ST-TEN10-014-FE-01: LLD says `frontend/src/components/console/ReadOnlyNotice/`, the register gives `frontend/src/components/console/ViewerNote/` | {blue}The name `ReadOnlyNotice` is retired; the one read-only notice is `ViewerNote`, built by EPIC-TEN-01.{/blue} | Decided by register DR-06 |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First sub-task document of US-TEN10-014 (3 cards) written from the LLD v0.1 and the decision register. | Deepmindz |
