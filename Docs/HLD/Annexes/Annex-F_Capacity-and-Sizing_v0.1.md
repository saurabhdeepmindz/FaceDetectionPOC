# Annex F — Capacity and sizing (FDAPI)

**Version:** v0.1 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft, belongs to HLD v0.2 (sections 7.11 and 15)

**Purpose.** HLD section 7.11 gives a starting size. This annex shows how it was reached, what happens as volume grows, and what the sizes are for the cloud option and the on-premise option. Every figure is **indicative**: speed figures come from the proof of concept, and final sizes come from the load test (section 15.3 of the HLD). No prices are given.

## F.1 Inputs

| Input | Value | Source |
|---|---|---|
| Monthly volume | 300,000 images | planning figure; unit open (Q-001) |
| Photos per check | 3 (burst) | FRD assumption |
| Reading A (base) | 100,000 checks, 300,000 photos | |
| Reading B (safe) | 300,000 checks, 900,000 photos | FRD planning basis |
| Day pattern | 30 days a month; most checks in short rushes at shift start and end | FRD |
| Peak | 10 to 15 checks a second | FRD FR-042.1 |
| Enrolled employees | 10,000 to start (assumption) | Q-005 open |
| Speed on CPU (proof of concept) | about 32 ms live check, 61 ms 1:1, 104 ms 1:N with 3 photos | FRD FR-043.5 |
| Throughput target | 15 to 25 checks a second on one 8-core server; 40 to 60 on one T4 GPU server | FRD FR-042.2 |
| Log retention | 3 months in the cloud option | FRD FR-023 |

## F.2 What the volume means

| Measure | Reading A | Reading B |
|---|---|---|
| Checks a month | 100,000 | 300,000 |
| Checks a day (average) | about 3,300 | 10,000 |
| Average rate | 0.04 a second | 0.12 a second |
| Share of capacity used on average (one 8-core server at 20 a second) | 0.2% | 0.6% |
| Peak rate | 10 to 15 a second | 10 to 15 a second |
| Share of one server's capacity at peak | 50% to 75% | 50% to 75% |

The monthly total hardly matters; the **peak** decides. One 8-core server carries 10 to 15 checks a second with headroom, so the cloud option runs two instances for availability, not for load, and scales to 6 or 8 only if the load test or growth asks for it (FR-039.2).

## F.3 Compute

**Cost of one check.** A 1:N check with 3 photos takes about 104 ms of wall time on CPU. Work is spread over threads (4 for the embedder, 2 for live-person in the proof of concept), so, as a working estimate (to be measured), one check uses roughly 0.3 to 0.4 CPU-seconds. At 15 checks a second that is 4.5 to 6 CPUs busy, which matches one 4 to 8 vCPU instance at 60% to 75% load.

| Service | Cloud production | Cloud test | On-premise (one 8-core, 16 GB server) |
|---|---|---|---|
| recognition_api | 2 tasks, 4 vCPU and 8 GB each; scale to 6 | 1 task, 4 vCPU, 8 GB | 1 container, 4 cores, 6 GB |
| admin_api | 2 tasks, 1 vCPU, 2 GB | 1 task | 1 container, 1 core, 1 GB |
| console | 2 tasks, 0.5 vCPU, 1 GB | 1 task | 1 container, 0.5 core, 512 MB |
| worker | 1 task, 2 vCPU, 4 GB; scale to 3 on queue length | 1 task | 1 container, 1 core, 2 GB |
| scheduler | 1 short task on a schedule | 1 | in the worker container |

Memory per recognition instance: models about 0.3 GB plus the runtime sessions and working images; 8 GB leaves room for a 3-photo burst on several requests at once. A GPU (T4) is optional: it raises throughput to 40 to 60 checks a second and is needed only if ABC's volume grows far beyond the plan or a GPU claim is sold (HLD G.1-06).

## F.4 Database

| Item | 10,000 employees | 100,000 | 1,000,000 |
|---|---|---|---|
| Templates (2 KB each) | 20 MB | 200 MB | 2 GB |
| HNSW index (about 2 to 3 times the vectors) | 50 MB | 0.5 GB | 5 to 6 GB |
| Memory to keep index hot | under 0.5 GB | about 1 GB | 8 GB or more |
| Search time (exact order of magnitude, to be measured) | a few ms | a few ms | tens of ms |

Check logs: one row of about 1 to 1.5 KB with its indexes, so 100,000 to 300,000 rows a month is 0.15 to 0.45 GB a month, and 3 months retention holds under 1.5 GB. Usage and audit tables are small. Cloud starting size db.m6g.large (2 vCPU, 8 GB, 100 GB storage with room to grow) serves every row of the table up to about 1,000,000 templates for memory, and well beyond ABC's plan for logs. Connections: 12 per application instance, a pool in front when instances multiply.

## F.5 Cache and queue

Redis holds the key cache (a few thousand small entries), the rate-limit counters, the single-use challenges (45-second life, one per burst) and the job queue. A cache.t4g.small (about 1.5 GB) is far more than needed; its job is low latency and a replica for availability.

## F.6 Network and storage

| Item | Reading A | Reading B |
|---|---|---|
| Photo size (JPEG, about 150 to 300 KB, assumed) | 150 to 300 KB | 150 to 300 KB |
| Inbound a month (3 photos a check) | 45 to 90 GB | 135 to 270 GB |
| Replies | negligible (a few KB) | negligible |
| Exports and backups | a few GB a month | a few GB a month |

Gzip request bodies and a longest-side cap reduce traffic; the terminal may also send smaller photos if accuracy allows (tested in section 15.3). Inbound traffic is normally free on AWS; the load balancer is charged by capacity units, which this volume does not stress.

## F.7 Growth steps

| Volume | Change |
|---|---|
| Plan: 300,000 images a month | as in F.3 |
| 3 times (about 1,000,000 images) | recognition_api scales to 3 or 4 instances at peak; database unchanged |
| 10 times (about 3,000,000 images) | 6 to 8 instances or one T4 GPU node; database memory checked; read replica for the console and reports |
| 30 times or 1,000,000 templates | review of the vector index, partitioning by tenant, and a separate search service if the load test shows a limit |

## F.8 Availability sizing

* Two recognition instances in two zones; one instance can carry the peak, so losing one zone leaves the service working.
* Managed database in two zones with automatic failover; point-in-time recovery 7 days.
* On-premise: a single server gives no redundancy; for high availability a second server and a database replica are added, which is an extra the customer decides (HLD Q-017).
* Target (suggested, to be confirmed): 99.5% a month for the device API, recovery within 4 hours, loss of at most 15 minutes of data.

## F.9 What would change these figures

| Finding | Effect |
|---|---|
| Speed on the product hardware is slower than the proof of concept | more instances or a GPU for the same peak |
| The terminal sends 5 photos or larger photos | more compute and traffic per check |
| ABC counts a check differently (Q-001, Q-014) | metering and the planning rows change, not the peak |
| Many more gates open at the same minute (Q-006) | higher peak, more instances |
| A larger employee base (Q-005) | database memory and index settings |
| Longer log retention on-premise (OI-004) | disk |

## F.10 How the figures will be checked

The load test of HLD section 15.3: ramp to 15 checks a second, 30 minutes at peak with 100,000 templates, a sixfold spike, an 8-hour soak and failure drills; plus the index growth test to 1,000,000 templates. The results replace this annex's estimates and the sizing table of section 7.11 in the next version.
