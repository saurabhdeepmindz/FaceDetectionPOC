# Defect trend up to R13 - FaceDetectAPI

Written from `DEFECT-REGISTER.csv` by a generator kept with the sprint papers of S26 (the `defect_trend.py` of the skill was not on this machine; the headings and rules are the same). Do not edit by hand.

## Found per release

| Release | S1 | S2 | S3 | S4 | Total |
|---|---|---|---|---|---|
| R1 | 0 | 1 | 3 | 1 | 5 |
| R2 | 0 | 0 | 0 | 0 | 0 |
| R3 | 0 | 0 | 0 | 0 | 0 |
| R4 | 0 | 0 | 0 | 0 | 0 |
| R5 | 0 | 0 | 0 | 0 | 0 |
| R6 | 0 | 0 | 0 | 0 | 0 |
| R7 | 0 | 0 | 0 | 0 | 0 |
| R8 | 0 | 0 | 0 | 0 | 0 |
| R9 | 0 | 0 | 0 | 0 | 0 |
| R10 | 0 | 0 | 0 | 0 | 0 |
| R11 | 0 | 0 | 0 | 0 | 0 |
| R12 | 0 | 1 | 0 | 0 | 1 |
| R13 | 0 | 0 | 0 | 0 | 0 |

Total up to R13: **6**. Open now: **0** (). Reopened: 0.

R2 to R11 found nothing. The four defects of R1 came from the first build and its gate; the one of R12 (DEF-SEC-006) came from building a migration.

## By root cause category

| Value | Count |
|---|---|
| Code | 3 |
| Design | 1 |
| Data or environment | 1 |
| Build or configuration | 1 |

## By escape point (the check that should have caught it)

| Value | Count |
|---|---|
| Not covered by any check | 2 |
| Security test | 2 |
| Release gate | 1 |
| Migration test | 1 |

## Prevention actions and whether they work

A prevention action (PA) works when no defect of its root cause category has been found in a release **after** the release in which the PA was built. A PA that is not built yet is not measured.

| PA | Defects it covers | Category | Status | Built in | Defects of the category since | Result |
|---|---|---|---|---|---|---|
| PA-01 | DEF-SEC-001, DEF-SEC-002 | Design | Built | R13 | 0 | working |
| PA-02 | DEF-SEC-003 | Build or configuration | Built | R8 | 0 | working |
| PA-03 | DEF-SEC-004 | Code | Built | R1 | 1 | not working: DEF-SEC-006 of the same category found later |
| PA-04 | DEF-SEC-005 | Code | Built | R14 | 0 | working |
| PA-05 | DEF-SEC-006 | Code | Built | R12 | 0 | working |

## Reading the result

- Every S3 or higher defect has a prevention action that is at least Planned: **yes**.
- PA-03 (Code) is marked not working because DEF-SEC-006 is also a Code defect. The cause is different (a table name in a migration written before the table was named); PA-05 is the action for it and is measured from R12.
- No S1 or S2 defect is open.
