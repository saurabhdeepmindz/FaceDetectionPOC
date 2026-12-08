# Defect trend up to R1 - FaceDetectAPI

Written by `defect_trend.py` from `DEFECT-REGISTER.csv`. Do not edit by hand.

## Found per release

| Release | S1 | S2 | S3 | S4 | Total |
|---|---|---|---|---|---|
| R1 | 0 | 1 | 2 | 1 | 4 |

Total up to R1: **4**. Open now: **3**.

## By root cause category

| Category | Count |
|---|---|
| Design | 1 |
| Data or environment | 1 |
| Build or configuration | 1 |
| Code | 1 |

## By escape point (the check that should have caught it)

| Escape point | Count |
|---|---|
| Not covered by any check | 2 |
| Release gate | 1 |
| Security test | 1 |

## Prevention actions and whether they work

A prevention action (PA) works when no defect of its root cause category has been found in a release **after** the release in which the PA was built. A PA that is not built yet is not measured.

| PA | Defects it covers | Category | Status | Built in | Defects of the category since | Result |
|---|---|---|---|---|---|---|
| PA-01 | DEF-SEC-001, DEF-SEC-002 | Design | Proposed | - | - | not built yet: not measured |
| PA-02 | DEF-SEC-003 | Build or configuration | Built | R8 | 0 | working |
| PA-03 | DEF-SEC-004 | Code | Built | R1 | 0 | working |
