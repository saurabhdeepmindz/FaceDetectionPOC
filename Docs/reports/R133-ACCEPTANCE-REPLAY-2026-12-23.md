# R133 acceptance replay (23 December 2026)

What: the 289 original photos of the customer's testing (workbook of 22 December 2026) were run through the real service code: the photo gate (`ProfileGateService` with the profile `GateProfilePolicy.with_saved`), the single-photo live-person check, and the matcher (`AlignedFaceEmbedderService`). Script: `Docs/customer-testing-feedback/analysis/replay_tenant_profile.py` (read-only; photos are the customer's and are not in the repository).

| Run | Values |
|---|---|
| A. Platform standard (R132 behaviour) | face height 20 percent, 80 px, centre 25 percent, yaw 25, pitch 20, roll 20, live pass mark 0.58, match line 0.42 |
| B. Tenant preset "phones" | face height 15 percent, 60 px, centre 35 percent, yaw 35, pitch 35, roll 25, head angle 35, live pass mark 0.50, match line 0.50 |

## Result
| | A. Standard | B. Preset |
|---|---|---|
| Enrolment: of the 171 refused photos, now pass | 3 (the three duplicate-database cases, which the gate does not see) | **141** |
| Still refused (B) | all 171 minus 3 | live check 17, head tilt 3, blur 2, several faces 2, off centre 2, too far 1, too bright 1, roll 1, head turned 1 |
| Search: of 59 probes, pass gate and live check | 3 (56 refused before) | **49** |
| Right person found | 0 | **46** |
| Nobody found | 3 | 3 (the same three genuine misses) |
| Wrong person | 0 | **0** |

Run A reproduces the customer's run exactly (56 of 59 search probes refused before searching; the same three "nobody found"), which shows that the replay uses the same decisions as the server.

## Projection for the customer (to confirm on their tenant)
| | Customer run | With the preset |
|---|---|---|
| Enrolled of 558 | 387 (69.4 percent) | about 525 to 528 (94 percent; the 3 duplicates are still refused by the duplicate guard) |
| Right person found, of those enrolled | 328 of 387 (84.8 percent) | about 374 of 387 (96.6 percent) |

## Reading the result
- Head tilt, distance and position are no longer the reasons for refusal (79, 35 and 23 refusals fall to 3, 1 and 2).
- The live check remains the largest group (17 of 171). Lowering the pass mark to 0.45 would pass more of them; it is **not** recommended before the customer's fake-photo test.
- Sample limits: one site, 171 and 59 photos; the different-person check uses only the people of the sheet (0 of 3,306 pairs reach 0.50). The values are applied to the customer's tenant only after their stranger and fake-photo test (see the customer release note).
