# Annex E — Accuracy, speed and load validation plan (FDAPI)

**Version:** v0.1 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft, input to the HLD
**Targets come from:** FRD FR-042 and FR-043. All targets are to be **validated on ABC's own pictures** before they are commitments (FR-043.1).

## E.1 Planning volume (assumption)

ABC's planning figure is **300,000 images a month**. The FRD (FR-042) read this as 300,000 checks of 3 photos each; the product owner's latest wording is "images". Both readings are sized, so the design holds either way. This is still open as OI-001 / Q-001.

| Reading | Checks a month | Photos a month | Checks a day (30 days) | Average rate | Planning peak |
|---|---|---|---|---|---|
| **A. 300,000 photos, 3 photos per check** (base case) | 100,000 | 300,000 | about 3,300 | 0.04 checks/s | 10 to 15 checks/s at shift start (FRD) |
| **B. 300,000 checks, 3 photos each** (FRD planning basis, safe case) | 300,000 | 900,000 | 10,000 | 0.12 checks/s | 10 to 15 checks/s |

The **peak**, not the monthly total, decides the number of servers. One 8-core CPU server is planned for 15 to 25 checks/s (FR-042.2), so one server covers the peak in both readings; two are run for availability. Storage is small: a 512-dimension template is 2 KB, so 10,000 employees need about 20 MB plus the index; 300,000 log rows a month at about 1 KB are 0.3 GB a month, about 1 GB for the 3-month retention.

## E.2 What is measured

| Measure | Meaning | Target (FR-043) | Test |
|---|---|---|---|
| FAR | wrong person accepted | below 0.01% | E.4 recognition |
| FRR | genuine person refused | below 1.5% | E.4 recognition |
| APCER | attack accepted as live | below 2 to 5% (burst) | E.5 live-person |
| BPCER | live person refused | below 2% | E.5 live-person |
| Latency | request to reply | about 32 / 61 / 104 ms (live / 1:1 / 1:N, 3 photos, CPU) | E.6 speed |
| p95 latency | 95 of 100 beat it | under 250 ms | E.6 speed |
| Throughput | checks per second | 15 to 25 per 8-core; 40 to 60 per T4 GPU | E.7 load |
| Server errors | failures of the service | none under load | E.7 load |

## E.3 Test sets

| Set | Content | Source | Size to ask for |
|---|---|---|---|
| **Golden set (customer)** | Employee photos in office, corridor and sunlight; several per person | ABC (FRD example: about 200 employees) | at least 200 people, 5 or more photos each |
| **Attack set (customer people)** | Printed photos, phone and tablet screens, a cut-out or mask where in scope, of the same people | Deepmindz records on site | at least 300 attacks per type |
| **Public benchmark** | Labelled face pairs and spoof videos, for the pre-pilot run | public research sets used **for internal measurement only**; their licences forbid shipping them | as available |
| **Load script data** | Synthetic enrolment of 1,000 to 100,000 templates, replayed images | generated | per E.7 |

Customer pictures are personal data: they are used only under a signed test agreement, kept in the test environment, and deleted after the report (Annex G).

## E.4 Recognition (FAR and FRR)

1. Enrol one or more photos per person (separate photos for enrolment and for testing).
2. **Genuine trials:** each test photo against its own person. **Impostor trials:** each test photo against every other person (1:1) and against the whole gallery (1:N).
3. Sweep the match threshold and record FAR and FRR at each point; plot the curve; choose the threshold that gives FAR below 0.01% and report the FRR there.
4. **How many trials.** With zero errors seen, a claim of "below p" at 95% confidence needs about 3 / p trials. For FAR below 0.01% that is **at least 30,000 impostor trials**, which 200 people easily give (200 x 199 pairs and more). For FRR below 1.5% it is at least 200 genuine trials with no errors; ask for **1,000 or more** so a few errors still leave a clear answer.
5. Report by condition: lighting, distance, glasses, mask, angle.

## E.5 Live-person (APCER and BPCER)

1. **Attack trials:** each attack type shown to the terminal camera in the same way the burst check is used. **Live trials:** genuine employees in normal use.
2. Report APCER per attack type and the worst one, and BPCER overall. The standard method is ISO/IEC 30107-3; the attack level the customer needs (Annex of open queries) decides what is in scope.
3. **How many trials.** For APCER below 2% with zero accepted attacks about 150 attacks per type; ask for **300 or more**. For BPCER below 2%, **500 or more** live trials.
4. Run the burst (3 photos), single-photo and, where the device has it, the infrared tier separately.

## E.6 Speed

* Warm service (models loaded), one request at a time, 1,000 requests per operation: live check, 1:1, 1:N with 3 photos, enrol.
* Report the mean, p50, p95 and p99, and the time of each stage (decode, gate, live-person, embed, search) from the stage timings the service already records.
* Run on the same hardware class as the sizing statement (8-core CPU) and on a T4 GPU where claimed.

## E.7 Load and soak

| Run | Shape | Pass |
|---|---|---|
| Ramp | 1 to 15 checks/s over 10 minutes, then hold 20 minutes | p95 under 250 ms, no server errors |
| Peak | 15 checks/s for 30 minutes with 100,000 enrolled templates | same |
| Spike | quiet, then 6 times in 1 minute (shift start) | autoscaling brings up capacity; no failed checks |
| Soak | 3 checks/s for 8 hours | no memory growth; log writes keep up |
| Failure | stop one app instance, then Redis, then the database | clear error codes; recovery without manual data repair |
| Index scale | 10,000, 100,000 and 1,000,000 templates | search time grows slowly (FR-042.3) |

Tooling: a load tool that can send images (for example k6 or Locust) driven from the `tests/load` folder; results kept as numbers in the repository.

## E.8 Environments to run on

| Environment | Used for |
|---|---|
| Developer laptop (compose) | functional and first accuracy runs |
| A cloud preview (Railway) | quick demos and early speed numbers on small CPUs |
| The production-like cloud (AWS, region Mumbai) | the reference load and soak runs |
| Burst compute (Modal or a spot GPU) | optional: large benchmark sweeps and the GPU throughput claim, run once and shut down |

## E.9 Acceptance and reporting

* One report per run: dataset, model versions, threshold, results table, curves, conditions, and every miss with its picture ID.
* **Gate for go-live:** every target in E.2 met on ABC's golden and attack sets, or the target agreed again in writing.
* Re-run the accuracy tests whenever a model, a threshold default or the image pipeline changes (a "model change" is a release item).
* The test cases belong in the test-case skills later; this annex is their source for the accuracy and load family.

## E.10 Open items

| # | Item | Needed from |
|---|---|---|
| 1 | Is 300,000 counted as checks or photos (OI-001)? | ABC |
| 2 | Golden set and attack set: who supplies and records them, and when | ABC |
| 3 | Required attack level (print, screen, mask) | ABC |
| 4 | Busiest minutes at the gates, number of gates | ABC |
| 5 | Is a GPU claim needed, or is CPU enough | Deepmindz |
