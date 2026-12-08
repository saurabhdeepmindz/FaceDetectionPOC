# S27 summary (R14, EPIC-API-01: enrolment request and reply)

Written for: the project team and the owner.

**Built (10 of 10 tasks):** `PhotoInput`, `EnrollRequest` (+ `EnrollCommand`), `EnrollResponse`, `EnrollResponsePresenter`, `PipelineDependency`, `ImageDecoderPort`, and the tests `TestEnrollRequest` (6) and `TestEnrollContract` (5).

**Results:** back end 1818 passed, 3 xfailed (two owner rows and the list-route row), 0 failed. Vitest 120. Playwright 13 passed, 3 known failures (standard-error contract specs need a running console; open since S24). Gates: static rules (libs, apps, scripts), secrets, structure, bandit: all pass. Dependency audit: NOT RUN (no network to the package index; the gate fails closed). It was re-run in the S28 release gate and passes (the S27 failure was a network error).

**Security:** TC-API01-001-S01 (tenant comes from the key, a `tenant_id` in the body is refused) and S02 (web addresses and data URLs are INVALID_IMAGE, never fetched) pass. Nothing sensitive leaves the reply (test S03).

**Finding for the owner (not a defect of S27):** the shared `SensitiveFieldPolicy` treats any name holding "template" as secret, so the contract field `template_version` would be dropped from every reply. The presenter works around it. Recommendation: add `template_version` to a small allow-list in the policy in a later security sprint (needs your go-ahead because it is a shared library).

**Next:** S28 finishes EPIC-API-01 (7 cards) and runs the R14 release gate, including the PostgreSQL gate.
