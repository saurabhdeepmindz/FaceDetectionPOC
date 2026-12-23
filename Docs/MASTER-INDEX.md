# FDAPI Phase 1 - master index of design documents (draft v0.1, 6 December 2026)

Every document set sits under `docs/modules/<MODULE>/<set>/<EPIC>/`. Modules: LGN (administrator sign-in), PLT (platform administration), TEN (tenant administration), API (device and integration interface), SEC (platform security). See `modules/README.md` for the epic list.

| Set | Folder | Made by | Status |
|---|---|---|---|
| Epics (25) | `modules/<MOD>/epics/<EPIC>/` | create-epics (S16) | Done |
| User stories (367) | `modules/<MOD>/stories/<EPIC>/` | create-user-stories (S17) | Done |
| Low-level designs (25, pass 1) | `modules/<MOD>/lld/<EPIC>/` | create-epic-lld (S18) | Done; pass 2 (pseudo-code) done for all 25 epics (SEC-01, LGN-01, PLT-01 to 04, TEN-01 to 10, API-01 to 09) |
| Sub-tasks (367 documents, 2,157 cards) | `modules/<MOD>/subtasks/<EPIC>/` | create-subtasks (S19) | Done |
| Test cases, core (25 documents and traces) | `modules/<MOD>/testcases/<EPIC>/` | create-test-cases-core (S20) | Core v0.1 (S20), functional v0.2 (S21), workflow v0.3 (S22) done; security v0.4 (S23) done; proposed cases, no test files yet |
| Decision register v0.2 | `foundation/DECISIONS-LLD-v0.2.md` | owner decisions of 5 December 2026 | Current (v0.1 kept) |
| Secure coding baseline v0.1 | `foundation/SECURITY-BASELINE-v0.1.md` | create-secure-coding-baseline (S13) | Done |
| Test data | `test-data/` | create-test-data (S15) | Done |
| OWASP web probe plan v0.1 | `modules/SEC/testcases/OWASP-WEB/` | create-test-cases-owasp-web (S24) | Done; nothing run (no running application yet) |
| Workflow coverage and integration matrices v0.1 (4 modules) | `modules/<MOD>/coverage/` | check-workflow-coverage (S25) | Done; 0 gaps |
| Master to-do list | `ToDo/MASTER-TODO.md` | check-workflow-coverage (S25) | Suggested actions only, nothing fixed |
| Requirements traceability matrices v0.1 (25 epics and one master) | `modules/<MOD>/rtm/`, `rtm/RTM-MASTER-v0.1.*` | maintain-rtm (S26) | Done; 616 rows, 0 gaps, nothing built yet |
| Module checklist v0.1 | `module-checklist/MODULE-CHECKLIST.md` | plan-module-completion (S27) | Done; 5 modules, 9 dependencies, 4 regression releases |
| Standby sprint files (19) | `releases/planned/` | plan-module-completion (S27) | Plans only, no sprint numbers |
| Defect register | `defects/DEFECT-REGISTER.csv` | plan-module-completion (S27) | Header only, no defect yet |
| Pseudo-code, EPIC-SEC-01 | `modules/SEC/lld/EPIC-SEC-01/pseudo-code/` | create-epic-lld pass 2 | Done; checks PASS |
| Pseudo-code, EPIC-LGN-01 | `modules/LGN/lld/EPIC-LGN-01/pseudo-code/` | create-epic-lld pass 2 | Done (162 files); checks PASS |
| Pseudo-code, EPIC-PLT-01 | `modules/PLT/lld/EPIC-PLT-01/pseudo-code/` | create-epic-lld pass 2 | Done (93 files); checks PASS |
| Pseudo-code, EPIC-PLT-02 | `modules/PLT/lld/EPIC-PLT-02/pseudo-code/` | create-epic-lld pass 2 | Done (82 files); checks PASS |
| Pseudo-code, EPIC-PLT-03 | `modules/PLT/lld/EPIC-PLT-03/pseudo-code/` | create-epic-lld pass 2 | Done (72 files); checks PASS |
| Pseudo-code, EPIC-PLT-04 | `modules/PLT/lld/EPIC-PLT-04/pseudo-code/` | create-epic-lld pass 2 | Done (60 files); checks PASS |
| Pseudo-code, EPIC-TEN-01 | `modules/TEN/lld/EPIC-TEN-01/pseudo-code/` | create-epic-lld pass 2 | Done (78 files); checks PASS |
| Pseudo-code, EPIC-TEN-02 | `modules/TEN/lld/EPIC-TEN-02/pseudo-code/` | create-epic-lld pass 2 | Done (58 files); checks PASS |
| Pseudo-code, EPIC-TEN-03 | `modules/TEN/lld/EPIC-TEN-03/pseudo-code/` | create-epic-lld pass 2 | Done (73 files); checks PASS |
| Pseudo-code, EPIC-TEN-04 | `modules/TEN/lld/EPIC-TEN-04/pseudo-code/` | create-epic-lld pass 2 | Done (63 files); checks PASS |
| Pseudo-code, EPIC-TEN-05 | `modules/TEN/lld/EPIC-TEN-05/pseudo-code/` | create-epic-lld pass 2 | Done (71 files); checks PASS |
| Pseudo-code, EPIC-TEN-06 | `modules/TEN/lld/EPIC-TEN-06/pseudo-code/` | create-epic-lld pass 2 | Done (48 files); checks PASS |
| Pseudo-code, EPIC-TEN-07 | `modules/TEN/lld/EPIC-TEN-07/pseudo-code/` | create-epic-lld pass 2 | Done (65 files); checks PASS |
| Pseudo-code, EPIC-TEN-08 | `modules/TEN/lld/EPIC-TEN-08/pseudo-code/` | create-epic-lld pass 2 | Done (58 files); checks PASS |
| Pseudo-code, EPIC-TEN-09 | `modules/TEN/lld/EPIC-TEN-09/pseudo-code/` | create-epic-lld pass 2 | Done (93 files); checks PASS |
| Pseudo-code, EPIC-TEN-10 | `modules/TEN/lld/EPIC-TEN-10/pseudo-code/` | create-epic-lld pass 2 | Done (112 files); checks PASS |
| Pseudo-code, EPIC-API-01 | `modules/API/lld/EPIC-API-01/pseudo-code/` | create-epic-lld pass 2 | Done (66 files); checks PASS |
| Pseudo-code, EPIC-API-02 | `modules/API/lld/EPIC-API-02/pseudo-code/` | create-epic-lld pass 2 | Done (45 files); checks PASS |
| Pseudo-code, EPIC-API-03 | `modules/API/lld/EPIC-API-03/pseudo-code/` | create-epic-lld pass 2 | Done (49 files); checks PASS |
| Pseudo-code, EPIC-API-04 | `modules/API/lld/EPIC-API-04/pseudo-code/` | create-epic-lld pass 2 | Done (46 files); checks PASS |
| Pseudo-code, EPIC-API-05 | `modules/API/lld/EPIC-API-05/pseudo-code/` | create-epic-lld pass 2 | Done (64 files); checks PASS |
| Pseudo-code, EPIC-API-06 | `modules/API/lld/EPIC-API-06/pseudo-code/` | create-epic-lld pass 2 | Done (67 files); checks PASS |
| Pseudo-code, EPIC-API-07 | `modules/API/lld/EPIC-API-07/pseudo-code/` | create-epic-lld pass 2 | Done (72 files); checks PASS |
| Pseudo-code, EPIC-API-08 | `modules/API/lld/EPIC-API-08/pseudo-code/` | create-epic-lld pass 2 | Done (77 files); checks PASS |
| Pseudo-code, EPIC-API-09 | `modules/API/lld/EPIC-API-09/pseudo-code/` | create-epic-lld pass 2 | Done (76 files); checks PASS |
| Releases R1 to R13 and sprints S01 to S26 (PRD, TASKS) | `releases/R<n>/` | prd-from-lld (S28), re-cut 6 Dec 2026 | S01 to S14 built (R1 to R7); S15 to S26 planned (R8 to R13); at most 10 tasks a sprint, 2 sprints a release; originals in `releases/archive/` |
| Combined build results, walkthrough and change list | `releases/R1/test-results/2026-12-06_combined-build/` and `modules/SEC/lld/EPIC-SEC-01/LLD-CHANGE-LIST-R1-S01.md` | dev-from-lld (S29) | Built; 929 tests pass; see summary |
| Test run R1-S01-RUN1 (EPIC-SEC-01) | `releases/R1/test-results/2026-12-06_run1/` | run-tests (S30) | 38 pass, 0 fail, 2 skipped (owner actions), 47 not run (S02 stories and API cases); no new defect |
| Test results index, SEC | `modules/SEC/test-results-index/INDEX.md` | prd-from-lld (S28) | Planned, no run yet |
| HF-MAP, LGN (1 screen, 8 states) | `modules/LGN/ux/HF-MAP.md` | check-hf-fidelity (S31) step 1 | Inventory written; no screen built, no pixel check run |
| HF-MAP, PLT (6 screens) | `modules/PLT/ux/HF-MAP.md` | check-hf-fidelity (S31) step 1 | Inventory written; Coming-soon register filled |
| HF-MAP, TEN (10 screens) | `modules/TEN/ux/HF-MAP.md` | check-hf-fidelity (S31) step 1 | Inventory written; Coming-soon register filled |
| Defect trend report R1 | `reports/defects/DEFECT-TREND-R1.md` | analyse-defect-trends (S32) | Written; 4 defects, 3 prevention actions |
| Security defect report R1 | `reports/security/SECURITY-DEFECT-REPORT-R1.md` | analyse-defect-trends (S32) | Written; 3 security defects (2 OWASP, 1 Other) |
| Releases site (27 pages) | `SOW-HTML/Releases/index.html` | publish-releases-site (S34) | Built locally; card added on `SOW-HTML/index.html`; not yet deployed |

