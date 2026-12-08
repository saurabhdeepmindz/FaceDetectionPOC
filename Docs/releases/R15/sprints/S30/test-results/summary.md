# S30 summary (R15, EPIC-API-02: verify reply and route; release gate)

Written for: the project team and the owner.

**Built (9 of 9 tasks):** `POST /v1/faces/verify` route, `VerifyRequest` (pulled forward from a later sprint), `VerifyResponse`, `VerifyResponsePresenter`, `IdentifyResponsePresenter`, `AppGuard`, the verify slot of `PipelineDependency`, and the contract tests. The verify route works with a stand-in pipeline; `VerifyService`, the vector search and the decision step are later cards (R16).

**Results:** back end 1876 passed, 7 xfailed (3 owner rows and list-route row as before, plus 4 VerifyService placeholders), 0 failed. All gates pass; PostgreSQL 16 gate passes; dependency audit passes.

**Flake found and fixed:** the one unexplained failure of S29 was a test defect: the leak check in `test_enroll_log_row.py` looked for the text "0.5", and a random timing value such as 0.5 ms could contain it. It now looks for a vector-shaped string.

**Working values added:** outcome words `matched` / `not_matched` for verify and identify; a device key sees the decision and the match, an administrator-scope key also sees the ranked candidates (recorded in HLD v0.10 Appendix E).

**R15 decision: Go.**
