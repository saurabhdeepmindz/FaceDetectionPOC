# Tasks R8 / S16 - API documentation (Swagger / OpenAPI) as a static page

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S15 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (6 Dec 2026): baseline 929 passed, 2 xfailed (Vitest 14 passed); `test-results/regression/2026-12-06_baseline/`.
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

Note: these tasks serve no story of EPIC-SEC-01 yet. The owner decides whether to add a story (for example US-SEC01-029, "API documentation page") to the epic so the tasks trace to a criterion.

- [x] Task 2: Export script `scripts/export_openapi.py`: builds both apps in the test profile and writes `docs/openapi/admin-api.json` and `recognition-api.json` (no live server, no secrets, no example credentials) (P0)  [SW-1]
  - Result (6 Dec 2026): `backend/scripts/export_openapi.py` writes `docs/openapi/admin-api.json` and `recognition-api.json` (OpenAPI 3.1, standard failure body `ErrorBody` as the default answer of every operation, no server address). 4 unit tests, written first and failing (no module), then passing.
  - Tests first: A pytest unit test calls the script on a temporary folder and checks the two files parse as OpenAPI 3.
  - Acceptance: tests pass and results are saved to `test-results/`; the security gate of `/dev` passes.

- [x] Task 3: Contract test: every route of the route inventory appears in the exported file with its method, security scheme and the standard error body; a route missing from the file fails (P0)  [SW-2]
  - Result (6 Dec 2026): `tests/security/test_openapi_contract.py` (4 cases): every route of each app is in its file and the file has no route the app lacks. Written first (failed: no export script); a mutation (one path dropped) made it fail. The files hold what exists today: admin 0 routes, recognition `GET /health/live`; they grow with the routes.
  - Tests first: A security test (S) fails first when a route is left out, then passes.
  - Acceptance: tests pass and results are saved to `test-results/`; the security gate of `/dev` passes.

- [x] Task 4: Static Swagger page `docs/openapi/index.html` rendered from the two files, with every script and style vendored in the folder (no CDN call), plus a left menu (P0)  [SW-3]
  - Result (6 Dec 2026): `scripts/render_openapi_page.py` writes `docs/openapi/index.html`: both APIs inside the page, a menu, local `vendor/` files (swagger-ui-dist 5.36.0, Apache-2.0, unchanged). 3 unit tests. Browser check at 1280 and 390 px: both APIs render, no horizontal scroll, no failed or outside request, no script error; pictures in `test-results/ux/`.
  - Tests first: The page opens offline; browser check at 1280 px and 390 px shows no horizontal scroll and no failed request.
  - Acceptance: tests pass and results are saved to `test-results/`; the security gate of `/dev` passes.

- [x] Task 5: Live `/docs` only in the test and development profile; the production profile keeps `docs_url`, `redoc_url` and `openapi_url` closed (404), as the security baseline requires (P0)  [SW-4]
  - Result (6 Dec 2026): `create_app` of both apps serves /docs, /redoc and /openapi.json only when `docs_enabled` is set and the profile is not production; `tests/security/test_docs_profile.py` (14 cases) proves 404 in production also with `docs_enabled`, 200 in the test profile, closed by default. Written first: the 200 cases failed.
  - Tests first: A security test (S) asserts 404 in the production profile and 200 in the test profile; the header and origin tests of S01 stay green.
  - Acceptance: tests pass and results are saved to `test-results/`; the security gate of `/dev` passes.

- [x] Task 6: Publish: add `docs/openapi/` to the releases site and the master index, behind the same password as the other pages; add a line to `README` of the folder (P0)  [SW-5]
  - Result (6 Dec 2026): `SOW-HTML/publish.py` copies `docs/openapi/` to `SOW-HTML/openapi/`; card added on the site home page; README and MASTER-INDEX rows written; secrets scan PASS. The secrets scan flagged base64 icons in the vendored swagger CSS: it now skips exactly `docs/openapi/vendor` (test added; a vendor folder elsewhere is still scanned). Deployed to https://fdapi-abc-sow.vercel.app with the token in `SOW-HTML/.env`.
  - Tests first: The page is reachable from the site menu; the master index row exists; no customer secret or key in the files (secrets scan PASS).
  - Acceptance: tests pass and results are saved to `test-results/`; the security gate of `/dev` passes.

- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S16, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (6 Dec 2026): closing run: 957 passed (929 + 28 new), 2 xfailed, 0 failed, 0 skipped; none lost; security cases 296 passed (275 + 21); Vitest 14 passed. Ruff, mypy, bandit clean on the changed files; structure PASS (back end and front end); secrets PASS. `test-results/regression/2026-12-06_closing/`, `security/`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 8: Release gate R8: regression of all earlier releases and of this release, save to `releases/R8/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (6 Dec 2026): see `releases/R8/RELEASE.md`: no open S1 or S2 defect; go for the build; release decision with the owner while DEF-SEC-001, DEF-SEC-002 (S3) and the two owner rows stay open. `releases/R8/test-results/regression/2026-12-06_release/`.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
