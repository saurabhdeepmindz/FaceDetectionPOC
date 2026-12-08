# Annex A — POC-to-product gap analysis (FDAPI)

**Version:** v0.1 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft, input to the HLD
**Read with:** FDAPI FRD v0.4, the proof of concept (`FaceDetection-Sarthak/biometric-api`, about 3,300 lines of Python), the Smartin service (`biometric-prod`), Project Structure v0.2.

**Purpose.** The FRD describes a product. The proof of concept (POC) proves the recognition engine. This annex lists, module by module, what the POC already does, what it lacks, and what the product must add, so that the HLD only promises what is real and the estimate counts the right work.

**Legend.** **Reuse** = move the POC code into the structure with tests. **Extend** = the POC has a part of it. **New** = no code exists.

## A.1 What the POC proves

| Area | Evidence in the POC |
|---|---|
| Face detection and 5-point landmarks | OpenCV YuNet (ONNX) in `pipeline/detector.py` |
| Embedding | AuraFace, ResNet-100, 512 dimensions, 112 x 112 aligned crop, cosine similarity (`recognizer.py`) |
| Live-person check | MiniFASNetV2 + MiniFASNetV1SE ensemble, three-photo burst analysis (static replay, glare, optical flow), single-use challenge nonce in Redis, infrared hook (`liveness.py`, `core/auth.py`) |
| Presence gate | Head pose by `solvePnP` (yaw, pitch, roll), face-height ratio, foreground ratio, background faces ignored (`detector.py`) |
| Vector search | PostgreSQL 16 + `pgvector`, HNSW index, tenant and group filter (`core/database.py`) |
| Keys and limits | SHA-256 hashed keys, Redis key cache, per-key requests-per-minute (`core/auth.py`) |
| Observability | `/health/live`, `/health/ready`, Prometheus histograms per stage, request id, stage timings in each log row |
| Delivery | docker-compose with db, redis, api, demo console; models pre-baked; works offline |
| Measured speed (CPU) | about 32 ms live check, 61 ms 1:1, 104 ms 1:N with 3 photos (FRD FR-043) |

## A.2 Module by module

| FRD module | What the POC has | What is missing | Verdict |
|---|---|---|---|
| **M001 Platform and tenant management** (onboarding, lifecycle, limits, usage metering, platform users) | A `tenant_id` text column and one bootstrap key | No tenants table, lifecycle states, limits, feature switches, metering, platform users or sign-in | **New** |
| **M002 Tenant workspace** (sign-in with MFA, roles, sites, keys, policy, usage view) | Key create, list, revoke (`/v1/api-keys`) | Administrator accounts, MFA, roles and sessions; sites; per-site policy (thresholds are global settings today); console | **Extend** keys, **New** the rest |
| **M003 Enrollment** (quality check, upload, employee management) | `/v1/faces/enroll` with quality gate, liveness and upsert; list; delete | Bulk and photo-upload jobs; multiple templates per person; employee edit and status; the coded quality errors of the other face project (no face, many faces, blurred, dark) as a shared contract | **Extend** |
| **M004 Recognition** (1:1, 1:N, decision) | `/verify`, `/identify`, HNSW search, threshold | Per-site thresholds from policy; threshold calibration on the customer's data; a re-index plan at scale | **Reuse** + **Extend** |
| **M005 Live-person** | Tier 1, Tier 2 burst, Tier 3 infrared hook, standalone `/liveness`, challenge | Measured APCER and BPCER; a documented attack level; model fine-tuning is not in scope | **Reuse**; **New** validation |
| **M006 Presence gate** | Pose, size and foreground gates, `inspect-frame` | Per-site tuning; device-side dwell trigger depends on the terminal | **Reuse** |
| **M007 Audit, monitoring, reporting** | `verification_logs`, summary, logs, metrics | 3-month retention job, administrator action audit, console views, report export, usage roll-up, alerts; the log queue is an in-process thread (lost on a crash) | **Extend** |
| **M008 Privacy** | Images processed in memory, templates only, delete by employee | Consent record, retention rules, deletion certificate, template encryption at rest with key management, versioned templates on model change, DPDP roadmap | **Extend** |
| **M009 Integration** | Unified REST contract, OpenAPI, rejection codes | Developer guide, sandbox and test keys, webhook, the terminal integration (depends on the customer's device, OI-002) | **Extend** |
| **M010 End-user web apps** | A demo console (Next.js and a static demo) | Phase 2: not planned here | **New**, later |
| **M011 Deployment and tenancy** | docker-compose, offline start | Tenant isolation (filter plus row-level security), infrastructure as code, hosted setup, on-premise installer and update bundle | **New** |
| **M012 Non-functional** | Metrics, a measured speed | Load test at the planning volume, accuracy test on the customer's set, backup and recovery, security tests | **New** validation |

## A.3 Technical debt in the POC that the product must not copy

| # | Finding | Evidence | Action in the product |
|---|---|---|---|
| 1 | Tables are created from code at start-up, with a hand-written "drop table if the vector size changed" step | `init_db()` in `core/database.py` | Alembic migrations; never drop data silently; a template-version column and a re-embed job instead |
| 2 | One 577-line database module holds keys, faces, logs and telemetry | `core/database.py` | Repositories per entity behind ports (structure rule B5) |
| 3 | Logging uses an in-process thread queue | `core/log_queue.py` | A real queue, or a transactional outbox, so a crash loses no audit record |
| 4 | Default database password and a published demo API key in compose and settings | `docker-compose.yml`, `core/config.py` | Secrets only from the environment; no default key outside the sandbox tenant (rule G11) |
| 5 | Business logic inside routes (`faces.py`, 879 lines) | `routes/faces.py` | Move the order of steps into one `pipeline` library; thin routers (B4) |
| 6 | README describes SFace 128-D; the code runs AuraFace 512-D | `README.md` vs `config.py` | One source of truth: the model card in the HLD (Annex B) |
| 7 | Synchronous psycopg calls inside async routes, one worker | `database.py`, compose | Run blocking work in a bounded pool (rule B16) or use an async driver; several workers |
| 8 | No automated tests or accuracy figures | repository | Unit, API, accuracy and load tests (Annex E) |

## A.4 What to take from the other two sources

| Source | Take | Leave |
|---|---|---|
| Book chapters 28 to 30 | The method (detect, align, embed, cosine compare) and the idea of measuring on a labelled set | Keras/TensorFlow code, SVM classifier on a fixed list of people, VGGFace and FaceNet weights (licence, size) |
| Smartin (`biometric-prod`) | RBAC roles and scopes, key verification between services, webhook, device token idea, provider factory and quality error codes | MongoDB embedding arrays, TensorFlow runtime downloads, hard-coded secrets, duplicated front ends |

## A.5 Effect on the plan

* The recognition engine is about **one third** of the product by feature count; the larger part is tenancy, administrator sign-in, console, metering, retention, privacy and delivery. The estimate must not treat the POC as "mostly done".
* The first build step is **move and harden** the POC into the structure (libraries `ml_runtime`, `recognition`, `liveness`, `presence_gate`, `pipeline`, `access`) with tests, before any console work.
* Accuracy and load tests (Annex E) start in the first sprint, because they decide the thresholds the console exposes.
