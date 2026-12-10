# Release R87 - Models loaded at start and the integrator dashboard routes (EPIC-API-06, TEN-01)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API06-002 | Ready means the models are loaded; no slow first call | S173 |
| US-TEN01-003, US-TEN01-004 | The dashboard figures with an API key (`/v1/telemetry/summary`, `/series`) | S174 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S173 | Warm-up at start, ready after it | 3 | **Done 2026-12-10** (backend 3785) |
| S174 | Telemetry routes, documents, deployment, close | 6 | **Done 2026-12-10** (Vitest 1332, Playwright 290, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Warm-up:** after the start the service loads the face detector, the face model and the two live-person models in the background and runs each once. `/health/live` answers at once; `/health/ready` is 503 (`models` failed) until the loading is done, then 200. A failed load keeps the service not ready and the log names only the model.
- **Measured on the PC (real models):** ready 16 seconds after the start; the first verify afterwards took 846 ms in total (`embed` 378 ms). Before R87 the first verify took 8146 ms (`embed` 7050 ms).
- **Telemetry routes for integrators:** `GET /v1/telemetry/summary` and `GET /v1/telemetry/series` with an API key that has the `recognize` scope. They return the same figures as the console Dashboard for the key's tenant (tiles, outcome mix, refusals by reason, allowance, graph points); `from`, `to`, `gate`, `step` as query. The tenant is the key's; the key reads as a Viewer (read only, never Administrator rights); a bad period is 400; no key is 401; a flood is 429; no export. They are in the OpenAPI files and the integration guide.
- **Railway:** both services deployed.

## Not in this release, and why
- **Live-person pass mark from the saved value: decided by the owner on 10 December 2026: Option A, built in R88.** The explanation that led to the decision follows in plain words.

  **What is a "pass mark"?** When a person stands in front of the camera, the system gives the face a *"how real is this face"* score from 0 to 1 (a printed photo or a phone screen should score low; a live face high). The pass mark is the line: at or above it the face counts as a live person, below it the person is refused as a possible fake.

  **The problem found.** The *Match Strictness and Policy* page shows a pass mark of **0.85** that the tenant Administrator can change. But the platform never used that number. Today a single photo passes at **0.58**, and several photos together pass by five separate rules. So the number on the page was a record only: changing it changed nothing. If we simply connected it, every tenant would be tested at 0.85 instead of 0.58 overnight.

  **A simple example.** Asha's real face scores **0.70** in the photo.
  - Today (line 0.58): she **passes**.
  - If we connected the page as it stands (line 0.85): she is **refused**, although she is a real person. Gate queues grow and ABC complains.

  **The three options**
  | | What it means | What happens to Asha (score 0.70) | Good | Not good |
  |---|---|---|---|---|
  | **A** | The page value really becomes the line. The page starts at **0.58**, the value used today, so nothing changes until a tenant moves it. | Passes today. If ABC raises the line to 0.75 for a high-security door, she is refused there; at the staff canteen the line stays 0.58 and she passes. | The control works; no surprise on the day it goes live; ABC can be stricter where the risk is higher. | The page number is the line for two checks (a single photo and the average of several photos); the other fake-detection rules (frozen picture, flat moving picture, screen glare) keep their fixed limits. |
  | **B** | The number on the page stays a record only. We add a line on the page: "not used by the checks yet". | Passes, always, whatever the page says. | Nothing changes for anyone; no risk. | A control that does nothing is confusing; ABC cannot tighten security. The EPIC-TEN-06 story stays unfinished. |
  | **C** | Something else you prefer, for example three simple choices *Relaxed / Normal / Strict* instead of a number, or one setting that moves all five rules together. | Depends on the choice. | Easier words for a business user. | More design work and more risk: the five rules were tuned separately, and moving them together has not been tested on real fake attempts. |

  **Why A (in plain words).**
  1. *Nothing breaks on day one.* The page starts at today's real value (0.58), so no tenant is suddenly stricter or weaker.
  2. *It does what the page promises.* A tenant that wants a stricter door moves the number; the system obeys. B leaves a button that does nothing; C asks us to invent a new idea nobody has asked for.
  3. *Safe by default.* The lowest value a tenant may choose is raised from 0.50 to **0.58**, so a tenant can only be as strict as the platform's tested setting or stricter, never weaker. (The platform owner can widen the range later on purpose.)
  4. *Small and reversible.* It touches two limits only, and it can be turned into B by one change if ABC's pilot shows a problem.
  A raised line also has a price: the higher the line, the more real people are refused on a bad day (poor light, a turned head). That is why the page keeps the platform's tested value as the start.

- **Hourly roll-up job and latency histogram** (EPIC-TEN-01): not built; the dashboard reads the call log directly and is fast enough for the data of today.
- **Test packs** (sign-in security, whole console, action log, tenant users): not made.

## Open points
- **Public list:** `/health/ready` made the public route list seven (R86); still to confirm.
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3785 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the telemetry routes need a key with the scope, the tenant is the key's, read only, no export; a failed model load is never shown with a path) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