| Gap analysis against another face-check design | `reports/GAP-ANALYSIS-vs-colleague-biometric-api.html` | analysis, 10 Dec 2026 | Written; P1 items built in R103 to R106; A5 pending |
| Change request CR-FDAPI-0001 | `change-requests/CR-FDAPI-0001-gap-analysis-p1-v0.1.md` | 10 Dec 2026 | Built; owner confirmation outstanding |
| FRD master v0.9 and addendum | `FRD/FDAPI_FRD.master.json`, `FRD/FRD-ADDENDUM-v0.9.md` | 10 Dec 2026 | Four suggested requirements; v8 HTML and Word not re-rendered |
| HLD v0.11 | `HLD/FDAPI_HLD-v0.11.md` | 10 Dec 2026 | 12.6, E.4 and INT-01 added |
| LLD v0.2 change lists, API-01, API-03, API-04 | `modules/API/lld/EPIC-API-0{1,3,4}/*-v0.2.md` | 10 Dec 2026 | Written; pseudo-code not extended |
| Stories addendum R103 to R106 | `modules/API/stories/STORIES-ADDENDUM-R103-R106-v0.1.md` | 10 Dec 2026 | Four stories; epic stories.json not regenerated |
| Releases R103 to R107 (S205 to S214) | `releases/R103/` to `releases/R107/` | 10 Dec 2026 | Closed, Go |
| Releases R108 to R115 (S215 to S230) | `releases/R108/` to `releases/R115/` | 11 Dec 2026 | Closed, Go |
| Releases R117 to R120 (S231 to S238) | `releases/R117/` to `releases/R120/` | 11 Dec 2026 | Closed, Go; pushed and deployed |
| Releases R121 to R123 (S239 to S244) | `releases/R121/` to `releases/R123/` | 11 Dec 2026 | Closed, Go; pushed and deployed |
| Release R124 (S245, S246) | `releases/R124/` | 11 Dec 2026 | Closed, Go; pushed and deployed (recognition API) |
| Release R125 (S247, S248) | `releases/R125/` | 11 Dec 2026 | Closed, Go; pushed and deployed |
| Release R126 (S249, S250) | `releases/R126/` | 11 Dec 2026 | Closed, pushed and deployed |
| Release R127 (S251, S252) | `releases/R127/` | 11 Dec 2026 | Closed, pushed and deployed |
| Release R128 (S253) | `releases/R128/` | 16 Dec 2026 | Closed, pushed and deployed |
| Release R129 (S254) | `releases/R129/` | 17 Dec 2026 | Closed, pushed and deployed |
| Release R130 (S255) | `releases/R130/` | 18 Dec 2026 | Closed, pushed and deployed (Railway recognition API) |
| Release R131 (S256) | `releases/R131/` | 18 Dec 2026 | Closed, pushed and deployed (Railway recognition API, Vercel) |
| Release R132 (S257) | `releases/R132/` | 18 Dec 2026 | Closed, pushed and deployed (Railway recognition API, Vercel) |
| Release R133 (S258, S259) | `releases/R133/` | 23 Dec 2026 | Closed, merged to main and deployed 23 Dec 2026 (Railway admin API with migration 0039, recognition API, console) |
| Customer Release Notes R133, runbook `runbook/TENANT-PHOTO-LIMITS.md` | `releases/R133/CUSTOMER-RELEASE-NOTE-R133.md` | 23 Dec 2026 | New; customer name placeholder XYZ |
| FRD addendum v0.13, HLD v0.16, CR-FDAPI-0003 | `FRD/FRD-ADDENDUM-v0.13.md`, `HLD/FDAPI_HLD-v0.16.md`, `change-requests/CR-FDAPI-0003-customer-testing-photo-limits-v0.1.md` | 23 Dec 2026 | FR-021.7 to 021.9, FR-017.12, FR-009.5, FR-045.4 |
| Customer feedback analysis and acceptance replay | `reports/CUSTOMER-FEEDBACK-ANALYSIS-2026-12-23.md`, `reports/R133-ACCEPTANCE-REPLAY-2026-12-23.md` | 23 Dec 2026 | New |
| Runbooks: signed requests, gate limits per group, scale-out, acceptance run | `runbook/SIGNED-REQUESTS.md`, `GATE-LIMITS.md`, `SCALE-OUT.md`, `ACCEPTANCE-RUN.md` | 11 Dec 2026 | New |
| FRD addendum v0.12 | `FRD/FRD-ADDENDUM-v0.12.md` | 11 Dec 2026 | FR-047.1, FR-021.5, FR-043.2 |
| FRD addendum v0.11 | `FRD/FRD-ADDENDUM-v0.11.md` | 11 Dec 2026 | Draft |
| Recommendations accepted by default | `reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md` | 11 Dec 2026 | For owner review |
| HLD v0.12, FRD addendum v0.10, CR-FDAPI-0002 | `HLD/`, `FRD/`, `change-requests/` | 11 Dec 2026 | Draft |
| Swagger sprint R8/S16 (tasks, results) | `releases/R8/sprints/S16/` | /dev, 6 Dec 2026 | Built; 957 tests pass |
| OpenAPI files and Swagger page | `openapi/` (published at `SOW-HTML/openapi/index.html`) | export_openapi.py, render_openapi_page.py | admin-api.json, recognition-api.json, index.html |
| Sprint R8/S15 (carry-in) results | `releases/R8/sprints/S15/` | /dev, 6 Dec 2026 | 4 of 6 tasks done; PostgreSQL chain and owner rows open |
| HLD v0.15 (Azure option 7.6.2; dashboards 20.7 to 20.9 from v0.14), Annex C.8a, D.4, G; FRD addendum v0.12 (FR-052.2, FR-054.3, FR-054.4); LLD change records EPIC-TEN-01 and EPIC-PLT-03; runbook `runbook/DASHBOARDS.md` | `HLD/FDAPI_HLD-v0.14.md`, `HLD/Annexes/`, `FRD/`, `Epics/_work/`, `runbook/` | 11 Dec 2026 | Draft; platform and tenant dashboards (R126, R127) |
