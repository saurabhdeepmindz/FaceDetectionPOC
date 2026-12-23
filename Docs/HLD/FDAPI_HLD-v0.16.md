---
product: FaceDetectAPI (FDAPI)
document: High-Level Design (HLD)
document_short: HLD
subtitle: Multi-tenant face recognition and live-person platform, cloud-hosted and on-premise
client: ABC
vendor: Deepmindz Innovations Pvt. Ltd.
system: FDAPI
source: FDAPI FRD v0.6 (modules M001 to M012, IA 01 and IA 02, workflows W1 to W20, wireframes WF-01 to WF-17); Project Structure v0.2; proof of concept
version: 0.16 - Draft
status: For Review
date: 23 Dec 2026
author: Deepmindz presales
header_left: FDAPI - Face recognition platform
header_right: High-Level Design (HLD)
footer_left: Confidential
colour_note: Text in black is stated in the FRD or agreed. || [S] is a suggestion by Deepmindz for ABC to confirm; every suggestion that affects ABC's cost, hosting or service levels is listed in G.5.
avoid_words: Sarthak, Smartin, MongoDB, NestJS
engagement: discovery

---

# FaceDetectAPI (FDAPI) - High-Level Design (HLD)

## 1. Document Control

**Title** FaceDetectAPI (FDAPI) - High-Level Design (HLD)

**Version** 0.16

**Status** Draft, for review

**Date** Wed, 23 Dec 2026

**Audience** Product owner, engineering, QA, DevOps, security, and the customer's technical reviewers.

**Source PRD** FDAPI Feature Requirements (FRD) v0.6, 5 Dec 2026, with its workflows, Information Architectures and wireframes.

**Summary** This HLD describes how FDAPI, a multi-tenant service that recognises faces and checks that a person is live, is built and run: as one Python service split into deployable units, a Next.js administration console, PostgreSQL with vector search, and Redis. It covers a cloud-hosted option and an on-premise option from the same container images. With the FRD it is the basis for the effort estimate and a fixed-bid offer, and it becomes the baseline when the customer signs it off.

### 1.1 Version history

| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | Fri, 4 Dec 2026 | Deepmindz presales | First internal draft |
| 0.2 | Fri, 4 Dec 2026 | Deepmindz presales | Customer version: model card, live-person design and parameters added (12.1 to 12.3), validation approach (15.3); internal references removed |
| 0.3 | Fri, 4 Dec 2026 | Deepmindz presales | Added 12.4 (sequence of the computer-vision pipeline, Figure F03); links to the annexes |
| 0.4 | Fri, 4 Dec 2026 | Deepmindz presales | 12.4: model names and file names added to every block and step; new step-by-step Figure F04 |
| 0.5 | Fri, 4 Dec 2026 | Deepmindz presales | New 12.5 Dashboard (graphs and tables for the parameters of FRD 16.4.4, Figure F05); F04 steps explained by group; F03 live-person block named by its activity; telemetry calls, roll-up and evaluation tables added; screens WF-01 to WF-17 |
| 0.6 | Sat, 5 Dec 2026 | Deepmindz presales | New section 20 Dashboards and Analytics: dashboards in scope, panels mapped to FRD requirements, wireframes WF-02, WF-03 and WF-17, calls and tables; 12.5 now points to it |
| 0.7 | Sat, 5 Dec 2026 | Deepmindz presales | Library count corrected from 17 to 21 (1 base, 6 technical, 12 domain, 2 application core), as listed in section 17.1 and in Project Structure v0.2; the glance line now reads 15 admin screens and 17 wireframes, as in the FRD |
| 0.8 | Sat, 5 Dec 2026 | Deepmindz presales | Appendix B corrected: screens per module now follow the wireframes (M001 7, M002 5, M003 2, M007 3, M008 none; 17 in all); the earlier counts (4, 6, 3, 3, 1) did not match the wireframe list |
| 0.9 | Sat, 5 Dec 2026 | Deepmindz presales | Client queries now 18: Q-018 (independent penetration test) added and tied to section 11; MFA text follows decision L-D4 (no recovery codes in Phase 1); the penetration-test sentence points at Q-018 |
| 0.10 | Mon, 7 Dec 2026 | Deepmindz presales | New Appendix E: decisions confirmed during development (with the parameters they set), and the plan to make them administrator settings. No other section changed |
| 0.11 | Thu, 10 Dec 2026 | Deepmindz presales | New 12.6 (four strengthened checks: 3D head pose, low-light relief, head-turn challenge, duplicate-face guard) and E.4 (their decisions); one new route `POST /v1/faces/challenge-complete` in 13.1; change request CR-FDAPI-0001 |
| 0.14 | Fri, 11 Dec 2026 | Deepmindz presales | Dashboards brought up to date with releases R126 and R127: new 20.7 (platform dashboard, numbers only), 20.8 (tenant dashboard additions: person and match %, recent checks, directory), 20.9 (data, security and deployment effects); 20.1 and 20.2 rows updated; 20.5 rule on personal data made precise. New section 21 (face data, images and privacy: where a face is kept, how a photo is compared, figures F06 and F07, how privacy is implemented for the image and for the tenant). The version history of 0.12 and 0.13 (12.7 and later additions) is in the release notes under `Docs/releases` |
| 0.15 | Thu, 17 Dec 2026 | Deepmindz presales | Deployment view (section 7) now offers two cloud options: Option A1 on AWS (Mumbai, as before) and new Option A2 on Azure (Central India), both from the same containers. New: Azure column in 7.1 (service mapping), Azure network view H10b (7.6.2), Azure column in the option comparison (7.6.4), Azure row in 7.6.5, Azure sizing equivalents in 7.11, hosting decision G.5-04 now AWS or Azure. Step-by-step guides: `Docs/AWS-Cloud-Deployment/`. Section 7.6.2 (on-premise) is now 7.6.3, and 7.6.3 (Railway and Modal) is now 7.6.5; nothing else is renumbered. Azure is a plan, not yet run |
| 0.16 | Wed, 23 Dec 2026 | Deepmindz presales | Release R133 (change request CR-FDAPI-0003, customer testing of December 2026): new 12.8 (five photo-quality limits per tenant, a lower platform floor for the live-person pass mark, the phone preset on the console); 12.3 notes that the gate limits can be set per tenant; section 19 adds `tenant_policy` and migration 0039; 21.8 states the order of the limits (standard, tenant, group). No other section changed |

### 1.2 Inputs used

| Input | Version | Used for |
|---|---|---|
| FDAPI FRD | v0.6 | modules, features, requirement numbers, open issues, customer queries |
| Workflows (W1 to W20) and IA workflow pages | FRD v0.6 | main flows in 5.6 and 13 |
| Information Architectures IA 01 (Platform Super Admin) and IA 02 (Tenant Admin) | FRD v0.6 | console areas, API groups |
| Wireframes WF-01 to WF-17 | FRD v0.6 | console screens, API needs |
| Proof of concept (Python, ONNX, pgvector, Redis) | Dec 2026 | recognition engine, data tables, measured speed (existing work, used as given) |
| Project Structure | v0.2 | section 17 (used as given) |
| Deepmindz planning inputs, 4 Dec 2026 | - | planning volume 300,000 images a month; basic availability; hosting platforms; ABC's sign-in and compliance details to come |

### 1.3 Inputs and defaults applied

| Slot | Value used | Source |
|---|---|---|
| Engagement | Discovery (no contract yet; HLD feeds the estimate) | Deepmindz |
| Stack | Python 3.12, FastAPI, ONNX Runtime, PostgreSQL 16 with pgvector, Redis 7, Alembic, Next.js admin console | Deepmindz, proof of concept |
| Cloud (Option A1) | AWS, region ap-south-1 (Mumbai) | Deepmindz, FRD (data centre in India) |
| Cloud (Option A2) | [S] Azure, region Central India (Pune), pair South India (Chennai) | Deepmindz, FRD (data centre in India); see 7.6.2 |
| Second option (Option B) | On-premise, one 8-core server reference | FRD FR-040 |
| Preview and burst compute | Railway for previews; Modal for burst benchmark runs | User (access); see 7.6.5 |
| CI/CD | Jenkins, alternative GitHub Actions | [S]  |
| Structure | Project Structure v0.2 | Existing work (proof of concept) |
| Style | Modular monolith, several deployable units | Deepmindz |
| AI layer | Yes: the face-recognition and live-person (ML) layer | Deepmindz |
| Tenancy | Multi-tenant, flat tenants | FRD, Deepmindz |
| Workflow engine | No | Deepmindz |
| Data model | Tables (Appendix A) | Deepmindz |
| Depth, labels, format | Full, internal, Markdown + Word + HTML | Deepmindz |
| Volume | 300,000 images a month (see 15 and 15.3) | Deepmindz |
| Availability and recovery | Basic: 99.5% a month, RPO 15 minutes, RTO 4 hours | [S] until the customer answers |
| Sign-in and compliance | Local sign-in with second factor; DPDP-aware design | FRD; customer to confirm |

### 1.4 References

| Document | Version | Where |
|---|---|---|
| FDAPI FRD | 0.4 | the published FRD site |
| Project Structure | 0.2 | shared with the delivery team |
| Annex C - Data model detail | 0.2 | https://fdapi-abc-sow.vercel.app/HLD/annexes/Annex-C_Data-Model-Detail.html |
| Annex D - API contract outline | 0.2 | https://fdapi-abc-sow.vercel.app/HLD/annexes/Annex-D_API-Contract-Outline.html |
| Annex F - Capacity and sizing | 0.1 | https://fdapi-abc-sow.vercel.app/HLD/annexes/Annex-F_Capacity-and-Sizing.html |
| Annex G - Security and privacy design | 0.1 | https://fdapi-abc-sow.vercel.app/HLD/annexes/Annex-G_Security-and-Privacy-Design.html |
| Queries for the customer | FRD v0.6 | FRD downloads |

### 1.5 How to read this document

Text with no marker is stated in the FRD, comes from the proof of concept, or is agreed. `[S]` marks a suggestion by Deepmindz for ABC to confirm; those that affect cost, hosting or service levels are listed in G.5. A section that does not apply is kept and starts with `Not applicable - `, `Deferred - ` or `Not required - ` and a reason. Figures are named H01, H02 and so on.

## 2. Executive Summary

**Overview** FDAPI lets a company's gates, terminals and applications check who is in front of a camera and whether that person is real. It enrols employees, verifies one person (1:1) or finds one among many (1:N), refuses photos and screens, and tells an administrator what happened. Many customers share one service, each fully separated. The same product runs as a hosted service in India or on a customer's own server.

**Architecture recommendation** A modular monolith written in Python, delivered as five deployable units (two APIs, a worker, a scheduler and a command-line tool) plus a Next.js console, all built from one code base in layers. This fits a small team, one domain of twelve modules and a clear peak load. At 300,000 images a month and a planning peak of 10 to 15 checks a second, one 8-core server carries the peak, so scaling is by adding identical instances, not by splitting services.

**Key decisions**
- Style: modular monolith, deployable units scaled independently (section 8).
- Engine: ONNX Runtime on CPU, GPU optional; YuNet, AuraFace-v1 and a MiniFASNet pair, behind one swappable port (section 12).
- Data: PostgreSQL 16 with `pgvector` (HNSW) for templates and logs; Redis for key cache, rate limits and single-use challenges (section 19).
- Tenancy: a tenant column on every table, a repository filter, and row-level security as the safety net (section 14).
- Auth: two separate sign-in paths: API keys for terminals, local sign-in with a second factor for administrators (section 11).
- Hosting: AWS Mumbai (Option A1), Azure Central India (Option A2, [S]) and on-premise (Option B) from the same containers; Railway for previews; Modal for burst benchmarks (section 7).
- Privacy: images are processed in memory only; only templates are stored; right-to-delete and 3-month log retention are built in (sections 11 and 19).
- Delivery: the proof of concept is moved into the structure with tests first, then the console and tenancy are added .

**Design basis at a glance** 12 modules · 47 numbered features · 2 administrator roles · 6 actors · 15 admin screens and 17 wireframes · 20 workflows · 2 integration points (terminal, attendance system) · 18 client queries · 8 open issues · 5 deployable units · 21 Python libraries by layer · 14 tables.

**Architectural positions**
- The recognition path is stateless, so any instance can serve any request.
- One `pipeline` library owns the order of every check; no router repeats it.
- Heavy image work never blocks the event loop; it runs in one bounded pool.
- Every number the customer sees (accuracy, speed) is measured on the customer's pictures before it is promised (section 15.3).
- The same container images serve SaaS, on-premise and previews.

## 3. 50,000-ft System View

<!-- diagram: H01 | System view in bands -->
```bands
title: FDAPI system view
band: 1. Access layer | blue | cols=4
tile: Terminals and gates | camera clients calling the API | badge=1
tile: Customer applications | HR and attendance systems | badge=1
tile: Admin console | platform and tenant administrators | badge=1
tile: Web apps | Phase 2 enrolment and verification | badge=2
chips: Actors: Platform Super Admin, Tenant Admin, Terminal operator, Employee, Integrator, Deepmindz support
connector
band: 2. Core infrastructure | purple | cols=4
tile: Access and keys | API keys, sessions, rate limits
tile: Audit | every check and admin action
tile: Usage metering | counts per tenant, day, month
tile: Queue and scheduler | jobs and retention
connector
band: 3. Core functional modules | green | cols=4
tile: Tenant management | M001
tile: Workspace administration | M002
tile: Enrolment | M003
tile: Recognition | M004
tile: Live-person checks | M005
tile: Presence gate | M006
tile: Audit and reporting | M007
tile: Privacy | M008
connector
band: 4. Integration layer | amber | cols=3
tile: REST contract | M009, versioned
tile: Terminal adapter | depends on device, OI-002 | badge=3
tile: Webhook out | result push, optional | badge=3
connector
band: 5. External systems | red | dashed | cols=3
tile: ABC biometric terminal | photos in, result out
tile: ABC attendance system | records the result
tile: Identity provider | optional single sign-on | badge=3
connector
band: 6. AI layer | pink | cols=4
tile: Face detector | YuNet
tile: Face embedder | AuraFace-v1, 512-D
tile: Live-person | MiniFASNet pair, burst analysis
tile: Vector search | pgvector HNSW
legend: 1=Phase 1; 2=Phase 2; 3=depends on a customer answer
caption: Delivery modes (M011) cut across all bands: cloud-hosted for many tenants, or on-premise for one.
```

<!-- diagram: H02 | System view arrows -->
```mermaid
flowchart LR
  T[Terminals] --> API[Device API]
  C[Admin console] --> ADM[Console API]
  API --> ML[Face models]
  API --> DB[(PostgreSQL pgvector)]
  API --> R[(Redis)]
  ADM --> DB
  ADM --> R
  W[Worker] --> DB
  W --> ML
  S[Scheduler] --> DB
  API -->|result| HR[Attendance system]
  class T,C,HR ext
```

### 3.1 The six layers

| Layer | What it represents | Where it gets unpacked in this HLD |
|---|---|---|
| Access layer | The people and machines that call FDAPI: terminal cameras, customer applications, and the two administrator roles using the console. Terminals use API keys; administrators sign in with a second factor. | §4 Layered Technical View · §6 Architecture Style & Patterns View |
| Core infrastructure | Services every module uses: key checks and rate limits, the audit record, usage counting, the job queue and the clock-driven jobs. | §9 Technology Stack · §13 Integration Architecture |
| Core functional modules | The twelve FRD modules in three bands: platform and tenancy, capture and recognition, operate and comply. Module M010 (web apps) is Phase 2. | §5 Detailed Component View · §10 Design Patterns Catalogue |
| Integration layer | The versioned REST contract with rejection codes, the adapter for the customer's terminal, and an optional webhook that pushes results. | §13 Integration Architecture |
| External systems | The customer's biometric terminal and attendance system, and an identity provider if the customer wants single sign-on. | §11 Auth & Security Design · §13 Integration Architecture |
| AI layer | Detect, align, embed, search and live-person models on ONNX Runtime, plus the burst analysis. This is machine learning, not a language model. | §12 AI Layer Architecture |

## 4. Layered Technical View

<!-- diagram: H03 | Technical layers in bands -->
```bands
title: FDAPI technical layers
band: 1. Users and roles | blue | cols=4
tile: Platform Super Admin | vendor staff
tile: Tenant Admin | customer administrator
tile: Terminal | device with an API key
tile: Integrator | developer of the customer
connector
band: 2. Presentation and client | blue | cols=3
tile: Admin console | Next.js, two shells
tile: API reference | OpenAPI and sandbox
tile: Demo console | webcam test page
connector
band: 3. Edge, API gateway, security | grey | cols=4
tile: CDN and WAF | TLS 1.2+, rate limits at edge
tile: Load balancer | health-checked targets
tile: Gzip and size caps | request body limit
tile: Request id | trace every call
connector
band: 4. Authentication and authorisation | purple | cols=3
tile: API key check | hash and Redis cache
tile: Admin sign-in | password and second factor
tile: Roles and tenant scope | platform or tenant
connector
band: 5. Application services | green | cols=4
tile: recognition_api | device-facing checks
tile: admin_api | console back end
tile: worker | slow jobs
tile: scheduler | clock jobs
connector
band: 6. AI and ML layer | pink | cols=4
tile: ml_runtime | ONNX sessions, one pool
tile: Detector and gate | YuNet, pose
tile: Embedder | AuraFace-v1
tile: Live-person | MiniFASNet, burst
connector
band: 7. Event bus and async messaging | amber | cols=2
tile: Job queue | Redis-based, behind a port
tile: Outbox | audit rows written with the check
connector
band: 8. Data layer | blue | cols=4
tile: PostgreSQL 16 | tables, RLS
tile: pgvector | HNSW templates
tile: Redis 7 | cache, limits, nonces
tile: Object storage | exports, backups
connector
band: 9. Platform, DevOps, observability | grey | cols=4
tile: Containers | one image per unit
tile: Pipeline | Jenkins or GitHub Actions
tile: Metrics and logs | Prometheus, OpenTelemetry
tile: Secrets and keys | managed secrets, KMS
```

<!-- diagram: H04 | Technical layers arrows -->
```mermaid
flowchart TD
  U[Users and terminals] --> E[Edge and gateway]
  E --> A[Auth and tenant scope]
  A --> S[Application services]
  S --> M[ML layer]
  S --> Q[Queue]
  S --> D[(Data layer)]
  Q --> W[Worker]
  W --> D
  W --> M
```

| Layer | What lives here | Key technology / pattern |
|---|---|---|
| Users and roles | Two administrator roles, terminals with API keys, integrators who read the API reference. | RBAC with tenant scope |
| Presentation and client | The admin console with a platform shell and a tenant shell, the OpenAPI reference, and a demo page that uses a webcam for sandbox tests. | Next.js (App Router), React, TypeScript, Tailwind |
| Edge, API gateway, security | TLS, web application firewall, load balancing, request size caps and gzip, a request id on every call. | AWS ALB and WAF (Option A1); Azure Application Gateway with WAF (Option A2); Nginx (Option B) |
| Authentication and authorisation | API-key check for terminals (hash, cache); password plus second factor for administrators; role and tenant scope on every call. | SHA-256 key hashes, TOTP, short-lived tokens |
| Application services | The device API, the console API, a worker, a scheduler and a command-line tool, built from shared libraries. | Python 3.12, FastAPI, Pydantic, SQLAlchemy 2 |
| AI and ML layer | Detector, gate, embedder and live-person models in one library with one bounded thread pool. | ONNX Runtime (CPU), OpenCV, NumPy |
| Event bus and async messaging | A job queue for bulk enrolment, exports and retention; audit rows are written in the same transaction as the check so none is lost. | Redis-based queue behind a port; outbox |
| Data layer | Tenants, employees, templates, keys, logs and usage in PostgreSQL; vectors in `pgvector`; limits and nonces in Redis. | PostgreSQL 16, `pgvector` HNSW, Redis 7, Alembic |
| Platform, DevOps, observability | Containers, pipelines, secrets, metrics, logs and alerts. | Docker, Jenkins (alt. GitHub Actions), Prometheus, OpenTelemetry |

## 5. Detailed Component View

This is the engineering-grade view. Use it for sprint scoping, integration and security review. The nine layers are those of section 4; italic notes name the pattern of each layer.

<!-- diagram: H05 | Component view in bands -->
```bands
title: FDAPI components
band: Presentation - token-based, role-scoped menus | blue | cols=3
tile: Platform shell | tenants, usage, platform users
tile: Tenant shell | sites, employees, keys, policy, logs
tile: Auth pages | login, second factor
connector
band: Edge - TLS, WAF, size caps | grey | cols=3
tile: Gateway | ALB or Nginx, health targets
tile: Request middleware | request id, gzip in, gzip out
tile: Rate limiter | per key per minute, Redis
connector
band: Auth - key hash and cache, step-up MFA | purple | cols=3
tile: access library | key, session, tenant filter
tile: accounts library | users, roles, MFA, sessions
tile: api_keys library | create, hash, verify, revoke
connector
band: App services - modular monolith, thin routers | green | cols=4
tile: recognition_api | enrol, verify, identify, liveness
tile: admin_api | tenants, sites, keys, policy, usage
tile: worker | bulk enrol, export, re-embed
tile: scheduler | retention, roll-up, alerts
connector
band: Domain libraries - ports and services | green | cols=4
tile: tenants, sites, policy | M001, M002
tile: employees, privacy | M003, M008
tile: recognition, liveness, presence_gate | M004 to M006
tile: usage, telemetry, audit | M007
connector
band: ML layer - ONNX, one bounded pool | pink | cols=4
tile: Detector | YuNet, 5-point landmarks
tile: Pose and size gate | solvePnP, face ratio
tile: Embedder | AuraFace-v1, cosine
tile: Live-person | MiniFASNet pair, burst, nonce
connector
band: Messaging - queue behind a port, outbox | amber | cols=2
tile: job_queue port | Redis-based
tile: Outbox | audit with the check
connector
band: Data - tenant column, RLS, HNSW | blue | cols=4
tile: PostgreSQL | tables, Alembic
tile: pgvector | HNSW, cosine
tile: Redis | cache, nonces
tile: Object store | exports, backups
connector
band: Platform - containers, IaC, metrics | grey | cols=3
tile: Containers | models pre-baked
tile: Pipeline | build, scan, promote
tile: Observability | metrics, traces, logs
```

<!-- diagram: H06 | Component arrows -->
```mermaid
flowchart TD
  subgraph Apps
    RA[recognition_api]
    AA[admin_api]
    WK[worker]
    SC[scheduler]
  end
  subgraph Libs
    PL[pipeline]
    AC[access]
    DM[domain libraries]
    ML[ml_runtime]
    DB[database]
  end
  RA --> PL
  RA --> AC
  AA --> DM
  AA --> AC
  WK --> PL
  SC --> DM
  PL --> DM
  PL --> ML
  DM --> DB
```

### 5.1 Reading the detailed view

- Each layer has a pattern banner; the tile sub-line names the technology or the rule.
- The five deployable units are applications; the libraries are shared code in four layers (base, technical, domain, application core) as in Project Structure v0.2.
- `pipeline` is the one place that joins the domain libraries into a check; routers only call it.
- Section 5.2 links each service to where it is unpacked.

### 5.2 How modules show up in this view

| Service | Dominant concern | Where it lives |
|---|---|---|
| recognition_api | Real-time checks within the speed target; stateless | §8 Architecture Style Decision · §15 Non-Functional Requirements |
| admin_api | Tenant and user administration; strong sign-in | §11 Auth & Security Design · §14 Multi-Tenancy & Data Isolation |
| worker | Slow work away from the request | §13 Integration Architecture · §19 Data Architecture |
| scheduler | Retention, usage roll-up, allowance alerts | §15 Non-Functional Requirements · §19 Data Architecture |
| ml_runtime | Models, one bounded thread pool, swappable back-ends | §9 Technology Stack · §12 AI Layer Architecture |
| access | Who is calling and what they may do | §11 Auth & Security Design · §14 Multi-Tenancy & Data Isolation |

### 5.3 Services list

| # | Application service (deployable unit) | What it does | Serves modules | Talks to | Runs as / scaling |
|---|---|---|---|---|---|
| S1 | recognition_api | Device-facing API: enrol, verify, identify, live-person, challenge, key and telemetry calls | M003 to M006, M009 | PostgreSQL, Redis, ml_runtime | 2 instances, scale 2 to 6 on CPU and request rate |
| S2 | admin_api | Console API: tenants, users, sites, keys, policy, employees, usage, logs, reports | M001, M002, M007, M008 | PostgreSQL, Redis, queue | 2 instances, scale on CPU |
| S3 | worker | Bulk photo enrolment, report export, template re-embedding, deletion jobs | M003, M007, M008 | queue, PostgreSQL, ml_runtime | 1 to 3 instances, scale on queue length |
| S4 | scheduler | Clock-driven jobs (below) | M001, M007, M008 | PostgreSQL, queue | 1 instance with a lock |
| S5 | control_panel | Command-line tools: load first data, create first administrator, rotate keys | M001, M011 | PostgreSQL | run on demand |
| S6 | console | Next.js administrator console | M001, M002, M003, M007, M008 | admin_api | 2 instances behind the gateway |

| # | Background job / scheduler | Trigger | What it does | Queue | On failure |
|---|---|---|---|---|---|
| J1 | log_retention | daily 02:00 IST | Deletes check logs older than 3 months (cloud) or the agreed on-premise period (OI-004) | none | retry next day; alert |
| J2 | usage_rollup | hourly | Counts checks per tenant, day and month for metering | none | re-run for the hour |
| J3 | allowance_alert | daily | Warns a tenant near its monthly allowance | notifications | retry; log |
| J4 | bulk_enrol | on upload | Enrols many photos with quality checks, reports per photo | job queue | per-photo error list; retry failed only |
| J5 | report_export | on request | Builds CSV or PDF reports into object storage | job queue | retry twice; tell the user |
| J6 | template_reembed | on model change | Creates a new template version for each employee where source photos are kept | job queue | resumable; old version stays valid |
| J7 | deletion_executor | on request | Removes an employee's templates and records, writes a deletion record | job queue | retry; escalate after 3 failures |

| # | Platform (hosting) service | Used for | Environment(s) | Who pays / provides |
|---|---|---|---|---|
| P1 | Container runtime | all units | all | host (vendor for SaaS, customer for on-premise) |
| P2 | Managed PostgreSQL with pgvector | templates, logs, tables | all | host |
| P3 | Managed Redis | cache, limits, nonces, queue | all | host |
| P4 | Object storage | exports, backups, model bundle | test, production | host |
| P5 | Secrets and key service | secrets, encryption keys | all | host |
| P6 | Metrics and log stack | monitoring and alerts | all | host |

| # | External system | Owner | Used for | Interface (see §13) |
|---|---|---|---|---|
| X1 | ABC biometric terminal | ABC | sends photos, receives the result | INT-01 |
| X2 | ABC attendance system | ABC | records attendance from the result | INT-02 |
| X3 | Identity provider (optional) | ABC | single sign-on for administrators | INT-03 |
| X4 | E-mail service | host | invitations, alerts, reports | INT-04 |

### 5.4 Module-to-service matrix

`P` = primary owner, `U` = uses.

| Module | recognition_api | admin_api | worker | scheduler | console | ml_runtime | access |
|---|---|---|---|---|---|---|---|
| M001 Platform and Tenant Management | - | P | - | U | U | - | U |
| M002 Tenant Workspace Administration | U | P | - | - | U | - | U |
| M003 Employee Enrollment | U | U | P | - | U | U | U |
| M004 Recognition | P | - | - | - | - | U | U |
| M005 Live-Person Checks | U | - | - | - | - | P | U |
| M006 Presence Gate | P | - | - | - | - | U | U |
| M007 Audit, Monitoring and Reporting | U | U | U | P | U | - | U |
| M008 Privacy and Data Protection | U | U | U | U | U | - | U |
| M009 Integration (REST API) | U | - | - | - | - | - | P |
| M010 End-User Web Applications | - | - | - | - | - | - | - |
| M011 Deployment and Tenancy Models | U | U | U | U | U | - | U |
| M012 Non-Functional Requirements | U | U | U | U | - | U | - |

M010 is Phase 2 and has no owner yet; M011 and M012 are owned by the platform and have no single service, so `access` and the platform are shown as the nearest owner.

### 5.5 API groups and conventions

- Style: REST over HTTPS, JSON bodies, versioned under `/v1`, OpenAPI 3 published for each API.
- Images: base64 in JSON, gzip request bodies accepted, 50 MB cap; multi-photo bursts in one request.
- Envelope: `{request_id, outcome, data, error{code, message}}`; stable rejection codes (FR-033).
- Errors: 4xx for the caller, 5xx for the service; quality errors return a coded body, never a bare 500.
- Pagination: `limit` and an opaque cursor; filters by site, group, outcome, time.
- Idempotency: an `Idempotency-Key` header on enrolment and bulk calls.
- Auth: `X-API-Key` for the device API; a short-lived token in an HTTP-only cookie for the console API.

| API group | Base path | Typical operations | Main consumers |
|---|---|---|---|
| Faces | `/v1/faces` | enrol, verify, identify, list, delete | terminals, enrolment tools |
| Liveness | `/v1/liveness`, `/v1/sessions/challenge` | standalone check, issue a challenge | terminals |
| Keys | `/v1/api-keys` | list, create, revoke | tenant console |
| Telemetry | `/v1/telemetry` | summary, series, parameters, evaluations, logs (graphs and tables of section 20) | tenant console |
| Tenants | `/admin/v1/tenants` | onboard, suspend, limits | platform console |
| Workspace | `/admin/v1/sites`, `/policy`, `/users`, `/employees` | sites, strictness, users, employees | tenant console |
| Reports | `/admin/v1/reports` | request and fetch exports | tenant console |
| Health | `/health/live`, `/health/ready`, `/metrics` | probes and scraping | platform |

The call-by-call outline, reply shape and reason codes are in Annex D (see 1.4).

### 5.6 Main request flows

**Sign-in (administrator)**
1. The console posts username and password to `admin_api`.
2. `accounts` checks the password hash and the lock state.
3. The console asks for the second code; `accounts` verifies it.
4. `admin_api` issues a 15-minute token and a rotating refresh token in HTTP-only cookies; the role decides the menu.

**One check (identify, burst of 3 photos)**
1. The terminal calls `POST /v1/sessions/challenge`; Redis holds a single-use nonce.
2. The terminal sends 3 photos and the nonce to `/v1/faces/identify`.
3. `access` checks the key, the rate limit and the tenant; `pipeline` decodes the photos in the pool.
4. The presence gate and the burst live-person check run; a failure returns a coded rejection.
5. The sharpest frame is embedded; `pgvector` returns the nearest templates of the group; the policy threshold decides.
6. The result is returned; the audit row and the usage count are written with the check.

**Bulk enrolment (job)**
1. An administrator uploads photos in the console; `admin_api` stores them briefly and queues J4.
2. The worker runs the quality check and embeds each photo, writing templates.
3. The worker writes a per-photo result list and removes the source photos.
4. The console shows progress and the error list.

**Right-to-delete (integration call)**
1. A tenant administrator (or the integrator, with an administrator-scope key) requests deletion of an employee.
2. `privacy` queues J7; the worker deletes templates and records and writes a deletion record.
3. The console shows the deletion record; the audit trail keeps the fact, not the face.

## 6. Architecture Style & Patterns View

For architecture review, security review and to justify technology choices.

**Actors:** Platform Super Admin · Tenant Admin · Terminal · Integrator

<!-- diagram: H07 | Architecture style in bands -->
```bands
title: FDAPI architecture style
band: Presentation tier - one console, two shells | blue | cols=3
tile: Console | feature-first, thin routes
tile: Platform shell | route group
tile: Tenant shell | route group
connector
band: Edge and gateway - gateway offloading | grey | cols=3
tile: WAF and TLS | edge protection
tile: Load balancer | health checks
tile: Size and rate caps | protect the engine
connector
band: Application tier - modular monolith | green | cols=4
tile: recognition_api | stateless
tile: admin_api | RBAC scoped
tile: worker | queue-driven
tile: scheduler | single leader
connector
band: ML tier - ports and adapters | pink | cols=3
tile: ml_runtime | one bounded pool
tile: Model ports | swap back-ends
tile: Fakes for tests | no models in unit tests
connector
band: Data tier - repository, tenant filter | blue | cols=3
tile: PostgreSQL | RLS as safety net
tile: pgvector | HNSW
tile: Redis | cache aside
connector
band: Platform - containers, immutable images | grey | cols=3
tile: Same image everywhere | SaaS, on-premise, preview
tile: Observability | metrics and traces
tile: IaC | repeatable setup
```

### 6.1 What this view tells you that the others do not

| Architectural choice | What the diagram makes explicit |
|---|---|
| Modular monolith, not microservices | One code base, layers enforced by a checker; units differ only in what they start |
| Stateless recognition path | Any instance serves any request; no sticky sessions |
| ML behind ports | A model can change without touching callers; unit tests run without models |
| Two APIs, two sign-in paths | Terminals and administrators have different callers, risk and scaling |
| One image, three delivery shapes | SaaS, on-premise and preview differ in configuration, not code |

### 6.2 Design patterns visible in this view

| Tier | Patterns applied |
|---|---|
| Presentation | Backend for frontend, route-group shells |
| Edge | Gateway offloading, rate limiting |
| Application | Modular monolith, thin controller, service layer, pipeline |
| ML | Ports and adapters, strategy (back-end factory), bulkhead (bounded pool) |
| Data | Repository, row-level security, outbox |
| Platform | Immutable image, health probes, 12-factor configuration |

### 6.3 The 3-Tier Module Pattern

Not applicable - FDAPI is a modular monolith organised by libraries in four layers, not by M1, M2 and M3 service tiers. When a unit must be split out, the forcing functions are below.

| Service to extract | Forcing function |
|---|---|
| ml_runtime as its own service | GPU nodes needed by recognition only, or model load time hurting API restarts |
| worker | bulk jobs starve request latency on shared instances |
| usage metering | a billing system needs its own store and release cycle |

## 7. Deployment View

**Option A1: AWS · Region: ap-south-1 (Mumbai) · Option A2: Azure · Region: Central India (Pune) · Account: vendor production account (placeholder)**

[S] FDAPI is cloud-agnostic by design: it ships as containers plus a managed PostgreSQL, Redis and object store. The diagrams in this section show AWS (Option A1), chosen first because it offers an Indian region (data stays in India, FR-039), managed PostgreSQL with `pgvector`, and a path to the customer's own AWS account. [S] **Azure (Option A2)** offers the same in Central India, with its own Indian region pair, and is mapped service by service in 7.1 and drawn in 7.6.2; the customer may already hold an Azure agreement. Both run the same containers and the same settings; only the surrounding services change. The provider and region are assumed and are G.5-04. Step-by-step set-up guides for both are in `Docs/AWS-Cloud-Deployment/`; neither has been run in a cloud account yet.

Scope note: network layout, autoscaling rules, security-group rules, multi-region and disaster-recovery topology are deliberately outside this view and listed in 7.3.

<!-- diagram: H08 | Deployment view on AWS -->
```bands
title: FDAPI on AWS Mumbai
band: 1. Users, edge, API | grey | cols=4
tile: Route 53 | DNS
tile: CloudFront | console assets
tile: AWS WAF | edge rules
tile: Application Load Balancer | TLS, health targets
connector
band: 2. Compute - container cluster | green | cols=4
tile: recognition_api tasks | ECS Fargate, 4 vCPU
tile: admin_api tasks | ECS Fargate, 1 vCPU
tile: console tasks | ECS Fargate, 0.5 vCPU
tile: worker tasks | ECS Fargate, 2 vCPU
connector
band: 3. Async, events, scheduling | amber | cols=3
tile: Redis queue | ElastiCache
tile: EventBridge Scheduler | triggers the scheduler task
tile: SES | e-mail
connector
band: 4. Data layer - encrypted with KMS | blue | cols=3
tile: RDS PostgreSQL 16 | pgvector, Multi-AZ
tile: ElastiCache Redis 7 | cache, limits, nonces
tile: S3 | exports, model bundle, backups
connector
band: 5. Observability, security, platform | purple | cols=4
tile: CloudWatch | logs, metrics, alarms
tile: Secrets Manager | secrets
tile: KMS | keys
tile: ECR and Terraform | images, infrastructure
caption: Vendor icons, if used, come from the official AWS icon pack, unchanged.
```

<!-- diagram: H09 | Deployment arrows -->
```mermaid
flowchart LR
  U[Terminals and console] --> WAF[WAF and ALB]
  WAF --> RA[recognition_api tasks]
  WAF --> AA[admin_api tasks]
  AA --> DB[(RDS PostgreSQL)]
  RA --> DB
  RA --> RC[(ElastiCache Redis)]
  AA --> RC
  RC --> WK[worker tasks]
  WK --> DB
  WK --> S3[(S3)]
  EB[EventBridge] --> SC[scheduler task]
  SC --> DB
```

### 7.1 Service mapping (HLD layer to cloud service, AWS and Azure)

| HLD layer | Component | Cloud service (AWS, A1) | Rationale and trade-offs | [S] Azure equivalent (A2) |
|---|---|---|---|---|
| Edge | DNS, TLS | Route 53, ACM | managed certificates | Azure DNS, Key Vault certificate |
| Edge | Web firewall | AWS WAF | rate and pattern rules; on-premise uses ModSecurity | Application Gateway WAF |
| Edge | Load balancer | Application Load Balancer | health-checked targets; Nginx on-premise | Application Gateway v2 |
| Edge | Console assets | CloudFront | caches static files only | Front Door or Azure CDN (optional) |
| Compute | recognition_api, admin_api, console, worker | ECS on Fargate | no servers to patch; EKS is the alternative if the customer standardises on Kubernetes | Azure Container Apps (AKS if the customer standardises on Kubernetes) |
| Compute | scheduler | EventBridge Scheduler starting one task | a single run at a time; avoids a leader election | Container Apps scheduled job |
| Compute | ML inference | same Fargate tasks, CPU | meets FR-043 on CPU; GPU nodes (g4dn on ECS or EKS) only if a GPU claim is needed | same Container Apps, CPU (GPU workload profile only if a GPU claim is needed) |
| Async | Queue | ElastiCache Redis (queue port) | one fewer service; SQS is the managed alternative | Azure Managed Redis or Azure Cache for Redis (queue port) |
| Async | E-mail | Amazon SES | invitations, alerts, reports | Office 365 SMTP or Azure Communication Services |
| Data | Database | RDS PostgreSQL 16 with pgvector, Multi-AZ | managed backups, point-in-time recovery; self-hosted needs Patroni | Azure Database for PostgreSQL flexible server 16 with the vector extension, zone-redundant |
| Data | Cache | ElastiCache for Redis | key cache, limits, nonces | Azure Managed Redis or Azure Cache for Redis, TLS only |
| Data | Files | S3 | exports, model bundle, backups | Blob Storage |
| Security | Secrets | Secrets Manager | no secrets in images | Key Vault |
| Security | Encryption keys | KMS | disk and backup encryption | Key Vault keys |
| Platform | Images | ECR | scanned on push | Azure Container Registry |
| Platform | Infrastructure as code | Terraform | repeatable environments | Terraform or Bicep |
| Platform | Logs and metrics | CloudWatch, Prometheus exporters | alarms; Grafana optional | Azure Monitor, Log Analytics, Prometheus exporters |

### 7.2 Serverless choices

[S] Long-running and model-holding services stay on containers because a model takes seconds to load and cold starts would break the latency target. Serverless is used only where it fits: **EventBridge Scheduler** starts the scheduler task; **S3 events** may trigger an export notification. Modal-style serverless GPU is not used for the request path (see 7.6.5).

### 7.3 Deliberately not in this view

- **Network zones and security groups** - decided in the infrastructure plan.
- **Autoscaling rules** - tuned after the load test (section 15.3).
- **Multi-region and disaster recovery** - basic recovery only (7.10); a second region is an extra if the customer needs it.
- **Cost model** - priced in the estimate, not here.
- **Customer-account hosting** - same design, different account; not drawn separately.

### 7.4 How this view evolves

| When | What is added |
|---|---|
| Proof of concept hardened | recognition_api, Redis, PostgreSQL on a preview host |
| Console and tenancy | admin_api, console, worker, scheduler, SES |
| Pilot at the customer | Multi-AZ, WAF rules, alarms, backup tests |
| General availability | autoscaling tuned, second option (on-premise bundle) released |
| Phase 2 web apps | more console shells or a new front-end app |

### 7.5 Flow diagrams

<!-- diagram: F01 | Flow of one check -->
```tierflow
title: One identify check
tiers: Client | Edge | Compute | Async and events | Data store
node: t | Terminal | tier=1 | row=1
node: lb | Load balancer | tier=2 | row=1
node: ra | recognition_api | tier=3 | row=1
node: ml | ml_runtime | tier=3 | row=2
node: rd | Redis 7 | tier=5 | row=1
node: db | PostgreSQL pgvector | tier=5 | row=2
edge: t -> lb | 1
edge: lb -> ra | 2
edge: ra -> rd | 3
edge: ra -> ml | 4
edge: ra -> db | 5
caption: 1 photos and nonce in. 2 routed to an instance. 3 key, limit and nonce checked. 4 gate, live-person, embed in the pool. 5 nearest templates found; audit and usage written.
```

<!-- diagram: F02 | Flow of a queued job -->
```tierflow
title: Bulk enrolment job
tiers: Client | Edge | Compute | Async and events | Data store
node: c | Console | tier=1 | row=1
node: aa | admin_api | tier=3 | row=1
node: q | Job queue | tier=4 | row=1
node: wk | worker | tier=3 | row=2
node: db | PostgreSQL | tier=5 | row=1
node: s3 | Object store | tier=5 | row=2
edge: c -> aa | 1
edge: aa -> q | 2
edge: q -> wk | 3
edge: wk -> db | 4
edge: wk -> s3 | 5
caption: 1 upload. 2 job queued. 3 worker takes it. 4 templates and results written. 5 error list stored.
```

### 7.6 Hosting options

#### 7.6.1 Option A1 - cloud-hosted on AWS (Mumbai)

Chosen as the primary option: the FRD requires a data centre in India, many tenants side by side, and scaling from about 2 instances to 6 to 8 for the rush (FR-039).

<!-- diagram: H10 | Option A1 network view -->
```bands
title: Option A1 - AWS network zones
band: Public zone | grey | cols=3
tile: Route 53 and WAF | internet edge
tile: ALB | public subnets, two zones
tile: NAT | outbound only
connector
band: Private application zone | green | cols=3
tile: ECS tasks | recognition_api, admin_api, console, worker
tile: Scheduler task | started by EventBridge
tile: Model bundle | baked into the image
connector
band: Private data zone | blue | cols=3
tile: RDS PostgreSQL | Multi-AZ
tile: ElastiCache Redis | replica
tile: S3 endpoint | private access
caption: Only the load balancer is public; data stores accept traffic from the application zone only.
```

#### 7.6.2 Option A2 - cloud-hosted on Azure (Central India)

[S] The same containers on Azure, for a customer or a vendor that already works in Azure. The Indian regions are Central India (Pune) and South India (Chennai); backups can be copied to the pair region. Open points to prove on a first build (not yet run): the managed Redis product and its TLS port, the route from the Application Gateway into a private Container Apps environment, and whether the database administrator may create the platform role that skips row-level security.

<!-- diagram: H10b | Option A2 network view -->
```bands
title: Option A2 - Azure network zones
band: Public zone | grey | cols=3
tile: Azure DNS and WAF | internet edge
tile: Application Gateway | gateway subnet, zone redundant
tile: NAT gateway | outbound only
connector
band: Private application zone | green | cols=3
tile: Container Apps | recognition_api, admin_api, console, worker
tile: Scheduled job | Container Apps job
tile: Model bundle | baked into the image
connector
band: Private data zone | blue | cols=3
tile: PostgreSQL flexible server | zone redundant
tile: Managed Redis | TLS only
tile: Blob Storage | private endpoint
caption: Only the gateway is public; data stores accept traffic from the application zone only.
```

#### 7.6.3 Option B - on-premise

For customers that keep face data in their own building (FR-040). One reference server: 8 cores, 16 GB memory, optional GPU, running the same containers.

<!-- diagram: H11 | Option B network view -->
```bands
title: Option B - customer server room
band: Customer network | grey | cols=3
tile: Reverse proxy | Nginx, TLS
tile: Terminals | on the customer LAN
tile: Admin PCs | console in a browser
connector
band: One server, Docker Compose or k3s | green | cols=4
tile: recognition_api | container
tile: admin_api | container
tile: worker and scheduler | containers
tile: console | container
connector
band: Local data | blue | cols=3
tile: PostgreSQL pgvector | local disk, encrypted
tile: Redis | local
tile: Backup target | customer storage
caption: No outside connection is needed; updates arrive as a signed bundle file the customer installs.
```

#### 7.6.4 Comparison of the options

| Topic | Option A1 (AWS Mumbai) | [S] Option A2 (Azure Central India) | Option B (on-premise) | Contract status |
|---|---|---|---|---|
| Compute | ECS Fargate, scaling 2 to 6 or 8 instances | Container Apps, scaling 2 to 6 or 8 replicas | One 8-core server; add a second for availability | Not contracted |
| Database | RDS PostgreSQL 16 Multi-AZ with pgvector | PostgreSQL flexible server 16 zone-redundant with pgvector | PostgreSQL 16 with pgvector, HA with Patroni if required | Not contracted |
| Files | S3 | Blob Storage | local disk or MinIO | Not contracted |
| Load balancer / WAF | ALB, WAF | Application Gateway, WAF | Nginx, ModSecurity | Not contracted |
| Queue and cache | ElastiCache Redis | Managed Redis (Azure Managed Redis or Azure Cache for Redis) | Redis | Not contracted |
| E-mail | SES | Office 365 SMTP or Azure Communication Services | the customer's mail relay | Not contracted |
| Monitoring | CloudWatch, Prometheus | Azure Monitor, Prometheus | Prometheus, Grafana, Loki | Not contracted |
| Backup | RDS automated backups and PITR; S3 copies | automated backups and point-in-time restore; Blob copies, optionally to the pair region | customer's backup tool; scripts provided | [S] |
| Connectivity | internet or VPN to terminals | internet or VPN to terminals | customer LAN | Open (Q-011, OI-002) |
| Who provides and operates | vendor | vendor | customer, with vendor support | to confirm |
| Effect on NFR | availability from Multi-AZ | availability from zone redundancy | availability depends on the customer's setup | to confirm |
| Effect on cost and plan | usage-based hosting cost carried by the vendor | usage-based hosting cost carried by the vendor | hardware and operations carried by the customer | to confirm |

#### 7.6.5 Where Railway and Modal fit

Deepmindz can use Railway, Modal, AWS and Azure. This is how each is used in this plan.

| Platform | Fits | Does not fit | Use in this plan |
|---|---|---|---|
| **AWS** | Production for ABC: Indian region, managed PostgreSQL with pgvector, WAF, KMS, VPC, Multi-AZ, a path to the customer's own account | More set-up work than a developer platform | **Option A1: production and the reference load test** |
| **Azure** | [S] Production alternative to AWS: Indian regions, managed PostgreSQL with pgvector, WAF, Key Vault, zone redundancy, a path to a customer Azure subscription | Not yet built or measured; the Redis product and the gateway route need a first run | **Option A2: production alternative, same images** |
| **Railway** | Fast previews: containers, managed PostgreSQL and Redis from a repository, low cost, quick to share a demo | No private link to a customer network, limited region and compliance controls, thinner high availability | **Development and demo previews** from the same images; not for customer production data |
| **Modal** | Short, bursty compute and GPU on demand with per-second billing, ideal for large benchmark sweeps and GPU throughput tests | Cold starts and a model load of seconds fit a real-time gate badly; no managed PostgreSQL; cannot be used on-premise | **Burst benchmark runs** (15.3) and optional bulk re-embedding; **not** the request path |

### 7.7 Environments

| Environment | Purpose | Data | Integrations connected | Sizing | Access |
|---|---|---|---|---|---|
| Developer | build and unit test | synthetic | none | laptop, Docker Compose | developers |
| Preview | demos, early speed numbers | synthetic, one demo tenant | none | Railway small CPUs | team, customer on invitation |
| Test / UAT | acceptance, accuracy and load tests | customer test set under agreement | customer terminal sandbox | AWS or Azure, 50% of production | team, customer testers |
| Production | live service | live tenants | customer terminals | AWS Option A1, Azure Option A2, or on-premise | operations; administrators of each tenant |
| Training | [S] not planned | - | - | - | Not required - the sandbox tenant serves this |

### 7.8 Connectivity to client and external systems

| From | To | Route | Protocol and port family | Who sets it up | Lead-time risk |
|---|---|---|---|---|---|
| ABC terminal | FDAPI device API | internet with TLS, or VPN | HTTPS 443 | ABC (device), vendor (endpoint) | medium: device unknown (OI-002) |
| FDAPI | ABC attendance system | the terminal passes the result on; or webhook over HTTPS | HTTPS 443 | ABC | depends on OI-002 |
| Administrators | console | internet with TLS | HTTPS 443 | vendor | low |
| FDAPI | identity provider (optional) | internet | OIDC or SAML | ABC | depends on the customer's answer |
| FDAPI | e-mail service | managed | SMTP or API | vendor | low |

### 7.9 CI/CD and release flow

- [S] **Standard:** Jenkins ; alternative GitHub Actions (switch if the code is hosted on GitHub and the customer has no Jenkins).
- **Branches:** trunk with short-lived feature branches and pull requests; release tags.
- **Pipeline:**
  1. lint, type check, structure check (`make check`), header check;
  2. unit and API tests with fake model ports;
  3. build images, scan images and packages, produce a software bill of materials;
  4. run migrations on a clean database and on a copy of the previous version;
  5. deploy to preview or test;
  6. smoke, accuracy and load jobs on a schedule (section 15.3);
  7. promote to production after approval.
- **Migrations:** Alembic, forward-only, run before the new version starts; no data loss without a written note.
- **Rollback:** previous image tag; schema changes are additive for one release so rollback works.
- **Hosting of code and handover:** the customer repository if contracted; otherwise the vendor's, handed over at acceptance.

### 7.10 Backup, restore and monitoring

| Item | [S] Basic setting | Notes |
|---|---|---|
| Database backup | daily snapshot kept 7 days; point-in-time recovery 7 days | RPO 15 minutes |
| Object storage | versioning on; lifecycle to remove exports after 30 days | - |
| Restore test | once a quarter, and before go-live | RTO 4 hours |
| Logs | application logs 30 days; check logs 3 months (cloud) | per FR-023 |
| Metrics | latency per stage, errors, queue length, CPU, memory, spoof counters | Prometheus format; the tenant's own figures are drawn on the dashboard (section 20) |
| Alerts | error rate, p95 above 250 ms, queue backlog, database storage, failed jobs, certificate expiry | e-mail to the operations list |

Availability target: 99.5% a month for the device API, support hours business days. The customer's own figures are asked in Q-017 and replace these.

### 7.11 Indicative sizing

**Basis.** 300,000 images a month (section 15.3): 100,000 checks of 3 photos (base case) up to 300,000 checks of 3 photos (safe case); planning peak 10 to 15 checks a second; up to 10,000 enrolled employees to start; 3-month log retention. Indicative only; final sizes come from the load test.

| Service | Production (Option A1, AWS) | Test | Preview |
|---|---|---|---|
| recognition_api | 2 tasks of 4 vCPU, 8 GB; scale to 6 | 1 task of 4 vCPU | 1 small container |
| admin_api | 2 tasks of 1 vCPU, 2 GB | 1 task | 1 small container |
| console | 2 tasks of 0.5 vCPU, 1 GB | 1 task | 1 small container |
| worker | 1 task of 2 vCPU, 4 GB; scale to 3 on queue | 1 task | shared |
| PostgreSQL | db.m6g.large (2 vCPU, 8 GB), Multi-AZ, 100 GB | db.t4g.medium | managed small |
| Redis | cache.t4g.small, one replica | cache.t4g.micro | managed small |
| Storage growth | about 0.3 GB a month of check logs; templates 2 KB each | - | - |

[S] On Azure (Option A2) the same sizes apply: two replicas of 4 vCPU and 8 GB for recognition_api, PostgreSQL flexible server General Purpose with 2 vCores (about the same as db.m6g.large), a small managed Redis, and for one virtual machine a D4s_v5 (4 vCPU, 16 GB) to start or a D8s_v5 (8 vCPU, 32 GB); Azure prices are not estimated here.

One 8-core server is expected to sustain 15 to 25 checks a second (FR-042.2), so two tasks cover the peak with headroom in both volume readings. How these sizes were reached, and what happens as volume grows, is in Annex F (see 1.4).

## 8. Architecture Style Decision

**Options evaluated**

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| Monolith | simplest to build and run; one deployable | the device API and the console would scale and fail together | Partial use |
| 3-Tier | familiar; clear UI, service and data tiers | says little about modules or the ML layer | Considered |
| Microservices | independent scaling and release per service | heavy operations for a small team and one domain; network hops on a latency-critical path | Rejected |
| Serverless | no idle cost; scales to zero | model load time and cold starts break the latency target; no on-premise equivalent | Used for schedules only |
| Event-Driven | decouples slow work | adds moving parts where the check is synchronous | Used for queued jobs |
| Hybrid | combines the fitting parts | needs clear boundaries | Chosen |

**Chosen style** A modular monolith, shipped as separate deployable units, with an event-driven path for slow jobs.

**Rationale**
- One domain of twelve modules and a team that can hold one code base in layers; a checker enforces the layers.
- The recognition path is synchronous and latency-critical (p95 under 250 ms), so network hops are kept out of it.
- Peak load is modest (10 to 15 checks a second); one 8-core instance carries it, so scaling is by identical instances.
- SaaS and on-premise must come from the same product (FR-040.3), which favours containers over a cloud-only design.
- The device API and the console API have different callers, sign-in and scaling, so they are separate units of the same code base.

**Not chosen** Microservices, because nothing forces independent release or isolation yet (forcing functions in 6.3). Serverless for the request path, because loading models takes seconds. A separate ML service is not split out for the same reason; it is a library with a port and can move later.

## 9. Technology Stack

**Layer map**
- **Presentation** Next.js 14 (App Router), React 18, TypeScript, Tailwind CSS; the look follows the ABC brand tokens in one place.
- **Edge** AWS ALB and WAF with CloudFront for assets (Option A1); Azure Application Gateway with WAF (Option A2); Nginx and ModSecurity (Option B).
- [S] **Auth** SHA-256 hashed API keys with Redis cache; password hashing with Argon2id; TOTP second factor; short-lived tokens in HTTP-only cookies .
- **App services** Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic; `uv` with a lock file.
- **AI (ML)** ONNX Runtime 1.21 (CPU, optional CUDA), OpenCV 4.11 headless, NumPy; YuNet, AuraFace-v1 (512-D), MiniFASNetV2 and V1SE (see 12.1).
- [S] **Event / messaging** Redis 7 queue behind a port (RQ or Arq ); transactional outbox for audit rows.
- **Data** PostgreSQL 16, `pgvector` 0.8 with HNSW and iterative scans, Redis 7, S3-compatible object storage.
- **DevOps / platform** Docker, Terraform, Jenkins (alternative GitHub Actions), Prometheus client, OpenTelemetry, CloudWatch.
- [S] **Integrations** REST and OpenAPI 3; optional webhook; OIDC or SAML for single sign-on if asked .
- **Testing** pytest (unit, API), Playwright (console end to end), k6 or Locust (load), an accuracy harness (section 15.3).

### 9.1 Supporting libraries

| Purpose | Library / tool | Used in | Notes |
|---|---|---|---|
| Web framework | FastAPI, Uvicorn | recognition_api, admin_api | async routes; blocking work in a pool |
| Validation | Pydantic v2, pydantic-settings | all apps, `config/` | typed settings |
| Database | SQLAlchemy 2, psycopg 3, pgvector | `libs/database`, repositories | tool use confined by rule B5 |
| Migrations | Alembic | `migrations/` | forward-only |
| Image and models | OpenCV headless, ONNX Runtime, NumPy, Pillow | `libs/ml_runtime` only | rule B16 |
| Cache and limits | redis-py | `libs/cache` | key cache, RPM, nonces |
| Queue | [S] RQ or Arq | `libs/queues` | behind a port |
| Passwords and MFA | argon2-cffi, pyotp | `libs/accounts` | [S]  |
| Metrics | prometheus-client, OpenTelemetry | `libs/observability` | per-stage histograms |
| Reports | [S] openpyxl, reportlab | worker | CSV, XLSX, PDF |
| Console data | TanStack Query, Zod | console | typed API client |
| Testing | pytest, httpx, Playwright, k6 | tests | fakes for model ports |

### 9.2 Differences from the contract stack

Not applicable - there is no contract stack; differences from the team's earlier work are in G.4.

## 10. Design Patterns Catalogue

**Catalogue**
- **Ports and adapters (hexagonal):** `ml_runtime`, `queues`, `cache`, repositories - keeps models and tools swappable and tests fast.
- **Strategy with a factory:** model back-ends chosen from settings (rule B18) - lets a model change without caller changes.
- **Pipeline:** `pipeline` library runs gate, live-person, embed, match, decide, count, record in one place.
- **Repository:** one folder per entity with a contract and a database version - tests use in-memory fakes.
- **Tenant filter plus row-level security:** every query carries the tenant; PostgreSQL enforces it again.
- **Thin controller, service layer:** routers validate and call; rules live in services.
- **Gateway offloading:** TLS, size caps, rate limits at the edge.
- **Rate limiting (token window):** per key per minute in Redis.
- **Bulkhead:** one bounded pool for image work so a slow image cannot starve the API.
- **Outbox:** audit and usage rows are written in the check's transaction.
- **Cache aside:** key lookups cached in Redis with a short time to live.
- **Single-use nonce (challenge):** replay protection for live-person bursts.
- **Idempotency key:** safe retries on enrolment and bulk calls.
- **Scheduler with a lock:** one run of each clock job.

## 11. Auth & Security Design

[S] **Identity sources** Terminals and integrators: API keys issued per tenant. Administrators: local accounts (username, password, second factor) held by FDAPI; single sign-on with the customer's identity provider is optional and depends on the customer's answer (Q-IAM-01 in Appendix C).

**Token spec**
- [S] Device API: `X-API-Key: <key_id>.<secret>`; only a SHA-256 hash of the full key is stored; the key shows once at creation; a revoked key is refused within the cache time (60 s , immediate on revoke by cache delete).
- [S] Console: access token 15 minutes; refresh token rotating, 8 hours ; HTTP-only, secure, same-site cookies; the session ends after 15 minutes without activity and an account locks after 5 wrong attempts (FRD assumption CQ-02).

**MFA** Required for both administrator roles at every sign-in: a TOTP code from an authenticator app; no text-message code and no recovery codes in Phase 1 (decision L-D4); a locked-out administrator is reset by another administrator (the customer's preferred method is asked in Q-012).

**RBAC**

| Role | Scope | May do |
|---|---|---|
| Platform Super Admin | all tenants | onboard, suspend, set limits, see platform usage, manage platform users |
| Tenant Admin | one tenant | sites, employees and photos, keys, strictness, logs, usage, reports, deletion |
| Terminal / integrator key | one tenant, one scope (device or administrator) | enrol, verify, identify, liveness; key calls need an administrator-scope key |

Permissions are Action x Resource x Scope; the tenant comes from the credential, never from the request body.

**Sensitive data**
- A face template is personal biometric data. Images are processed in memory and not stored (FR-028); only the template and its quality figures are kept.
- In transit: TLS 1.2 or higher. At rest: database and backup encryption with KMS keys (Option A1) or Key Vault keys (Option A2) or disk encryption (Option B).
- A template is stored as a plaintext vector so the index can search it; protection is encryption at rest, row-level security, least-privilege database roles and audit. Application-level encryption of the vector is not possible without breaking search - recorded as decision G.1-03.
- Right-to-delete removes templates and records and writes a deletion record (FR-027). Consent, retention and a deletion certificate form the DPDP roadmap (FR-030, OI-003).
- Audit: every check and every administrator action is recorded; logs held 3 months (cloud); who may read them is a tenant-administrator right.

[S] **Session and password policy** Minimum 12 characters, Argon2id, no reuse of the last 5, lock after 5 failures ; the customer may replace these (Q-IAM-02).

**Secure-coding controls**

| Risk area | Control | Where it lives |
|---|---|---|
| Injection | parameterised queries only; no string-built SQL | repositories |
| Broken access control | tenant filter and role check in `access`; row-level security | `libs/access`, database |
| Authentication | Argon2id, TOTP, lockout, rotating refresh | `libs/accounts` |
| Cryptographic failures | TLS, KMS, hashed keys, no secrets in images | config, platform |
| Security misconfiguration | settings only from `config/`; image scan; no default keys outside the sandbox tenant | `config/`, pipeline |
| Vulnerable components | dependency and image scan; software bill of materials | pipeline |
| Logging failures | request id, audit record per action, no biometric data in logs | middleware, `audit` |
| Resource abuse | size caps, per-key rate limits, bounded pool | gateway, `cache`, `ml_runtime` |
| Spoofing of the biometric | multi-photo burst, nonce, optional infrared (section 15.3) | `liveness` |

A fuller treatment of roles, threats, keys, privacy, deletion and incident response is in Annex G (see 1.4).

**Security items outside the scope**
- Not required - a penetration test is not part of the build price; ABC is asked in Q-018 (and in Q-SEC-01 of Appendix C) and a test is priced separately if wanted.
- Deferred - certification (ISO 27001, SOC 2) is not claimed; compliance work follows the DPDP roadmap.

## 12. AI Layer Architecture

**Applicable** Yes. This is a machine-learning layer for faces, not a language-model layer. Chatbot, retrieval and prompt components do not apply.

**Components**

| Component | Purpose | Model / method | Notes |
|---|---|---|---|
| Image decode | base64 or bytes to a bounded image | OpenCV | size cap; runs in the pool |
| Detector and landmarks | find faces, 5 landmarks | YuNet (MIT) | background faces ignored |
| Presence gate | close, centred, facing the camera | `solvePnP` pose, size ratio | per-site thresholds |
| Aligner and embedder | 112 x 112 crop to a 512-D vector | AuraFace-v1 (Apache-2.0) | L2-normalised; cosine |
| Live-person, single photo | passive check | MiniFASNetV2 + V1SE ensemble (Apache-2.0) | Tier 1 |
| Live-person, burst | three photos | passive ensemble plus optical flow, static-replay and glare checks, single-use nonce | Tier 2, recommended |
| Infrared hook | second sensor | rule on the infrared frame | Tier 3, depends on the device |
| Vector search | nearest templates in a group | `pgvector` HNSW, cosine | iterative scan with a tenant and group filter |
| Model manager | load, warm up, version | `ml_runtime`, factory | models baked into the image |

**Safety controls**
- Every stored template carries `embed_model_version`; a model change creates a new version, never an in-place edit (12.1).
- Images are never written to disk or logs; only quality figures and scores are kept.
- Thresholds (match and live-person) are per-site policy values with documented defaults and are validated on the customer's pictures (section 15.3).
- A model is added only after the licence rule in the rule in 12.1.
- Fallbacks: if the burst is unavailable the single-photo tier is used and the result says which tier ran; a missing infrared frame never blocks the check.

### 12.1 Computer-vision models and where they are covered

This section is the model card (12.4 gives the order in which the components are called). The stack line is in section 9 (AI layer), the components in the table above, the live-person design in 12.2, all parameters in 12.3, accuracy targets in 15 and how they are proved in 15.3.

| # | Stage | Task | Model or method | Input and output | Size | Licence (as published) | Runs on |
|---|---|---|---|---|---|---|---|
| 1 | Detect | find faces and 5 landmarks (eyes, nose, mouth corners) | YuNet `face_detection_yunet_2023mar.onnx` | image to boxes, landmarks, confidence | under 1 MB | MIT | CPU |
| 2 | Presence gate | size, position, head pose, sharpness, brightness | geometry on the 5 landmarks: `solvePnP` head pose, no neural model | landmarks to yaw, pitch, roll and ratios | none | OpenCV (Apache-2.0) | CPU |
| 3 | Embed | turn an aligned 112 x 112 face into a template | AuraFace-v1 `glintr100.onnx` (ResNet-100) | face crop to a 512-number vector, length 1 | about 250 MB | Apache-2.0 | CPU, GPU optional |
| 4 | Live-person, one photo | real person or printed photo or screen | MiniFASNetV2 `MiniFASNetV2.onnx` (crop 2.7x) plus MiniFASNetV1SE `MiniFASNetV1SE.onnx` (crop 4.0x) | face crop to real and spoof scores | about 2 MB each | Apache-2.0 | CPU |
| 5 | Live-person, burst | movement and consistency across 3 photos | OpenCV dense optical flow (Farneback), frame difference, landmark movement, screen-glare and colour response, no neural model | 3 photos to motion signals | none | OpenCV (Apache-2.0) | CPU |
| 6 | Live-person, infrared | flat surface under an infrared camera | contrast rule on the infrared face | infrared image to pass or fail | none | own code | CPU |
| 7 | Match | nearest templates | `pgvector` HNSW index, cosine similarity | vector to ranked matches | index in the database | PostgreSQL licence | database |

How a model is chosen: it must allow commercial use and delivery inside a customer's own package; run on CPU at the speeds in 15; sit behind a port so it can be swapped without touching callers; have its accuracy measured on the customer's pictures; and be baked into the container so on-premise starts offline. Every stored template carries the model version, so a model change creates a new template version and never edits an old one.

Considered and not chosen: Haar cascade and MTCNN detectors (less accurate and heavier than YuNet), VGGFace and FaceNet in TensorFlow/Keras (heavy runtime, research-trained weights, and a fixed-list classifier cannot add new employees without retraining), and face toolkits whose pre-trained weights carry non-commercial terms. A stronger commercial live-person model can replace stage 4 behind the same port if the attack tests ask for it (G.1-05). The licence statements are our reading of the published terms and are confirmed in legal review (G.5-10).

### 12.2 Live-person design

**What is being defended against** a printed photo, a photo or video on a phone or tablet screen, a held-up card, a frozen or replayed frame, and an image injected without a real camera. A 3D mask is in scope only if the customer asks for it (Q-SEC-01); the infrared tier helps against flat attacks only.

**Layers.** Each layer adds evidence; the result says which tier ran.

| Layer | Evidence | Tier |
|---|---|---|
| 1 Per-photo appearance | two models score each photo as real or spoof; the burst uses all photos and a majority vote | 1 and 2 |
| 2 Movement across the burst | frame-to-frame pixel change (a frozen frame fails), optical flow of the face against the ring around it (a handheld flat photo moves as one rigid sheet), small landmark movement (a real head shows depth), screen glare | 2 |
| 3 Single-use challenge | the terminal first asks for a challenge that lives 45 seconds and can be used once, which stops replay of a recorded burst; an optional screen-colour flash is recorded and its skin-colour response is measured | 2 |
| 4 Infrared | a second camera sensor: a real face has depth-dependent contrast, a flat print or screen does not | 3 |

**Tiers offered to the terminal** (one contract): Tier 2 burst of 3 photos in about 300 ms (recommended); Tier 1 single photo for terminals that cannot burst (weaker, so the result is marked); Tier 3 adds an infrared image when the device has one.

**Decision rules for the burst, in order** (the first rule that fires decides; every refusal has a code and a message for the person):

| # | Rule | Deepmindz standard | Reason code |
|---|---|---|---|
| 1 | Frozen or duplicated frames: largest pixel change inside the face is below | 0.45 | `STATIC_REPLAY_DETECTED` |
| 2 | Appearance: mean real score below 0.58, or any single photo below 0.42, or fewer than half the photos labelled real | 0.58 / 0.42 / half | `SPOOF_DETECTED_MULTI_FRAME_PAD` |
| 3 | Flat rigid motion: face and its surround move in lockstep (rigidity at or above 0.88, face flow speed at or above 1.2) and mean score below 0.85 | 0.88 / 1.2 / 0.85 | `PLANAR_MOTION_SPOOF_DETECTED` |
| 4 | Borderline score (0.58 to 0.78), almost no landmark movement (below 0.0022) and glare above 0.08 | as stated | `BORDERLINE_LOW_MOTION_SPOOF` |
| 5 | Screen glare: mean score below 0.72 and glare above 0.14 | 0.72 / 0.14 | `SCREEN_GLARE_SPOOF_SUSPECTED` |
| 6 | None of the above | - | `LIVE_MULTI_FRAME_VERIFIED` or, with a challenge, `LIVE_CHALLENGE_FLOW_VERIFIED` |

Single photo: real label and score at or above 0.58 (`LIVE_PASSIVE_VERIFIED`, else `SPOOF_DETECTED_PASSIVE_PAD`). Infrared: contrast at or above 14 and mean brightness between 20 and 245, else `IR_FLAT_SURFACE_SPOOF`; a failed infrared check overrides a pass.

Note: the screen-colour flash response is measured and returned but is not yet part of the pass or fail decision. Whether to use it is decided after the attack tests (section 15.3).

**What is returned** the tier used, the score, the reason code, a message for the person, the model version, whether the challenge was verified, and the signals behind the decision, so an administrator can see why a check was refused.

### 12.3 Parameters

All values are defaults from the proof of concept. They are held as settings, can be set per site where noted (FR-009, FR-043), and are calibrated on the customer's pictures before go-live (15.3). Nothing here is a promise until it is measured.

**Recognition**

| Parameter | Deepmindz standard | What it controls |
|---|---|---|
| Match threshold (cosine similarity) | 0.42 | higher refuses more wrong people but also more right ones; set per site; chosen from the FAR and FRR curve |
| Template size | 512 numbers | fixed by the model; stored as `vector(512)` |
| Model threads | 4 for the embedder, 2 for live-person | CPU use per instance |

**Presence gate (who may be checked)**

| Parameter | Deepmindz standard | What it controls |
|---|---|---|
| Detector confidence | 0.72 | how sure the detector must be that it sees a face |
| Minimum face height | 18% of the frame (20% at enrolment) and at least 80 pixels | refuses people who are too far away |
| Centre zone | face centre within 32% of the frame centre | refuses faces at the edge |
| Head pose | yaw 22, pitch 22, roll 20 degrees | refuses faces turned away |
| Per-tenant limits (R133) | face height, centre offset, yaw, pitch and roll can be set for one tenant (12.8) | a tenant that has set none gets the figures above (the gate profile of the call). The console form shows the catalogue standard of each limit: face height 20 percent, centre 25 percent, yaw 25, pitch 20, roll 20 degrees |
| Foreground dominance | main face at least 1.8 times the next face in area | ignores people walking behind; otherwise `MULTIPLE_FOREGROUND_FACES` |
| Enrolment: second face | refused if its area is 20% or more of the main face | one person only when enrolling (`MULTIPLE_FACES`) |

**Picture quality**

| Parameter | Deepmindz standard | What it controls |
|---|---|---|
| Sharpness | 30 for a check, 45 for enrolment | blurred photos refused (`TOO_BLURRY`) |
| Brightness | 38 to 225 | too dark or too bright refused |
| Largest image side and body | capped; 50 MB request limit; gzip accepted | protects the service |

**Live-person**: the pass mark of a tenant may go down to the platform floor, 0.45 (setting `FDAPI_POLICY_LIVENESS_FLOOR_PCT`, 12.8); the thresholds of 12.2 (0.58, 0.42, 0.45, 0.88, 1.2, 0.85, 0.78, 0.0022, 0.72, 0.14, 0.08), challenge life 45 seconds, infrared contrast 14.

**Service limits**: requests per minute per key 600; key cache 60 seconds; challenge life 45 seconds; bulk upload 500 photos (FRD assumption CQ-01).

**Quality reason codes returned to the caller**: `NO_FACE`, `MULTIPLE_FACES`, `MULTIPLE_FOREGROUND_FACES`, `ROAMING_TOO_FAR`, `FACE_OFF_CENTER`, pose and sharpness and brightness refusals, and the live-person codes of 12.2.

### 12.4 Sequence of the computer-vision pipeline

This is the order in which the components of this section are called for one 1:N identify check with a burst of 3 photos. The numbers in the table are the numbers on Figure F03. All of it runs inside the stateless `recognition_api`; image work runs in the one bounded pool of `ml_runtime`.

<!-- diagram: F03 | Sequence of the computer-vision pipeline -->
```tierflow
title: Computer-vision pipeline, one identify check
tiers: Terminal | Access | Pipeline | ML models | Data and cache
node: t | Terminal | tier=1 | row=1
node: gw | Gateway and key check | tier=2 | row=1
node: rd | Redis | tier=5 | row=1
node: pl | Pipeline | tier=3 | row=3
node: det | Detector YuNet and gate | tier=4 | row=1
node: lv | Live-person check MiniFASNet pair and flow | tier=4 | row=2
node: em | Embedder AuraFace-v1 | tier=4 | row=3
node: db | pgvector HNSW | tier=5 | row=2
node: lg | PostgreSQL audit and usage | tier=5 | row=4
edge: t -> gw | 1
edge: gw -> rd | 3
edge: gw -> pl | 4
edge: pl -> det | 5
edge: pl -> lv | 8
edge: pl -> em | 12
edge: pl -> db | 13
edge: pl -> lg | 15
caption: 1 to 3 challenge and request checked (key, limit, single-use challenge). 4 decode. 5 and 6 detect and presence gate. 7 sharpest photo chosen. 8 to 11 live-person decision. 12 align and embed. 13 nearest templates. 14 threshold decision. 15 record, count and reply.
```


Figure F04 shows the same 15 steps one by one, each with the model or tool it uses.

<!-- diagram: F04 | The 15 steps with their models -->
```bands
title: The 15 steps and the model used in each
band: Request and access | purple | cols=3
tile: 1. Challenge issued | Redis 7, one-time id, 45 s
tile: 2. Request checked | API key, tenant, rate limit
tile: 3. Challenge consumed | Redis 7, works once
connector
band: Prepare the photos | blue | cols=4
tile: 4. Decode | OpenCV 4.11, size cap
tile: 5. Detect faces | YuNet 2023mar, 5 landmarks
tile: 6. Presence gate | OpenCV solvePnP head pose
tile: 7. Pick best photo | sharpness, Laplacian
connector
band: Is it a live person | pink | cols=4
tile: 8. Score each photo | MiniFASNetV2 + V1SE
tile: 9. Burst analysis | OpenCV Farneback flow
tile: 10. Infrared check | contrast rule, optional
tile: 11. Live decision | rules 1 to 5, section 12.2
connector
band: Recognise | green | cols=3
tile: 12. Align and embed | AuraFace-v1, 512-D
tile: 13. Search | pgvector 0.8 HNSW, cosine
tile: 14. Decide | match threshold, 0.42
connector
band: Record | grey | cols=2
tile: 15. Record and reply | PostgreSQL 16, Prometheus
tile: Stops early | a refusal at 2 to 6 or 11 ends the check
caption: A refusal at steps 2 to 6 or at 11 ends the check with a reason code; no template is computed for a spoof.
```

Reading Figure F04 by group:

| Group | Steps and models |
|---|---|
| Request and access | 1 Challenge issued, 2 Request checked, 3 Challenge consumed (Redis 7, API key, rate limit) |
| Prepare the photos | 4 Decode (OpenCV 4.11), 5 Detect faces (**YuNet 2023mar**, 5 landmarks), 6 Presence gate (OpenCV `solvePnP`), 7 Pick best photo (sharpness) |
| Is it a live person | 8 Score each photo (**MiniFASNetV2 + V1SE**), 9 Burst analysis (OpenCV Farneback optical flow), 10 Infrared check, 11 Live decision (rules of section 12.2) |
| Recognise | 12 Align and embed (**AuraFace-v1**, 512 numbers), 13 Search (**pgvector 0.8 HNSW**), 14 Decide (threshold 0.42) |
| Record | 15 Record and reply (PostgreSQL 16, Prometheus), plus a note that a refusal at steps 2 to 6 or 11 stops the check |

| # | Step | Component and model | What happens | Output or stop condition |
|---|---|---|---|---|
| 1 | Challenge issued | `access`; Redis 7 | before capture the terminal asks for a challenge; a one-time `challenge_id` is kept for 45 seconds | `challenge_id` |
| 2 | Request received | gateway; `access` (API key, tenant, rate limit) | the terminal sends 3 photos and the `challenge_id`; size, gzip, API key, tenant, scope and rate limit are checked | 401, 403 or 429 stops here |
| 3 | Challenge consumed | `access`; Redis 7 | the challenge is read and deleted in one step, so it works once; a recorded burst cannot be replayed | `INVALID_OR_REPLAYED_CHALLENGE` |
| 4 | Decode | image decode, OpenCV 4.11, in the pool | base64 photos become images with a longest-side cap; an infrared image is decoded if sent | `INVALID_IMAGE` |
| 5 | Detect | detector YuNet `face_detection_yunet_2023mar.onnx` | each photo gets its faces, a confidence and 5 landmarks | `NO_FACE` |
| 6 | Presence gate | gate: OpenCV `solvePnP` head pose, no neural model | per photo, the main face must be large, central, facing the camera, sharp and well lit; faces behind it are ignored | a coded refusal such as `ROAMING_TOO_FAR` or `TOO_BLURRY`; no live-person or recognition work is done |
| 7 | Pick the best photo | `pipeline`: sharpness (Laplacian variance) | the sharpest photo is chosen for matching | index of the best photo |
| 8 | Live-person, per photo | MiniFASNetV2 `MiniFASNetV2.onnx` (crop 2.7x) and MiniFASNetV1SE `MiniFASNetV1SE.onnx` (crop 4.0x) | each photo is cropped at two scales and scored real or spoof | real score per photo |
| 9 | Live-person, burst | burst analyser: OpenCV Farneback optical flow, no neural model | frozen frames, rigid flat motion, lack of depth and screen glare are checked across the photos | rules 1 to 5 of 12.2 |
| 10 | Infrared (if sent) | infrared contrast rule, no neural model | a flat print or screen has low contrast | `IR_FLAT_SURFACE_SPOOF` overrides a pass |
| 11 | Live-person decision | live-person service: decision rules of 12.2 | scores and signals become one result: tier, score, reason code | a spoof stops the check; no template is computed for it |
| 12 | Align and embed | embedder AuraFace-v1 `glintr100.onnx`, ResNet-100, version `auraface-v1-r100-512d` | the best photo is cropped to 112 x 112 from the landmarks and turned into a 512-number vector of length 1 | the live template |
| 13 | Search | `pgvector` 0.8 HNSW index, PostgreSQL 16 | the nearest templates of the tenant's group are found by cosine similarity | best match and candidates |
| 14 | Decide | `pipeline` and site policy | the best similarity is compared with the site's match threshold (default 0.42) | matched or not matched |
| 15 | Record and reply | `audit`, `usage`; PostgreSQL 16, Prometheus metrics | the log row (outcome, scores, tier, signals, stage timings), the usage count and the metrics are written; the reply is sent | result to the terminal |

The recorded stage times are decode, detect and gate, live-person, embed and vector search; together about 104 ms on CPU for this check (FR-043.5). Live-person comes before embedding on purpose, so no template work is spent on a spoof.

**The other calls use the same sequence with changes**

| Call | Change |
|---|---|
| Verify (1:1) | step 13 loads the named employee's template and compares it directly; an unknown employee gives `USER_NOT_ENROLLED` |
| Enrol | a stricter gate (larger, sharper face; only one face); step 13 stores the template with its model version and quality figures instead of searching |
| Live-person only | stops after step 11 |
| Camera preview guidance | runs steps 4 to 6 only, logs nothing, and returns a hint such as "step closer" |
| Single photo | step 9 is skipped and the result is marked as the weaker tier |

### 12.5 Dashboard

The graphs and tables of the dashboards, including the measured figures (FAR, FRR, APCER, BPCER) that come from the evaluation runs of 15.3, are designed in section 20.

### 12.6 Strengthened live-person and enrolment checks (change request CR-FDAPI-0001, releases R103 to R106)

Four additions found by comparing the service with another face-check design. None changes a stored table except one new search query; none keeps a photo.

| Check | What it does | Where it sits | Setting (environment name) |
|---|---|---|---|
| 3D head pose (R103) | Fits the five face landmarks to a standard head shape (OpenCV `solvePnP`) and returns yaw, pitch and roll. Falls back to the earlier eye-and-nose estimate if the fit fails | Presence gate (head angles) and the head-turn challenge; the model runtime | `FDAPI_MODEL_HEAD_POSE_METHOD` (`pnp` or `landmarks`) |
| Low-light relief (R104) | Brightens a dark face crop (gamma and local contrast) before the live-person model reads it; in the burst decision a dark picture lowers the pass mark a little (never below the platform floor) and never raises a pass | Live-person model service and the burst decision policy | `FDAPI_LIVENESS_LOW_LIGHT_*` |
| Duplicate-face guard (R105) | Before storing a new face, asks the search for the closest active face of **another** employee of the same tenant in any group; at or above the threshold the enrolment is refused with `DUPLICATE_FACE_DETECTED`. The reply never names the other person; a new photo of the same employee is never a duplicate. Off in stand-in mode | Enrolment pipeline; vector search repository (`nearest_other`, uses the HNSW index) | `FDAPI_RECOGNITION_DUPLICATE_*` |
| Head-turn challenge (R106) | When a burst is plainly a face but not clear enough, the reply is `HEAD_TURN_CHALLENGE_REQUIRED` with a one-time token, a direction and a time limit. The terminal sends a new burst to `POST /v1/faces/challenge-complete`; the whole check runs again on those photos, so identity and liveness come from the new photos only | Burst decision policy, challenge and check services (`libs/liveness`), turn store (Redis, `libs/cache`), pipeline `complete` | `FDAPI_LIVENESS_HEAD_TURN_*` |

Privacy rules of the challenge: the stored record holds only the tenant, call, group, user, direction, number of results and threshold, with a time-to-live; no photo and no face record. The token is random, single-use (read and delete in one step) and bound to its tenant. A different person in the new burst is refused by a same-person check inside the burst. Turn direction is the person's own side on an unmirrored picture.

Open points: a flat photo turned in front of the camera could fake a yaw change; the planar-motion rule and the single-photo model are the defence and must be calibrated on ABC's pictures (action A5, pending). The duplicate threshold 0.52 is a default until tuned on ABC's pictures; on-by-default was decided by the owner (E.4).

### 12.7 Further live-person, search and operations additions (change request CR-FDAPI-0002, releases R108 to R113)

| Release | Addition | Where | Setting |
|---|---|---|---|
| R108 | Ambiguous-match flag on identify: A match whose second-best face is almost as close is now flagged `ambiguous_match: true`, so the terminal can ask for a second look. The flag names nobody; the runner-up is shown only to an administrator-scope key, as before. | EPIC-API-02 | `FDAPI_RECOGNITION_AMBIGUOUS_MARGIN` (0.04; 0 = off) |
| R109 | Richer burst signals: border movement and screen pattern: Two new signals join the burst check. The ring ratio compares the movement inside the face area with the band just outside it: a held photo or phone moves with its border, a real head moves against a still background. The pattern strength measures a repeating pattern in the face area (the pixel grid of a screen photographed again). New rules 6 and 7 use them, only on a burst whose score is not clearly real, and reuse the existing reason codes. | EPIC-API-03 | `FDAPI_LIVENESS_SURROUND_RULES_ENABLED`, `RULE6_*`, `RULE7_*` |
| R110 | Genuine and attack benchmark: the trial runner: `scripts/benchmark_pictures.py` runs the real models over a folder of test pictures and writes the two-column scores file that the evaluation command already stores, so the Accuracy page and its CSV export can show FAR, FRR, APCER and BPCER for ABC's pictures the day they arrive. Tried on four real pictures of the owner (two passed the gate). | EPIC-TEN-10 | none (script) |
| R111 | Database backup and restore test: `scripts/deploy/backup_db.sh` makes a checked, optionally encrypted dump with a row-count manifest and removes copies older than the set days; `restore_test.sh` restores it into a throwaway PostgreSQL 16 and compares the counts. The runbook `BACKUP-RESTORE.md` has the rules (India-hosted, outside the project, encryption, deletion when retention ends) and the real restore steps. | EPIC-API-08 | `BACKUP_*` environment of the script |
| R112 | Identify every face of one photo: `POST /v1/faces/identify-multi` takes one photo and a group, cuts out every usable face and puts each through the normal single identify check (live person, gate, search), so a doorway or group photo gives one answer per face. A refused face is an entry with its reason code, not an error. It is off unless the platform owner switches it on (a group photo is a different use of the service), never asks a face for a head turn, shows no candidate list and counts and logs every checked face as one check. | EPIC-API-02 | `FDAPI_RECOGNITION_MULTI_FACE_ENABLED` (off), `_MAX` 8, `_MARGIN` |
| R113 | Extra metrics and the one-server setup script: Three new Prometheus figures help tune the limits: `fdapi_roaming_refusals_total{code}` (presence-gate refusals), the spoof counter now has a `tier` label (single, burst, infrared) and `fdapi_head_turn_challenges_total{event}` (asked, failed). `scripts/deploy/server_setup.sh` prepares a single on-premise server: checks Docker, adds swap as root, writes a private `.env.deploy` with fresh random secrets (never overwriting one), makes the certificates and prints the start commands; it starts nothing, opens no port and installs no tunnel. | EPIC-API-06, EPIC-API-08 | none (counters; script flags) |

| R114 | Nose parallax (affine fit of the eye and mouth points, nose residual) and a real flash-colour check (the colours are in the challenge id, which starts with `fl-`; the face's tint toward each colour is read): rules 8 and 9 of the burst check | EPIC-API-03 | `FDAPI_LIVENESS_PARALLAX_*`, `RULE8_*`, `FLASH_CHECK_ENABLED`, `RULE9_*` |
| R115 | Setup script flags `--install-docker`, `--swap-gb`, `--tunnel`, each opt-in | EPIC-API-08 | script flags |

Identify now returns `ambiguous_match` (additive). `POST /v1/faces/identify-multi` is an extra route of the recognition API, off unless the platform owner switches it on; each face counts as one check and a refused face is an entry of the reply, never a head-turn request. No photo, crop or embedding is stored by any of these additions. The backup script writes only to a folder outside the project on the hosting server (India). Open points: the new burst rules and the ambiguity margin are defaults not tuned on ABC pictures (A5, pending); group-photo identify, backup restore and the server setup script have not been run on the production server.

### 12.8 Photo-quality limits per tenant and a lower live-person floor (change request CR-FDAPI-0003, release R133)

**Why.** The customer tested with 558 phone photos. 30.6 percent were refused at enrolment, mostly for head tilt, face too far, a live-face score below the pass mark and an off-centre face. The analysis of the original photos (`Docs/reports/CUSTOMER-FEEDBACK-ANALYSIS-2026-12-23.md`) showed that a tenant could hold only four values and could not set the face height in percent, the distance from the centre, or each head angle on its own.

**Nine values per tenant.** The four older values stay (match line, live-person pass mark, smallest face in pixels, one head angle). Five new whole-number parameters join the parameter catalogue (EPIC-PLT-05). Their ranges equal the ranges of the group limits (R122, R125).

| Parameter | Standard | Range | What it controls |
|---|---|---|---|
| `min_face_height_percent` | 20 | 5 to 60 | smallest face height, percent of the picture height |
| `max_centre_offset_percent` | 25 | 10 to 50 | largest distance of the face centre from the picture centre, percent |
| `max_yaw_deg` | 25 | 5 to 45 | head turned left or right |
| `max_pitch_deg` | 20 | 5 to 45 | head nodded up or down |
| `max_roll_deg` | 20 | 5 to 45 | head tilted to a shoulder |

**Request and approval.** The flow is the one of the four older values: the tenant Administrator asks with one reason, the platform administrator approves or sets the value directly, and every step is recorded. A value outside its range stops the request. A tenant Viewer, a platform person without the approval right and a device key cannot change a value; the tenant always comes from the session or the key.

**Where the limits are read.** The photo gate of enrol, verify and identify, and the frame guide (`inspect-frame`), read the limits in this order: the platform standard, then the tenant's saved values, then the limits of the calling group (R125). A per-axis tenant limit overrides the single head angle and may loosen it. A tenant with no saved limit gets exactly the earlier behaviour. The gate order and the reason codes do not change.

**Live-person floor.** The lowest pass mark a tenant may ask for was 0.58; it is now a platform setting, `FDAPI_POLICY_LIVENESS_FLOOR_PCT` (default 45 hundredths, allowed 30 to 58, read at start). The default pass mark stays 0.58. The floor is not a console value. A lower pass mark is the only change that can raise false accepts, so it is set per tenant, and for the customer only after their stranger and fake-photo test.

**Console.** The Match Strictness and Policy page shows nine fields in two sections ("Matching and the live-person check" and "Photo quality limits"), with ranges, waiting requests and errors. The button "Fill in the values for photos from phones" fills the form with the phone values (match line 0.50, live-person pass mark 0.50, smallest face 60 px, head angle 35, face height 15 percent, centre 35 percent, yaw 35, pitch 35, roll 25); nothing is sent until the Administrator asks for approval. The platform parameter pages know the five new keys.

**Contract.** Additive: `GET /admin/v1/policy` returns nine values, nine defaults and nine ranges; `/admin/v1/parameters` and `/admin/v1/parameter-requests` accept the five new `key` values; the lowest accepted `liveness_threshold_pct` is 45. No device-API request or reply changes.

**Requirements and stories.** FR-021.7, FR-021.8, FR-021.9, FR-017.12, FR-009.5, FR-045.4 (FRD addendum v0.13); US-TEN06-020, US-TEN06-021, US-API04-020, US-API03-030, US-PLT05-030, US-SEC01-030.

## 13. Integration Architecture

FDAPI has two integration points of its own, both at the customer's side, and two supporting ones.

4 integration points · 2 inbound · 2 outbound · 3 awaiting client input

### 13.1 Integration principles

- One versioned REST contract for every caller; no direct database access by anyone.
- An adapter for each customer system so its changes do not reach the core.
- Idempotent writes; a retry never creates a second enrolment or a second count.
- Protect the engine: size caps, rate limits and a bounded pool at the door.
- Fail visibly: a coded rejection, never a silent drop.
- FDAPI is the source of truth for templates and checks; the customer's system is the source for attendance.

### 13.2 Integration point catalogue

| ID | System | Direction | Purpose | Data | Trigger / frequency | Protocol | Requirement refs | Status / open query |
|---|---|---|---|---|---|---|---|---|
| INT-01 | ABC biometric terminal | In (photos), out (result) | check a person | 3 photos, optional employee ID; result, reason code, score | each person at the gate | HTTPS REST | FR-034, FR-014 to FR-016 | Open: OI-002 |
| INT-02 | ABC attendance system | Outside FDAPI, or webhook out | record attendance | employee ID, time, result | after each matched check | via terminal, or HTTPS webhook | FR-034 | Open: OI-002 |
| INT-03 | Identity provider | In | optional single sign-on | identity claims | at sign-in | OIDC or SAML | FR-005, FR-006 | Open: Q-IAM-01 |
| INT-04 | E-mail service | Out | invitations, alerts, reports | messages | on events | SMTP or API | FR-001, FR-023 | Provider by host |

### 13.3 Interface designs

#### INT-01 Terminal to FDAPI

**Purpose** Let a terminal ask "who is this" or "is this employee" with a live-person check.

**Flow**
1. The terminal requests a challenge (single-use, short life).
2. The terminal captures a 3-photo burst and posts it with the nonce.
3. FDAPI checks the key, the gate and the live-person burst, matches, and replies.
4. The terminal acts on the result and passes the employee ID to the attendance system.

<!-- diagram: H12 | Terminal interface -->
```mermaid
flowchart LR
  T[Terminal] -->|1 challenge| A[recognition_api]
  T -->|2 photos and nonce| A
  A -->|3 result| T
  T -->|4 employee ID| HR[Attendance system]
```

**Data exchanged** Request: base64 photos (gzip allowed), nonce, group, optional employee ID. Reply: outcome, reason code, matched employee ID and name, similarity, liveness tier and score, stage timings.

**New in v0.11** A reply `HEAD_TURN_CHALLENGE_REQUIRED` carries a one-time token; the terminal then calls `POST /v1/faces/challenge-complete` with the token and a new burst (see 12.6).

**Limits of scope** FDAPI returns the result; attendance, shifts and late marks stay in the customer's system.

**Client inputs needed** Terminal make and model, photos per check, connection method, whether it can run the dwell rule (OI-002, Q-002, Q-008).

#### INT-02 Result to the attendance system

**Purpose** Give the customer's system the result. Two ways: the terminal passes it on, or FDAPI posts a webhook.

**Flow** 1. A check ends matched. 2. FDAPI queues a webhook with the employee ID and time. 3. The worker posts it, signed. 4. A failure is retried with a back-off and kept in a delivery log.

**Client inputs needed** Which way ABC prefers (Q-009); the webhook address and secret.

### 13.4 Error handling and recovery

Governing rule: degrade the experience, never the record.

| Failure | What the system does | What the user sees | Recovery |
|---|---|---|---|
| Face not found, too many faces, blurred, dark | coded quality error, no template written | a message and the code | retake the photo |
| Live-person check fails | `LIVENESS_FAILED` with the signals | refused with a reason | retry; investigate repeated failures |
| Key invalid, revoked or over its limit | 401 or 429 with a retry hint | an error code | fix the key or wait |
| Database unavailable | 503; no partial write | service busy | automatic after recovery; alert |
| Redis unavailable | key lookups go to the database; limits and nonces fail closed for the burst tier | slower, or single-photo tier only | restore Redis |
| Queue backlog | jobs wait; API unaffected | job shows "queued" | add worker instances |
| Webhook fails | retried with back-off, then flagged | none for the person | operator replays from the delivery log |

### 13.5 Monitoring and reconciliation

- A webhook delivery log per tenant: sent, failed, retried.
- Job logs for each queued job, with counts in and out.
- Usage counts compared daily against raw check rows; a mismatch raises an alert.
- Alerts go to the operations mailing list; a tenant administrator sees its own failures in the console.

### 13.6 Integration security and responsibilities

Network first (TLS, allow-lists or VPN where the customer wants), then application (key, scope, rate limit). Least-privilege keys: a terminal key cannot call administrator routes. Secrets live in the secret service, never in images or the repository.

| Item | Client provides | Vendor provides |
|---|---|---|
| Terminal | device, its configuration, network route | API, keys, integration guide, sandbox |
| Attendance system | its endpoint and test system | webhook, delivery log |
| Identity provider | metadata, test accounts | OIDC or SAML connector |
| Test pictures | golden set, attack set under agreement | validation report |

## 14. Multi-Tenancy & Data Isolation

**Applicable** Yes. Flat tenants: a tenant has sites and groups, no sub-tenants (FRD).

**Model** Pooled: one database, shared tables, with a tenant column on every table. A customer that must have its own data stays on Option B (on-premise), which is a single-tenant instance of the same product.

**Isolation layers**
- **Identity:** the tenant is read from the credential (key or session), never from the request body.
- **Application:** every repository query adds the tenant; a structure check forbids queries without it.
- **Database:** row-level security on every tenant table, set from a per-transaction setting, as the safety net.
- **Vector search:** the tenant and group filter applies to the HNSW query with iterative scans; very small groups use an exact scan. Search never crosses tenants.
- **Cache:** every Redis key starts with the tenant.
- **Storage:** object paths start with the tenant; exports are signed and short-lived.
- **Limits:** per-tenant request limits, monthly allowance and feature switches (M001).
- **Logs and metrics:** tenant id on every row; a tenant sees only its own.

## 15. Non-Functional Requirements

**Targets**
- [S] **Availability:** 99.5% a month for the device API in the cloud option , to be replaced by the customer's figure (Q-017).
- **Performance:** about 32 ms live check, 61 ms 1:1, 104 ms 1:N with 3 photos on CPU (proof of concept); p95 under 250 ms; no server errors in the load test (FR-043).
- **Accuracy:** FAR below 0.01%, FRR below 1.5%; APCER below 2 to 5% on the burst; BPCER below 2%, validated on the customer's pictures (FR-043, 15.3).
- **Scalability:** 300,000 images a month; peak 10 to 15 checks a second; 15 to 25 checks a second per 8-core server; stateless instances (FR-042).
- **Security:** tenant isolation by filter and row-level security; TLS 1.2+; hashed keys; second factor for administrators.
- **Privacy:** images not stored; right-to-delete; DPDP roadmap (FR-027 to FR-030).
- **Audit and retention:** every check and admin action logged; 3 months in the cloud option (FR-023); on-premise period open (OI-004).
- [S] **RPO and RTO:** 15 minutes and 4 hours .
- [S] **Accessibility:** console meets WCAG 2.1 AA .
- **Observability:** per-stage latency, errors, spoof counters, request id on every call (FR-024).
- [S] **Maintainability:** structure checker at 0 findings; unit tests on every library ; accuracy and load runs per release.

### 15.1 Design approach per target

| Quality attribute | Target (source) | How the design meets it | How it is checked |
|---|---|---|---|
| Latency | p95 under 250 ms (FR-043) | CPU ONNX, bounded pool, vector index, stateless instances | load test, stage timings |
| Throughput | 15 to 25 per 8-core (FR-042) | scale out by instance; no shared session | ramp and peak runs |
| Accuracy | FAR, FRR (FR-043) | strong embedder, per-site threshold, calibration on customer data | accuracy run |
| Spoof resistance | APCER, BPCER (FR-043) | burst, nonce, gate, optional infrared | attack run |
| Tenant isolation | no cross-tenant read | filter plus row-level security | security tests, cross-tenant test |
| Availability | [S] 99.5% | two instances, Multi-AZ database, health checks | failure run |
| Recoverability | [S] RPO 15 min, RTO 4 h | point-in-time recovery, quarterly restore test | restore drill |
| Privacy | no stored images | memory-only processing, template only | code review, test that no image path exists |
| Portability | SaaS and on-premise | one image, configuration only | install test on a clean server |

### 15.2 Architectural risks

| # | Risk | Exposure | Mitigation | Owner |
|---|---|---|---|---|
| 1 | Accuracy or spoof targets are not met on the customer's pictures | High | validate early (section 15.3); swap a model behind the port; adjust threshold | Delivery lead |
| 2 | Model licences block commercial or on-premise delivery | High | legal review (G.5-10); keep the port open | Deepmindz legal |
| 3 | The terminal cannot send 3 photos or run the dwell rule | High | single-photo tier; adapter; early device test (OI-002) | Solution architect |
| 4 | HNSW with a tenant filter loses recall on small groups | Medium | iterative scans, exact scan for small groups, recall test at 100,000 templates | Back-end lead |
| 5 | Cold start of a container with models delays failover | Medium | models baked in; warm-up on start; readiness probe | DevOps |
| 6 | Template stored as a plain vector is read by someone with database access | Medium | encryption at rest, least privilege, audit, row-level security | Security lead |
| 7 | A model change forces re-enrolment | Medium | template versions; keep source photos only where consent allows | Product owner |
| 8 | Volume reading (checks versus photos) is wrong | Low | sizing holds for both readings (7.11) | Product owner |
| 9 | Proof-of-concept code needs hardening before it is reused | Medium | harden first with tests | Back-end lead |

### 15.3 How the targets are proved

Targets are validated on ABC's own pictures before they are commitments (FR-043.1).

| Test | Method | Evidence needed |
|---|---|---|
| Recognition (FAR, FRR) | genuine and impostor trials, 1:1 and 1:N; sweep the threshold; choose the point with FAR below 0.01% | at least 200 people with 5 or more photos each (about 30,000 impostor trials), 1,000 or more genuine trials |
| Live-person (APCER, BPCER) | printed photo, phone and tablet screen, and other agreed attacks shown to the terminal; live attempts by employees; method of ISO/IEC 30107-3 | 300 or more attacks per type, 500 or more live trials; burst, single-photo and infrared tiers reported separately |
| Speed | warm service, 1,000 requests per operation, mean, p50, p95, p99 and time per stage | 8-core CPU, and a T4 GPU if a GPU claim is made |
| Load | ramp to 15 checks a second, 30-minute peak with 100,000 templates, a 6x spike, an 8-hour soak, failure drills, index growth to 1,000,000 | p95 under 250 ms and no server errors |

Volume basis: 300,000 images a month is 100,000 checks of 3 photos (base case) up to 300,000 checks of 3 photos (safe case); a monthly total of this size averages 0.04 to 0.12 checks a second, so the 10 to 15 a second peak decides capacity. Each run produces a report with the data set, model versions, threshold, results, curves, conditions and every miss, and is stored so that the dashboard (section 20) shows the latest values against the targets. A model, threshold or image-pipeline change repeats the accuracy run. Customer pictures are used only under a signed test agreement and are deleted after the report.

## 16. Requirements -> HLD Coverage Checklist

**Checklist**

| Ref | Requirement | Covered in HLD | Service(s) |
|---|---|---|---|
| M001 | Platform and Tenant Management (FR-001 to FR-004, FR-005 to FR-007) | §5.3, §11, §14, §19 | admin_api, scheduler |
| M002 | Tenant Workspace Administration (FR-005 to FR-011) | §5.5, §11, §19 | admin_api, console |
| M003 | Employee Enrollment (FR-012 to FR-013) | §5.6, §12, §19 | recognition_api, worker, ml_runtime |
| M004 | Recognition (FR-014 to FR-016) | §5.6, §12 | recognition_api, pipeline |
| M005 | Live-Person Checks (FR-017 to FR-020) | §12, §15 | ml_runtime, recognition_api |
| M006 | Presence Gate (FR-021 to FR-022) | §12 | ml_runtime, recognition_api |
| M007 | Audit, Monitoring and Reporting (FR-023 to FR-026) | §5.3, §7.10, §19, §20 | admin_api, worker, scheduler, telemetry |
| M008 | Privacy and Data Protection (FR-027 to FR-030) | §11, §19 | admin_api, worker |
| M009 | Integration (FR-031 to FR-034) | §5.5, §13 | recognition_api |
| M010 | End-User Web Applications (Phase 2) | §7.4, §17 | later |
| M011 | Deployment and Tenancy Models (FR-039 to FR-041) | §7, §14 | all |
| M012 | Non-Functional Requirements (FR-042 to FR-045) | §7.11, §15, 15.3, §20 | all |
| Workflows | W1 to W20 | §5.6 and the FRD workflow pages | as in 5.4 |
| Screens | WF-01 to WF-17, IA 01 and IA 02 | §5.5, §17.3, §20 | console, admin_api |
| Dashboards | WF-02, WF-03, WF-17; FR-024, FR-043 | §20 | admin_api, telemetry, scheduler, control_panel, console |
| Open issues | OI-001 to OI-008 | Gaps G.3 and G.5 | - |

Uncovered: none. Items that depend on the customer are in Gaps.

## 17. Project Structure

**monorepo root - FDAPI**
- `frontend/` - the administration console: Next.js features `auth`, `tenants`, `users`, `usage`, `sites`, `api-keys`, `policy`, `employees`, `monitoring`; shells `(public)`, `(platform)`, `(tenant)`.
- `backend/` - five apps and 21 libraries in four layers (1 base, 6 technical, 12 domain, 2 application core).
- Main tables: `tenants`, `employees`, `face_templates`, `api_keys`, `verification_logs`, `usage_daily` (Appendix A).
- Shared: `docs/` (including `docs/openapi/`), `scripts/` (the one gate `make check`).
- Root files: `docker-compose.yml`, `.dockerignore`, `Makefile`, `CLAUDE.md`, `README.md`, `.env.example`.
- AI agent: Not applicable - there is no agent or language-model layer.

<!-- diagram: H13 | Project structure in bands -->
```bands
title: FDAPI project structure
band: frontend | blue | cols=3
tile: app | thin routes
tile: features | by module
tile: components | ui and shared
connector
band: backend apps | green | cols=5
tile: recognition_api | device API
tile: admin_api | console API
tile: worker | jobs
tile: scheduler | clock
tile: control_panel | CLI
connector
band: backend libs - four layers | purple | cols=4
tile: common | base
tile: database, cache, queues, audit, observability, ml_runtime | technical
tile: tenants, accounts, sites, api_keys, policy, employees, recognition, liveness, presence_gate, usage, telemetry, privacy | domain
tile: access, pipeline | application core
connector
band: root | grey | cols=4
tile: docs and openapi | contract exports
tile: scripts | make check
tile: migrations | Alembic
tile: tests | api, e2e, security, load, accuracy
```

Section 17 instantiates the architecture as prescriptive folder layouts so every module looks the same. It is taken from Project Structure v0.2, which is the master; this section does not change its folder names.

| Principle | How it shows up in the structure |
|---|---|
| Consistency over cleverness | the same folders in every library and every app |
| Convention over configuration | role suffixes in file names (`_router`, `_service`, `_port`) |
| Layers enforced | a checker fails the build on a wrong import |
| One public door | each library is imported through its `__init__.py` only |
| Models isolated | `onnxruntime` and `cv2` appear only in `ml_runtime` |

### 17.1 Backend project structure (Python, FastAPI)

```text
backend/
├── apps/
│   ├── recognition_api/     device API: routers/ schemas/ presenters/ dependencies/ middleware/
│   ├── admin_api/           console API, routers grouped by module
│   ├── worker/              handlers/
│   ├── scheduler/           jobs/
│   └── control_panel/       commands/
├── libs/
│   ├── common/              base layer
│   ├── database/ cache/ queues/ audit/ observability/ ml_runtime/    technical layer
│   ├── tenants/ accounts/ sites/ api_keys/ policy/ employees/        domain layer
│   ├── recognition/ liveness/ presence_gate/ usage/ telemetry/ privacy/
│   └── access/ pipeline/    application core
├── config/                  typed settings
├── migrations/              Alembic
├── models/                  ONNX files, fetched at build time, not committed
├── tests/                   api/ e2e/ security/ load/ accuracy/
├── scripts/                 check_structure.py, header check, model fetch
├── pyproject.toml  uv.lock  CLAUDE.md  Makefile  Dockerfile
```

### 17.2 Per-module structure (libs/employees as the example)

```text
libs/employees/
├── __init__.py              the public door
├── ports/                   what the library needs from outside (*_port.py)
├── services/                enrolment, edit, delete (*_service.py)
├── repositories/employee/   contract.py  database.py  __init__.py
├── models/                  SQLAlchemy tables (*_model.py)
└── errors/                  library errors (*_error.py)
```

| Folder | In proof of concept | Purpose |
|---|---|---|
| `__init__.py` * | no | the only thing other libraries import |
| `ports/` * | partly | contracts for models, queue, cache |
| `services/` * | in routes | the rules, moved out of routers |
| `repositories/<entity>/` * | one big file | contract, SQLAlchemy version, door |
| `models/` * | in code | tables, with Alembic migrations |
| `errors/` | partly | coded errors for the REST contract |

`*` = must-have from day one.

### 17.3 Frontend project structure (Next.js)

```text
frontend/src/
├── app/                     thin routes: (public) (platform) (tenant)
├── features/<module>/       auth tenants users usage sites api-keys policy employees monitoring
│   └── components/ hooks/ api/ types/
├── components/ui/           primitives, no business logic
├── components/shared/       used by two or more features
├── components/layout/       shells
└── lib/ tokens/             api client, brand tokens
```

| Scope | Location | Rule |
|---|---|---|
| App-wide primitive | `components/ui/` | no business logic |
| Cross-feature shared | `components/shared/` | used by 2 or more features |
| Feature-specific | `features/<module>/components/` | private to the feature |

**Promotion rule** A component starts inside its feature and moves to `shared/` when a second feature needs it; it never moves to `ui/` if it knows a business term.

### 17.4 AI agent project structure

Not applicable - there is no agent; the ML layer is the library `ml_runtime` shown in 17.1, with `ports/`, one file per model back-end and `factory.py` (rule B18).

### 17.5 Naming conventions across all stacks

| Concern | Convention | Examples |
|---|---|---|
| Python files | snake_case with a role suffix | `tenant_router.py`, `employee_service.py`, `quality_gate_port.py` |
| Python libraries and apps | snake_case folders | `presence_gate`, `recognition_api` |
| Database tables | snake_case, plural | `face_templates`, `verification_logs` |
| API paths | kebab-case, versioned | `/v1/api-keys`, `/admin/v1/tenants` |
| Front-end folders | kebab-case features | `api-keys`, `monitoring` |
| React components | PascalCase files | `EmployeeTable.tsx` |
| Module codes | in the module map, not in folder names | M003 -> `employees` |

Folders still to be added (create each only when its first story is built):

| Folder to add | Purpose | Module / requirement it serves |
|---|---|---|
| `libs/privacy/` | consent, retention, deletion record | M008, FR-027 to FR-030 |
| `libs/usage/` | metering and allowance | M001, FR-004 |
| `frontend/src/features/monitoring/` | logs and reports views | M007 |
| `docs/openapi/` | committed API contract exports | M009 |

## 18. Workflow & Process Engine Design

### 18.1 Engine overview

Not applicable - FDAPI has no approval, routing or case-handling process. Its flows are request and response checks and a few queued jobs (5.3, 5.6); the life of a tenant (active, suspended, offboarded) is a simple status field described in 19.1.

## 19. Data Architecture

### 19.1 Logical data model

| Group | Entities | Owner module | Notes |
|---|---|---|---|
| Tenancy | tenants, tenant_limits, tenant_features | M001 | status: active, suspended, offboarded |
| Identity | admin_users, mfa_factors, admin_sessions | M001, M002 | two roles; MFA required |
| Workspace | sites, groups, site_policies | M002 | per-site match strictness and gate limits |
| Policy | tenant_policy | M002 | the tenant's nine values; five gate limits are nullable (migration 0039, R133) |
| Access | api_keys | M002, M009 | hashed; scope device or administrator |
| Biometrics | employees, face_templates | M003 | templates versioned by model |
| Operations | verification_logs, admin_audit_log, enrolment_jobs | M007, M003 | 3-month retention for check logs |
| Metering | usage_daily, usage_monthly | M001, M007 | counts per tenant |
| Privacy | consent_records, deletion_records | M008 | Phase 3 roadmap (OI-003) |

Keys, indexes, row-level security policies, vector settings, retention and the first migrations are in Annex C (see 1.4).

<!-- diagram: H14 | Data model groups -->
```mermaid
flowchart TD
  T[tenants] --> S[sites and groups]
  T --> U[admin_users]
  T --> K[api_keys]
  S --> E[employees]
  E --> F[face_templates]
  K --> L[verification_logs]
  S --> L
  T --> M[usage_daily]
  E --> D[deletion_records]
```

### 19.2 Tenancy and partition keys in the data

Every table except `tenants` carries `tenant_id`. Employees and templates also carry `group_id`. Queries are filtered by the tenant in the repository and again by row-level security. Time-based tables (`verification_logs`, `usage_daily`) are indexed by `(tenant_id, created_at)` and may be partitioned by month for fast retention.

### 19.3 Identifiers and numbering

Tenant and key identifiers are generated, non-guessable strings (`key_id` plus a secret). Employee identity is the customer's own `external_user_id`, unique per `(tenant, group)`. Internal ids are big integers. There are no business numbers to issue.

### 19.4 Documents and storage

[S] No images are stored. Exports (reports) live in object storage under `tenant/<id>/exports/`, signed and short-lived, removed after 30 days . Models live in the container image, not in the database.

### 19.5 Audit trail design

`verification_logs` records each check (outcome, reason, scores, tier, timings, matched employee). `admin_audit_log` records each administrator action (who, what, when, from where). Rows are append-only for the application role; deletion happens only by the retention job. A tenant administrator can read and export its own rows.

### 19.6 Reference data, imports and mirrored data

Reference data is small: reason codes, roles, default policy values; seeded by migrations. Employees arrive by bulk upload or API (Q-010). Nothing is mirrored from the customer's systems.

### 19.7 Reporting data

Reports read live from the log tables for the last 3 months and from `usage_daily` and `usage_monthly` for counts. Exports run as queued jobs. The dashboard graphs read `check_rollups` (counts, errors and time bands per hour) and the `evaluation_*` tables (accuracy, speed and load runs); see section 20 and Annex C.

### 19.8 Retention, archive and backup

| Data class | Retention | Notes |
|---|---|---|
| Check logs | 3 months (cloud); on-premise open (OI-004) | deleted by the retention job |
| Administrator audit | [S] 12 months | asked in Q-SEC-03 |
| Templates | until the employee is deleted or the tenant leaves (Q-016) | versioned |
| Usage counts | [S] 24 months | needed for billing disputes |
| Backups | 7 days snapshots plus point-in-time recovery | 7.10 |

### 19.9 Migrations and seed data

Alembic migrations in `migrations/`, named by date and purpose, forward-only, run before a new version starts. Seed data (reason codes, roles, default policies) is a migration. The first administrator is created by `control_panel`. Tables are created only by migrations, never at start-up.

## 20. Dashboards and Analytics

**Overview** This section covers every dashboard of the product: what it shows, which requirement and wireframe each panel comes from, which call and table feed it, and where the data comes from. A project with no dashboard keeps this section and says "Not applicable - " with a reason.

### 20.1 Dashboards in scope

The console shows how the system is doing as graphs, and every graph can also be read as a table of the same numbers and exported as CSV (FR-024.5). The figures come from two different places, and the dashboard says which is which on every panel:

- **Live figures** come from the record of every check: how many checks, what happened to them, why people were refused, how fast the answers were, how many failed. They update as the gates work.
- **Measured figures** come from test runs on pictures whose true answer is known: how often a wrong person is accepted (FAR), how often a genuine employee is refused (FRR), and how often a photo or screen is accepted as a live person (APCER) or a live person is refused (BPCER). A live check cannot be scored this way, because nobody knows afterwards whether the person at the gate was really who the system said. So these four rates are never worked out from gate traffic; they come from the evaluation runs of 15.3, and the dashboard shows the date and size of the run they come from.

| Dashboard | Who uses it | Screen (FRD wireframe) | Requirements | Shows | Source |
|---|---|---|---|---|---|
| Platform Overview | Platform administrator | WF-02 | FR-002, FR-003, FR-004, FR-052.1 | tenants by state, checks this month, tenants near their allowance; **platform dashboard (R126):** checks of all tenants or one, decision mix, response-time and checks graphs, refusals by reason, busiest tenants, as numbers only | live: `tenants`, `usage_monthly`, `tenant_limits`, `check_log` (counts and times only) |
| Tenant Dashboard | Tenant administrator (a Viewer reads only) | WF-03 | FR-024, FR-010, FR-054.1, FR-054.2 | checks, outcome mix, refusals by reason, response time against target, allowance used; **R127:** enrolled profiles, roaming filtered, security decision mix, recent checks with person and match %, registered directory with Add and Delete | live: `check_rollups`, `usage_monthly`, `check_log`, `employees` |
| Accuracy and Speed Dashboard | Tenant administrator; auditor can view | WF-17 | FR-024, FR-043 | the parameters of FRD 16.4.4 against their targets, curves, time of each step | measured: `evaluation_*`; live: `check_rollups` |
| Operator Dashboard (Phase 2) | security supervisor | not drawn yet | FR-037 | live gate activity | Deferred - designed with the Phase 2 web applications (OI-008) |

The same dashboards, with their panels, are registered in FRD section 19 (Dashboards); the table in 20.2 adds the call and the table behind each panel.

Related screens that are lists, not dashboards: Audit Log Viewer (WF-14, FR-023) and Tenant Usage (WF-15, FR-010).

### 20.2 Panels mapped to requirements, screens, calls and data

| Dashboard | Panel (screen item) | Requirement | Call (Annex D) | Table or component |
|---|---|---|---|---|
| WF-02 | 1 Tenant status tiles | FR-002.1 | tenants call of `admin_api`, counts by state | `tenants` |
| WF-02 | 2 Checks this month, busiest tenants | FR-004.1 | platform usage call of `admin_api` | `usage_monthly` |
| WF-02 | 3 Tenants near allowance | FR-003.4 | platform usage call of `admin_api` | `usage_monthly`, `tenant_limits` |
| WF-03 | 1 Period and gate | FR-024.7 | `from`, `to`, `gate` on every call | - |
| WF-03 | 2 Checks and spoofs blocked | FR-024.1 | `/v1/telemetry/series?metric=checks` | `check_rollups` |
| WF-03 | 3 Response time p95 | FR-024.1, FR-043 | `/v1/telemetry/series?metric=latency_p95` | `check_rollups` |
| WF-03 | 4 Refusals by reason | FR-024.3 | `/v1/telemetry/series?metric=reason` | `check_rollups` |
| WF-03 | 5 Allowance used | FR-010.1 | usage call of `admin_api` | `usage_monthly`, `tenant_limits` |
| WF-03 | 6 Outcome mix | FR-024.3 | `/v1/telemetry/series?metric=outcome` | `check_rollups` |
| WF-03 | 7 Response time over time | FR-024.3 | `/v1/telemetry/series?metric=latency_avg` and `latency_p95` | `check_rollups` |
| WF-03 | 8 Graph or table, CSV | FR-024.5 | `format=csv` on any call | - |
| WF-17 | 1 Source of the figures | FR-024.4 | `/v1/telemetry/evaluations` (run date, number of pictures) | `evaluation_runs` |
| WF-17 | 2 Parameters against targets | FR-024.6, FR-043 | `/v1/telemetry/parameters` | `evaluation_results`, `check_rollups` |
| WF-17 | 3 FAR and FRR against the threshold | FR-024.4 | `/v1/telemetry/evaluations?run_id=` | `evaluation_points` |
| WF-17 | 4 Spoof-check errors against the live-person score | FR-024.4 | `/v1/telemetry/evaluations?run_id=` | `evaluation_points` |
| WF-17 | 5 Speed by step | FR-024.3 | `/v1/telemetry/series?metric=step_time` | `check_rollups` |
| WF-17 | 6 Graph or table, CSV | FR-024.5 | `format=csv` on any call | - |

### 20.3 Parameters of FRD 16.4.4 and where each is captured

| Parameter | Target (FR-043) | Source | How it is captured | Graph | Table and status |
|---|---|---|---|---|---|
| FAR | below 0.01% | measured: evaluation run | impostor trials accepted at the chosen threshold, divided by all impostor trials | FAR and FRR against the match threshold, chosen threshold (0.42) marked | per run: threshold, FAR, FRR, number of trials; status met or not met |
| FRR | below 1.5% | measured: evaluation run | genuine trials refused, divided by all genuine trials | the same curve; one bar per run to show the trend | the same table |
| APCER | below 2 to 5% on the burst check | measured: evaluation run | attacks accepted as live, divided by all attacks, per attack type (print, phone, tablet) and per tier (burst, single photo, infrared) | APCER and BPCER against the live-person score; one bar per attack type | per attack type and tier; status |
| BPCER | below 2% | measured: evaluation run | live attempts refused by the live-person check, divided by all live attempts | the same curve | the same table |
| Latency | about 32 ms live check, 61 ms 1:1, 104 ms 1:N (CPU) | live: check log | time of each check and of each step (decode, detect and gate, live-person, embed, search, record) | line of the average over time; stacked bar of the average time of each step | per hour or day: average, p50, p95, per step |
| p95 latency | under 250 ms | live: check log | 95th percentile per hour, from counted time bands | the same line, with the 250 ms target drawn | per hour or day; status |
| Throughput | 15 to 25 checks a second per 8-core server | live: busiest minute; measured: load test | checks completed in each minute; the load-test run gives the sustained rate | checks per minute, with the sizing limit drawn | busiest minute per day; load-test result per run; status |
| Server errors | none under load | live: check log; measured: load test | checks that ended in a server error (not a refusal) | number tile and trend | count per day; status |

Status is **met** when the value is inside the target, **close to the limit** when it uses 80% or more of the allowed value, and **not met** otherwise. [S] The 80% rule is a suggestion for ABC to confirm.

### 20.4 How the data gets there

<!-- diagram: F05 | Data behind the dashboard -->
```tierflow
title: Where the dashboard figures come from
tiers: Sources | Collect | Store | Roll-up | Serve | Console
node: t | Terminal checks | tier=1 | row=1
node: ra | recognition_api | tier=2 | row=1
node: lg | verification_logs | tier=3 | row=1
node: ru | check_rollups | tier=4 | row=1
node: tl | admin_api telemetry | tier=5 | row=2
node: db | Dashboard WF-03 and WF-17 | tier=6 | row=2
node: ev | Labelled test pictures | tier=1 | row=3
node: cp | control_panel evaluate | tier=2 | row=3
node: er | evaluation tables | tier=3 | row=3
edge: t -> ra | 1
edge: ra -> lg | 2
edge: lg -> ru | 3
edge: ru -> tl | 4
edge: tl -> db | 5
edge: ev -> cp | 6
edge: cp -> er | 7
edge: er -> tl | 8
caption: 1 to 5 live figures: each check is written to the log (2), a scheduler job adds the log up every minute into counted time bands (3), the telemetry calls read them (4) and the console draws them (5). 6 to 8 measured figures: the evaluate command runs the labelled pictures through the same pipeline (6), stores each run (7) and the telemetry calls serve it (8).
```

1. **Every check is already recorded** with its outcome, reason code, live-person score, similarity, total time and the time of each step (decode, detect and gate, live-person, embed, search, database). The same figures are counted in Prometheus: checks by call, outcome and live-person tier; spoofs by reason; refusals by code; and a histogram of the time of each step (12.4 and 7.10).
2. **Roll-ups.** A scheduler job adds the log up every minute into `check_rollups`: one row per tenant, gate, hour, call, outcome, reason code and live-person tier, with the count, the number of server errors, the sum of each step's time and the count in each time band. The time bands are 10, 20, 40, 60, 80, 100, 120, 150, 200, 250, 300, 400, 600 and 1,200 ms, so the 250 ms target falls on a band edge and p95 is read to within one band. Graphs read the roll-ups, not millions of log rows. They are kept as long as the check log (3 months in the cloud-hosted service), and daily totals follow `usage_daily`.
3. **Evaluation runs.** The `evaluate` command of `control_panel` takes a folder of labelled pictures (genuine, impostor and attack, by attack type), runs them through the real pipeline, and stores the run in `evaluation_runs` (data set, number of pictures, model versions, threshold, date), `evaluation_results` (each parameter with its value, target and status) and `evaluation_points` (the curves, one row per threshold). The same command records the load-test and speed results of 15.3. The counting and the curves are pure functions in `libs/telemetry`, so they are tested without the models.
4. **Calls.** `GET /v1/telemetry/summary` (today), plus `/v1/telemetry/series` (time series for any graph, with `from`, `to`, `gate` and `step`), `/v1/telemetry/parameters` (the table of parameters with value, target and status) and `/v1/telemetry/evaluations` (runs and curves); all accept `format=csv` (Annex D). Each call is limited to the tenant of the signed-in user, in the repository and by row-level security (section 14).
5. **Console.** The graphs are drawn in the Next.js console with the Recharts library (MIT) [S]; each graph has a Graph / Table switch and a CSV button; light and dark colours are checked for contrast (WCAG 2.1 AA).

### 20.5 Dashboard rules

- Every graph has a table view of the same numbers and a CSV export (FR-024.5).
- Period filter (today, week, month, range) and, where a tenant has several gates, a gate filter; each dashboard shows only the signed-in user's tenant, enforced in the repository and by row-level security (section 14).
- Each panel says whether its figure is live or measured, and for measured figures the date and size of the run.
- Colours are checked for contrast in light and dark, and no meaning is carried by colour alone (WCAG 2.1 AA).
- A dashboard never shows a personal image or template. The platform dashboard shows numbers only: no person, outside ID, name or request ID. The tenant dashboard may show a person's outside ID, name and match percentage, but only to that tenant's own staff, and the name is read from the tenant's own directory, never stored in the check record (20.8).

### 20.6 Proof of concept and what is added

| Figure | In the proof of concept | In FDAPI |
|---|---|---|
| Counts: checks, verified, spoofs blocked, passers-by filtered, no match, enrolled faces | yes: tiles and a share-of-outcomes ring | kept; period and gate filter added |
| Average and p95 response time | yes: two numbers over all time | per hour and day, graph with the 250 ms target |
| Response time trend | yes: last 20 checks, total and live-person | any period, split into every step |
| Audit trail table with search and filter | yes | kept (FR-023, WF-14) |
| Refusals by reason code; spoofs by reason | counted for monitoring tools only | drawn on the dashboard |
| Throughput and busiest minute | no | added |
| Server errors | no | added |
| FAR, FRR, APCER, BPCER | no (measured only by separate test scripts) | added as evaluation runs, with curves |
| Target and status for each parameter | no | added |
| Table view and CSV for each graph | no | added |

The dashboard needs these additions: three tables (`check_rollups`, `evaluation_runs` with its results and points, Annex C), one scheduler job, the `evaluate` command, four telemetry calls (Annex D), and the two screens. They are in the effort estimate.

### 20.7 Platform dashboard (release R126, FR-052.1)

The Platform Overview page has a section "Platform dashboard" for the platform administrator and the support person. It answers how the whole service is doing without opening any tenant's data.

| Panel | Shows | Call (console API) | Source |
|---|---|---|---|
| Filters | From, To (up to 92 days back, default 7), one tenant or all | `from`, `to`, `tenant`, `step` on both calls | - |
| Tiles | checks, verified, spoofs blocked, roaming filtered, tenants with checks, response time p95 | `GET /admin/v1/platform/dashboard` | `check_log` counts |
| Security decision mix | matched, not matched, refused, roaming filtered, spoof, as a donut with a legend that also gives each count in words | same | `check_log` |
| Response time and checks graphs | average, p95 and the 250 ms target; checks by hour or day | `GET /admin/v1/platform/dashboard/series` | `check_log` |
| Refusals by reason | reason codes and counts | `/platform/dashboard` | `check_log` |
| Busiest tenants | tenant name and checks | `/platform/dashboard` | `check_log`, `tenants` |

Rules: only verify and identify are counted, and test calls never; a refusal for where the face stands (too far, off centre, head turned or tilted; the list `ROAMING_CODES`) is "roaming filtered", a refusal as a fake is "spoof blocked"; every figure is a count or a time; a tenant person is refused with 403, no session with 401, a bad filter with 400; answers are not cached. No migration was needed: the platform database role already reads the check log of every tenant under row-level security (policy `platform_access`).

### 20.8 Tenant dashboard additions (release R127, FR-054.1 and FR-054.2)

What the platform administrator cannot see because it is tenant data is shown to the tenant's own administrator.

| Panel | Shows | Call (console API) | Source |
|---|---|---|---|
| New tiles | Enrolled profiles (people with a face on file), Roaming filtered | `GET /admin/v1/kpis` (adds `roaming_filtered`, `enrolled_profiles`) | `employees`, `check_log` |
| Security decision mix | the same five groups as 20.7, for this tenant | `/kpis` (adds `decision_mix`) | `check_log` |
| Recent checks | time (IST), person (name and outside ID, or "Not recognised"), status, detail ("93% match - identify" or the reason code), response time; chips All, Passed, Spoof, Roaming; search by name, outside ID, reason code or request; an expandable row; a link to the full Audit Log | `GET /admin/v1/logs` (adds `kind`, `search`; rows add `person`, `match_percent`) | `check_log`, name from `employees` |
| Registered directory | name, outside ID, group and state; search; Add person (opens the Employees page); Delete with a confirmation that says the erase is for good; not shown to a Viewer | `GET /admin/v1/employees`, `DELETE /admin/v1/employees/{id}` | `employees` |

Older servers still work: the console defaults the new figures. The search accepts plain words only (letters, numbers, spaces, dot, dash, at-sign, up to 60) and is refused before any call otherwise; the database search escapes the text.

### 20.9 Effects on data, security and deployment (R127)

- **Data.** Migration 0038 adds two nullable columns to `check_log`: `external_user_id` (the matched person's outside ID) and `match_score` (a number), and an index on tenant, group and outside ID. A verify keeps the asked outside ID and the similarity; an identify keeps the best candidate's score and its outside ID only when it matched. No name, photo or embedding is stored. Checks made before the release have neither.
- **Append-only, with one exception.** The check log stays insert-and-read only for the application roles, except a column-level right to update `external_user_id` alone, so that erasing a person can clear it. Erasing one person clears their outside ID from earlier checks of that tenant and group; erasing all faces clears it for the tenant. The match score stays as a number with no link to anyone. A PostgreSQL test proves that no other column can be updated.
- **Security.** The tenant is always the session's, never a parameter; row-level security keeps another tenant's checks out of the read; the names shown come from the tenant's own directory; Add and Delete are not offered to a Viewer and the server decides again on every call.
- **Privacy statement and proof pack.** Both now say the check log keeps a person's outside ID and match score, never the name, and that erasing clears the ID (`Docs/privacy`).
- **Deployment order.** Admin API first (it applies migration 0038 on start), then the recognition API (it writes the new columns), then the console.

## 21. Face data, images and privacy

**Overview** This section explains where a face is kept, how a live photo is compared with it, and how privacy is built in for the tenant and for the image. It is written from the code and the privacy proof pack (`Docs/privacy/PRIVACY-PROOF-PACK.md`, made by `scripts/privacy_proof.py`), not from intentions.

### 21.1 The rule in one line

**A photo is never the base information.** The base information is a *template*: a list of 512 numbers made from the face by the face model, kept in the database against the tenant, group and person. The photo exists only in the memory of the call that carries it and is dropped when the call ends.

### 21.2 What is kept, and where

| What | Where | Notes |
|---|---|---|
| Name, outside employee ID, group, custom details | `employees` | No photo. Unique per tenant and group. |
| The face as 512 numbers (the template), the model version and quality figures | `face_templates`, column `embedding vector(512)` (pgvector) | Normalised before storing; versioned; the current version is searched, older versions stay as history until the person is erased. |
| One line per check: time, key and device, group, outcome, reason code, timings, photo count, and (R127) the matched person's outside ID and the match score | `check_log` | Never a name, photo or template. |
| That a person was erased | `deletion_records` | Outside ID, who asked, which door, when. No name, no face data. |
| A photo of a bulk upload not yet processed | `upload_job_photos`, sealed (encrypted) with the platform secret | The only place a photo is held: deleted when its row is processed, after 7 days at most, or when the tenant is offboarded. |

### 21.3 Figure F06 - How a face is stored (enrolment) and compared (check)

<!-- diagram: F06 | Enrolment and check: from photo to template to result -->
```mermaid
flowchart TD
  subgraph ENROL[Enrolment: photo in, template stored, photo dropped]
    E1[Photo of the employee<br/>console, bulk upload or device API] --> E2[Photo gate<br/>size, angle, light]
    E2 --> E3[Live-person check]
    E3 --> E4[Face model<br/>photo becomes 512 numbers]
    E4 --> E5[(face_templates<br/>tenant, group, person, version, embedding)]
    E4 -.-> E6[Photo dropped from memory]
  end
  subgraph CHECK[Check: latest photo in, compared, photo dropped]
    C1[Latest photo from the terminal] --> C2[Photo gate]
    C2 --> C3[Live-person check<br/>burst, head turn, flash]
    C3 --> C4[Face model<br/>photo becomes 512 numbers]
    C4 --> C5{Verify or identify}
    C5 -->|verify: one person| C6[Compare with that person's template]
    C5 -->|identify: who is this| C7[Search the templates of this tenant and group<br/>closest by cosine similarity, HNSW index]
    E5 --> C6
    E5 --> C7
    C6 --> C8[Threshold on the similarity]
    C7 --> C8
    C8 --> C9[Result to the terminal<br/>outcome, similarity, outside ID]
    C8 --> C10[(check_log<br/>outside ID and score only)]
    C4 -.-> C11[Photo dropped from memory]
  end
```

Reading the figure: the two flows meet only at the stored template. Nothing in the check flow reads or keeps a photo after the model has turned it into numbers. A second enrolment of the same person adds a new template version and marks it current; if the model changes, new rows carry the new model version and both can be searched during the move (Annex C.4).

### 21.4 Figure F07 - Life of a photo and of a template

<!-- diagram: F07 | Life of a photo and of a template -->
```mermaid
flowchart LR
  P[Photo arrives over TLS] --> M[Held in memory<br/>for one call]
  M --> N[512 numbers made]
  M --> X[Dropped at the end of the call<br/>never written to disk, database or log]
  N --> T[(Template in the database<br/>tenant and group locked)]
  M -. bulk upload only .-> S[(Sealed copy<br/>deleted when the row is processed,<br/>7 days at most)]
  T --> D[Erase person or offboard tenant<br/>all template versions deleted]
  S --> D
  D --> R[Deletion record: outside ID, who, when<br/>outside ID cleared from earlier checks]
```

### 21.5 How privacy is implemented for the image

| Rule | How it is done | Proof |
|---|---|---|
| A photo is never stored | The photo is read from the request into memory, passed through the gate, the live-person check and the face model, and released. No repository writes it; the check record has no column for it. | Test `test_row_holds_no_image_name_or_vector`; privacy proof pack section 2 |
| A photo never reaches a log | The log, audit and metrics code receive counts, codes and ids only; a pipeline gate scans the logs of a test run for base64 images, face vectors, keys and tokens and fails the build on any finding | `scripts/gate_log_scan.py`; privacy proof tests |
| Photos travel encrypted | TLS 1.2 or newer, TLS 1.1 refused, security headers on every answer | Hosting evidence on Railway, 15 of 15 checks passed (11 Dec 2026) |
| The one held photo (bulk upload) is protected | Sealed with the platform secret, tied to its job and row number, deleted when the row is processed, purged after 7 days, removed at offboarding | `HeldPhotoPurgeService`; erasure and offboarding tests |
| A template is not a picture | It is 512 numbers; it cannot be shown as an image. It is still treated as biometric personal data: tenant-locked, erased on request, never copied to a log | Annex C.8 data classes |
| A reply never gives a face away | Replies carry outcome, reason code, similarity, outside ID and name where the key's scope allows; never a photo or a template; the runner-up in an ambiguous match is shown only to an administrator-scope key | Contract tests of the device API |
| Erasing is complete | `DELETE /v1/faces/{id}` or the console deletes every template version of the person, writes a deletion record, and clears the outside ID from earlier checks; the match score stays as a number with no link to anyone | Erasure tests, PostgreSQL gate |

### 21.6 How privacy is implemented for the tenant

| Rule | How it is done | Proof |
|---|---|---|
| One tenant never sees another's faces | Every table except `tenants` carries `tenant_id`. The tenant comes from the signed-in session or the device key, never from a request field. Every query filters by tenant (and group) in the repository, and PostgreSQL row-level security applies the same rule again; the app role does not own the tables and cannot bypass it | Cross-tenant tests on a real PostgreSQL (separation pack, R100) |
| A search never leaves its group | The identify search filters by tenant and group before ranking, so a person of another group or tenant cannot be matched | Search tests; Annex C.4 |
| The platform cannot read faces | The platform administrator sees tenants, limits, usage and, since R126, counts and times only; the platform dashboard selects no person, outside ID, name or template. A platform person asking a tenant route is refused | TC-PLT03-020-S03; route tests |
| Tenant staff see only their own people | Names and match percentages on the tenant dashboard come from the tenant's own directory; a Viewer reads but cannot add or delete | Dashboard tests (R127) |
| A device can only do what its key allows | Keys are stored as hashes; a key has a scope (device or administrator) and belongs to one tenant, and the group of a call is checked against that tenant; paired devices can sign each request | Key and signed-request tests (R121) |
| Leaving a tenant removes its faces | Offboarding deletes every template version and held photo at once; the other records stay inactive for the keep period, and the purge after it is built and off until switched on | Offboarding and purge tests, PostgreSQL gate |
| What the tenant can ask for | Erase a person; see the privacy statement (`Docs/privacy/PRIVACY-STATEMENT-DRAFT-v0.1.md`); read the check trail of its own people | Console and device API |

### 21.7 What is not yet proven

- Encryption of the database at rest and the provider's backups (frequency, retention, place, deletion) depend on the hosting provider's written papers (`Docs/privacy/PROVIDER-PAPERS-CHECKLIST-v0.1.md`). A backup made before an erasure still holds the person until it expires, and the privacy statement must say so.
- The privacy statement is a draft; it is not signed.
- A template is not a picture, but whether it is "personal data" in law is for ABC's data-protection contact; we treat it as biometric personal data throughout.

### 21.8 Frame guidance and the checks use one gate (R128)

`POST /v1/faces/inspect-frame` tells the capture agent whether one picture is good enough to send. Since R128 it asks the same gate, with the same limits (the tenant's saved values, then a group's overrides), as verify, identify and enrol, so a picture the guide calls ready is not refused by the check for head tilt, blur, brightness, a second face, size or position. A refusal still returns the measured figures. The picture is held in memory for the call only, as for every device call (section 21). Not yet: the request carries no group, so a group's own limits are not applied to the guide (FR-022.3, release R128). Since R133 the tenant's saved values include the five photo-quality limits, read in the order platform standard, tenant, group (12.8, FR-021.8).

## Gaps & Assumptions

### G.1 Open design decisions

| ID | Section | Decision needed | Options | What it changes | Owner | Needed by |
|---|---|---|---|---|---|---|
| G.1-01 | 7 | Production hosting account: vendor's AWS account or the customer's | vendor account / customer account | who pays and operates; access rules | Product owner with ABC | before the estimate is fixed |
| G.1-02 | 9 | Queue tool | RQ or Arq on Redis / SQS | operations and on-premise parity | Back-end lead | start of build |
| G.1-03 | 11, 19 | Template protection | plaintext vector with disk and database encryption (recommended) / application-level encryption without an index / a separate secure enclave | search speed against protection level | Security lead and ABC | before design freeze |
| G.1-04 | 12 | Keep source photos after enrolment to allow re-embedding | no (templates only) / keep with consent | model migration effort; privacy position | Product owner, ABC | with the DPDP roadmap |
| G.1-05 | 12 | Stronger live-person model or SDK | keep MiniFASNet pair / commercial SDK | licence, cost, accuracy | Product owner | after the first attack run |
| G.1-06 | 7 | GPU claim | CPU only / T4 option | cost, throughput claim, on-premise spec | Product owner | after load test |
| G.1-07 | 11 | Single sign-on | local sign-in only / OIDC or SAML | effort and customer set-up | ABC | when ABC answers |
| G.1-08 | 14 | Row-level security with pooled connections | per-transaction setting / separate roles | complexity of the connection layer | Back-end lead | start of build |

### G.2 Assumptions

| ID | Section | Assumption | Impact if wrong |
|---|---|---|---|
| G.2-01 | 7.11, 15 | 300,000 images a month, 3 per check unless ABC says otherwise | sizing and metering unit change (OI-001) |
| G.2-02 | 7.11 | Peak 10 to 15 checks a second | more instances |
| G.2-03 | 15 | 10,000 employees at the start | index and database size |
| G.2-04 | 7.10 | Basic availability 99.5%, RPO 15 min, RTO 4 h | Multi-AZ, a second region or a standby may be needed |
| G.2-05 | 11 | Local sign-in with TOTP; lock at 5 failures; 15-minute session | policy changes only |
| G.2-06 | 12 | The proof-of-concept speed (32, 61, 104 ms) holds on the product hardware | targets restated after the test |
| G.2-07 | 7 | Models and the AuraFace and MiniFASNet weights are licensed for commercial and on-premise use | model swap and re-test |
| G.2-08 | 7.6 | Railway is used for previews only, and Modal for benchmarks only | none for production |
| G.2-09 | 5.6 | The terminal can send a 3-photo burst | single-photo tier; weaker spoof defence |
| G.2-10 | 7 | Region ap-south-1 satisfies data residency | region or provider changes |

### G.3 Client queries

| ID | Section | Question | Owner | Priority | Related requirement / issue |
|---|---|---|---|---|---|
| Q-001 | 15 | Are the 300,000 a month checks or photos? | ABC | High | OI-001, FR-042 |
| Q-002 | 13 | Which terminal, and how does it call FDAPI? | ABC | High | OI-002, FR-034 |
| Q-006 | 15 | Busiest minutes and number of gates | ABC | Medium | FR-042 |
| Q-011 | 7 | Country of data storage and preferred cloud | ABC | High | FR-039.3 |
| Q-012 | 11 | Second-step sign-in method | ABC | Medium | FR-006 |
| Q-015 | 11 | When are the data-protection features needed | ABC | Medium | OI-003, FR-030 |
| Q-017 | 15 | Availability needed and what happens when down | ABC | High | FR-042 |
| Q-018 | 11 | Does ABC want an independent penetration test before go-live | ABC | High | FR-044, FR-045 |
| Q-003 | 19 | Log retention on-premise | ABC | Medium | OI-004 |
| Q-016 | 19 | What happens to data when the agreement ends | ABC | Medium | FR-002 |
| Q-IAM-01 | 11 | Does ABC have an identity provider for single sign-on | ABC | Medium | FR-005 |
| CQ-07 | 20 | Who supplies the labelled test pictures (genuine and attack) and how often is accuracy re-measured | ABC | High | FR-024.4, FR-043.1 |

The full list of 18 queries and seven wireframe queries (CQ-01 to CQ-07) is in the FRD; only those that change the design are repeated here.

### G.4 Differences from existing team work

Not applicable - there is no earlier customer baseline; the design follows the FRD and the proof of concept.

### G.5 Confirmations needed from the client

| ID | Section | Item to confirm | Value used in this HLD | Source of the value | Effect if different |
|---|---|---|---|---|---|
| G.5-01 | 15 | Monthly volume and unit | 300,000 images; 3 photos a check | Deepmindz | sizing, metering, price |
| G.5-02 | 15 | Peak rate | 10 to 15 checks a second | FRD | instances |
| G.5-03 | 7.10 | Availability, RPO, RTO | [S] 99.5%, 15 minutes, 4 hours | Deepmindz standard | Multi-AZ, standby, second region |
| G.5-04 | 7 | Hosting and region | [S] AWS Mumbai (A1) or Azure Central India (A2), vendor account | Deepmindz | cost and responsibility |
| G.5-05 | 11 | Sign-in and password policy | local, TOTP, 5 failures, 15 minutes | FRD assumption | effort |
| G.5-06 | 19 | Log retention | 3 months cloud | FRD | storage and job |
| G.5-07 | 19 | Template and audit retention | [S] 12 months audit, 24 months usage | Deepmindz standard | storage |
| G.5-08 | 7.10 | Support hours | [S] business days | Deepmindz standard | operations cost |
| G.5-09 | 7.9 | CI/CD tool | [S] Jenkins | Deepmindz standard | pipeline set-up |
| G.5-10 | 12 | Licences of models | commercial use allowed | section 12.1 | model swap |
| G.5-11 | 11 | Security testing | [S] not included | Deepmindz standard | extra scope |
| G.5-12 | 7 | On-premise hardware | one 8-core, 16 GB server | FRD FR-040.2 | sizing |
| G.5-13 | 7.7 | Environments | developer, preview, test, production | [S]  | cost |
| G.5-14 | 15 | Accessibility | [S] WCAG 2.1 AA | author | UI effort |
| G.5-15 | 20 | Dashboard: status rule (close to the limit at 80% of the allowed value) and accuracy re-measured every quarter and after any model change | [S] as stated | Deepmindz | dashboard wording, test effort |

## Appendix A. Data dictionary

Design-level dictionary: final columns are fixed in the migrations. Common columns on every table except `tenants`: `id` bigint primary key; `tenant_id` text not null (indexed, row-level security); `created_at` timestamptz default now(); `updated_at` timestamptz.

### A.1 Tenancy

**tenants**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| tenant_id | text | no | primary key | stable identifier |
| name | text | no | - | company name |
| status | text | no | `active` | active, suspended, offboarded |
| region | text | no | `in` | data region |
| onboarded_at | timestamptz | no | now() | - |

**tenant_limits**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| tenant_id | text | no | primary key, foreign key | - |
| rate_limit_rpm | int | no | 600 | requests per minute per key |
| monthly_allowance | bigint | yes | - | checks per month; null means none |
| max_employees | int | yes | - | - |

**tenant_features**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| tenant_id | text | no | key part | - |
| feature | text | no | key part | for example `infrared`, `burst` |
| enabled | boolean | no | false | - |

### A.2 Identity

**admin_users**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| user_id | bigint | no | primary key | - |
| tenant_id | text | yes | foreign key | null for platform users |
| username | text | no | unique | - |
| email | text | no | - | - |
| password_hash | text | no | - | Argon2id |
| role | text | no | - | platform_super_admin or tenant_admin |
| status | text | no | `active` | active, locked, disabled |
| failed_attempts | int | no | 0 | - |
| locked_until | timestamptz | yes | - | - |

**mfa_factors**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| id | bigint | no | primary key | - |
| user_id | bigint | no | foreign key | - |
| kind | text | no | `totp` | - |
| secret_enc | bytea | no | - | encrypted secret |
| backup_codes_hash | text[] | yes | - | hashed codes |

**admin_sessions**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| session_id | text | no | primary key | - |
| user_id | bigint | no | foreign key | - |
| refresh_hash | text | no | - | rotating |
| expires_at | timestamptz | no | - | - |
| revoked_at | timestamptz | yes | - | - |

### A.3 Workspace and access

**sites**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| site_id | bigint | no | primary key | - |
| name | text | no | unique per tenant | for example HQ Gate 1 |
| status | text | no | `active` | - |

**groups**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| group_id | text | no | key part | `default` if none |
| site_id | bigint | yes | foreign key | - |
| name | text | no | - | - |

**site_policies**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| site_id | bigint | no | primary key | - |
| match_threshold | double | no | 0.42 | cosine threshold |
| liveness_threshold | double | no | 0.58 | passive threshold |
| min_face_ratio | double | no | 0.18 | presence gate |
| max_yaw_deg / max_pitch_deg / max_roll_deg | double | no | 22 / 22 / 20 | presence gate |

**tenant_policy (columns added by migration 0039, R133)**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| min_face_height_percent | integer | yes | NULL | smallest face height, percent of the picture height (5 to 60) |
| max_centre_offset_percent | integer | yes | NULL | largest distance from the centre, percent (10 to 50) |
| max_yaw_deg | integer | yes | NULL | head turn (5 to 45) |
| max_pitch_deg | integer | yes | NULL | head nod (5 to 45) |
| max_roll_deg | integer | yes | NULL | head tilt (5 to 45) |

NULL means the platform standard, so every earlier row behaves as before. An approved parameter value is mirrored into its column. The row-level security and grants of the table are unchanged. The migration is additive; its down step drops the five columns.

**api_keys**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| key_id | text | no | unique | public part |
| name | text | no | - | - |
| key_prefix | text | no | - | for display |
| key_hash | text | no | unique | SHA-256 of the full key |
| scope | text | no | `device` | device or admin |
| rate_limit_rpm | int | no | 600 | - |
| is_active | boolean | no | true | - |
| last_used_at | timestamptz | yes | - | - |
| revoked_at | timestamptz | yes | - | - |

### A.4 Biometrics

**employees**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| external_user_id | text | no | unique per tenant and group | the customer's employee id |
| group_id | text | no | - | - |
| full_name | text | no | `''` | - |
| metadata | jsonb | no | `{}` | - |
| status | text | no | `active` | - |

**face_templates**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| employee_id | bigint | no | foreign key | - |
| embedding | vector(512) | no | HNSW index, cosine | the template |
| embed_model_version | text | no | - | for example `auraface-v1-r100-512d` |
| quality_metrics | jsonb | no | `{}` | blur, size, pose |
| is_current | boolean | no | true | one current per employee |

**enrolment_jobs**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| job_id | bigint | no | primary key | - |
| status | text | no | `queued` | queued, running, done, failed |
| total / ok / failed | int | no | 0 | counts |
| result_ref | text | yes | - | per-photo result in object storage |

### A.5 Operations, metering and privacy

**verification_logs**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| request_id | text | no | - | - |
| key_prefix | text | no | - | - |
| endpoint | text | no | - | enrol, verify, identify, liveness |
| group_id | text | no | `default` | - |
| outcome | text | no | - | matched, no-match, rejected, error |
| error_code | text | yes | - | - |
| liveness_tier | text | yes | - | - |
| liveness_passed | boolean | yes | - | - |
| liveness_score | double | yes | - | - |
| challenge_verified | boolean | yes | - | - |
| attack_signals | jsonb | no | `{}` | - |
| matched_user_id | text | yes | - | - |
| similarity | double | yes | - | - |
| latency_ms | double | no | 0 | - |
| stage_timings | jsonb | no | `{}` | - |

[S] Index: `(tenant_id, created_at desc)`; partitioned by month .

**admin_audit_log**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| actor_user_id | bigint | no | - | - |
| action | text | no | - | - |
| target | text | yes | - | - |
| detail | jsonb | no | `{}` | - |
| source_ip | inet | yes | - | - |

**usage_daily** (and **usage_monthly** with a month column)

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| day | date | no | key part | - |
| checks | bigint | no | 0 | chargeable checks |
| photos | bigint | no | 0 | - |
| rejected | bigint | no | 0 | - |

**consent_records** (Phase 3)

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| employee_id | bigint | no | foreign key | - |
| purpose | text | no | - | - |
| given_at / withdrawn_at | timestamptz | no / yes | - | - |

**deletion_records**

| Column | Data type | Null | Key / default | Description |
|---|---|---|---|---|
| external_user_id | text | no | - | the id that was deleted |
| requested_by | bigint | no | - | - |
| completed_at | timestamptz | yes | - | - |
| scope | text | no | - | templates, logs, both |

## Appendix B. Estimation drivers

Counts only; no hours or prices.

| Module | Screens (drawn / proposed) | Requirements | Workflows | Rules / formulas | Integrations | Tables | Complexity notes |
|---|---|---|---|---|---|---|---|
| M001 Platform and Tenant Management | 7 / 0 | 15 | W1 to W4 | limits, status, metering | 0 | 4 | new; metering unit open (OI-001) |
| M002 Tenant Workspace Administration | 5 / 0 | 20 | W5 to W9 | policy values, roles | 0 | 6 | new; sign-in with MFA |
| M003 Employee Enrollment | 2 / 0 | 11 | enrol, bulk | quality gate | 0 | 3 | reuse of proof of concept; bulk job new |
| M004 Recognition | 0 | 9 | 1:1, 1:N | threshold, decision | 1 | 1 | reuse of proof of concept; calibration |
| M005 Live-Person Checks | 0 | 12 | burst, single | ensemble, flow | 1 (infrared) | 0 | reuse of proof of concept; validation |
| M006 Presence Gate | 0 | 6 | gate | pose, ratio | 0 | 1 | reuse of proof of concept |
| M007 Audit, Monitoring and Reporting | 3 / 0 | 15 | export | retention, KPIs | 0 | 3 | extend |
| M008 Privacy | 0 | 12 | delete | retention | 0 | 2 | extend; DPDP roadmap |
| M009 Integration | 0 | 14 | sandbox | rejection codes | 2 | 1 | extend; terminal depends on OI-002 |
| M010 End-User Web Applications | 0 | 8 | - | - | 0 | 0 | Phase 2, not estimated |
| M011 Deployment and Tenancy | 0 | 8 | - | row-level security | 0 | 0 | new; IaC, on-premise bundle |
| M012 Non-Functional | 0 | 12 | - | targets | 0 | 0 | tests and validation |

Platform items outside the modules:

| Item | Scope |
|---|---|
| Move and harden the proof of concept | libraries, tests, migrations, remove start-up table creation  |
| Sign-in, roles and MFA | accounts, sessions, lockout, TOTP |
| Audit and notifications | audit tables, outbox, e-mail |
| Deployment | containers, Terraform, on-premise bundle, signed updates |
| CI/CD | pipeline, scans, bill of materials |
| Performance and accuracy testing | validation runs and reports (15.3) |
| Security testing | secure-coding checks; penetration test not included |
| Data migration | none; bulk enrolment from the customer's list |

Open decisions that would change the size: OI-001 (volume unit), OI-002 (terminal), G.1-03 (template protection), G.1-05 (live-person model), G.1-07 (single sign-on), the on-premise retention (OI-004).

## Appendix C. Client questionnaire

Status: **Answered**, **Assumed** (value in G.5), or **Open** (in G.3).

| ID | Question | Status | Answer or value used |
|---|---|---|---|
| Q-HOST-01 | Where to host | Assumed | AWS Mumbai or Azure Central India, vendor account (G.5-04); both are described in section 7 |
| Q-HOST-02 | Region and residency | Assumed | India; confirm (Q-011) |
| Q-HOST-03 | Who pays and operates | Assumed | vendor for cloud; customer for on-premise |
| Q-HOST-04 | Internet or VPN | Open | Q-002 |
| Q-HOST-05 | Required images, OS, databases | Open | not yet asked |
| Q-ENV-01 | Environments | Assumed | G.5-13 |
| Q-ENV-02 | Production data in test | Assumed | no; customer test set under agreement |
| Q-IAM-01 | Identity provider | Open | G.3 |
| Q-IAM-02 | Password, MFA, session policy | Assumed | G.5-05 |
| Q-IAM-03 | How users are added | Assumed | tenant administrator invites |
| Q-SEC-01 | Standards and VAPT | Open | G.5-11 |
| Q-SEC-02 | Data-protection laws | Open | DPDP assumed; Q-015 |
| Q-SEC-03 | Encryption, audit-log readers | Assumed | section 11 |
| Q-INT-01 | Systems to connect | Answered | terminal and attendance system (FRD) |
| Q-INT-02 | Network routes | Open | Q-002 |
| Q-INT-03 | E-mail, SMS channels | Assumed | e-mail only |
| Q-INT-04 | Data migration | Open | Q-010 |
| Q-VOL-01 | Users and peaks | Assumed | G.5-01, G.5-02 |
| Q-VOL-02 | Data volumes | Assumed | 300,000 images a month; 10,000 employees |
| Q-VOL-03 | Response times | Answered | FR-043 targets |
| Q-AVL-01 | Availability, support hours | Assumed | G.5-03, G.5-08 |
| Q-AVL-02 | RPO, RTO, DR | Assumed | G.5-03 |
| Q-AVL-03 | Retention | Assumed | G.5-06, G.5-07 |
| Q-DEV-01 | Where the code lives | Open | G.1-01 |
| Q-DEV-02 | CI/CD tool | Assumed | G.5-09 |
| Q-DEV-03 | Release windows | Open | not yet asked |
| Q-OPS-01 | Support model | Open | not yet asked |
| Q-OPS-02 | Existing monitoring tools | Open | not yet asked |
| Q-UX-01 | Brand guidelines | Assumed | ABC brand tokens created by Deepmindz |
| Q-UX-02 | Devices and browsers | Open | desktop browsers assumed |
| Q-UX-03 | Accessibility | Assumed | G.5-14 |
| Q-UX-04 | Languages | Open | English assumed |

## Appendix D. Linked material

| Material | Where |
|---|---|
| FDAPI FRD v0.6, workflows, IA, wireframes | the published FRD site |
| Project Structure v0.2 | shared with the delivery team |

## Appendix E. Decisions confirmed during development

This appendix records decisions taken while the service is being built. Each has an ID, the date, who confirmed it, and the value now in use. A value marked **working value** is the team's recommendation in use until the owner confirms or changes it. Every parameter listed here is meant to become an administrator setting (see E.3); until then it is a fixed value in one place in the code.

### E.1 Confirmed

| ID | Date | Decision | Value in use | Confirmed by | Where it applies |
|---|---|---|---|---|---|
| CD-01 | 7 Dec 2026 | Build order after the security foundation: the device API first, starting with enrolment | EPIC-API-01 first, then recognition, live person, presence gate | Product owner | Release plan from R14 |
| CD-02 | 7 Dec 2026 | Sprint rule | At most 10 tasks a sprint, 2 sprints a release; the baseline, the closing run and the release gate are tasks | Product owner | All sprints |
| CD-03 | 7 Dec 2026 | Database checks at every release gate | PostgreSQL 16 with pgvector in a throw-away container: migrations up, down and up again, and the isolation tests | Product owner | Release gate |
| CD-04 | 7 Dec 2026 | Build tools that start other programs follow one safe form | A fixed program name and fixed arguments only; nothing taken from input (defect DEF-SEC-005, closed) | Product owner | Build and gate scripts |
| CD-05 | 7 Dec 2026 | The reply field `template_version` is allowed in replies | Plain counter; every other name holding "template" stays hidden | Product owner | Sensitive-field rule, all replies |
| CD-06 | 7 Dec 2026 | Photo gate for enrolment: head and position limits | Face centre offset up to 25 percent; head turn (yaw) up to 25 degrees, nod (pitch) up to 20, tilt (roll) up to 20 | Product owner (agreed with the recommendation) | Enrolment photo gate |
| CD-07 | 7 Dec 2026 | Administrator sign-in limits can be changed without a release, inside fixed ranges | Failed tries before the account locks: default 5, allowed 3 to 20. Idle time before sign-out: default 15 minutes, allowed 5 to 60. Each change is audited (who, old value, new value, when); a value outside its range is refused | Product owner (agreed with the recommendation) | Admin application, EPIC-LGN-01 (US-LGN01-005), parameter list of EPIC-PLT-05 |
| CD-08 | 7 Dec 2026 | A wrong sign-in never shows whether the account exists | An unknown name, a wrong password and a locked account get the same status, text and body shape. The attempts-left figure for an unknown name is counted per name, so it counts down like a real one | Product owner (agreed with the recommendation) | Admin sign-in step 1, EPIC-LGN-01 |
| CD-09 | 7 Dec 2026 | Sign-in request limits | Step 1: 30 requests a minute from one source and 5 a minute for one user name. Step 2: 10 a minute from one source. Over the limit is 429; if the counting store is down the call is refused (503), never allowed | Product owner (agreed with the recommendation) | Admin sign-in, EPIC-LGN-01; parameter list of EPIC-PLT-05 |
| CD-10 | 7 Dec 2026 | Alert on failed administrator sign-ins | More than 10 failed sign-ins of platform or tenant administrators in 5 minutes raises an alert to the operations owner; the overall alert (more than 30 in 5 minutes) stays | Product owner (agreed with the recommendation) | Monitoring rules, `deploy/monitoring/`; parameter list of EPIC-PLT-05 |
| CD-11 | 7 Dec 2026 | Order of the sign-in work | Unlock of a locked account by an administrator, and ending an earlier session when a new one starts, are built in later sprints of EPIC-LGN-01, not in release R29 | Product owner (agreed with the recommendation) | Release plan, EPIC-LGN-01 |
| CD-12 | 7 Dec 2026 | Invitation link before the mail service exists | The one-time link of the first Super Administrator is handed to a sender function (printed on the host console); the mail service (US-LGN01-012) is planned for sprints S120 and S121 | Product owner | Admin application, EPIC-LGN-01 |
| CD-13 | 7 Dec 2026 | Address of the administrator sign-in page | The sign-in page is at `/login` (public); the older suggested `/sign-in` is dropped. The browser calls `/admin/v1/auth/login` (step 1) and `/admin/v1/auth/code` (step 2); the earlier `/admin/v1/auth/sign-in` and `/second-factor` paths are retired | Product owner | Admin application, EPIC-LGN-01 |
| CD-14 | 7 Dec 2026 | Short code length | A tenant short code is 2 to 8 letters or digits, as on the high-fidelity page (the server and the form hold the same limit) | Product owner | EPIC-PLT-01 |
| CD-15 | 7 Dec 2026 | Who the signed-in person is after a page load | After every page load the console asks the server for the role of the current session (a small read-only call); the role is not kept in the browser between loads. Hiding of buttons by role stays a convenience; the server decides each action | Product owner | Admin application, EPIC-LGN-01 |

### E.2 Working values in use, not yet confirmed

| ID | Topic | Value in use | Source |
|---|---|---|---|
| WV-01 | Enrolment photo gate: face height, sharpness, brightness, second face | Face at least 20 percent of the frame and 80 pixels; sharpness 45; brightness 38 to 225; a second face under 20 percent of the main face | Low-level design of the enrolment API |
| WV-02 | Photos in one enrolment call | 2 to 5 (`frames`) or one (`image`); `frames` wins when both are sent | Annex D and the enrolment design |
| WV-03 | Employee details (`metadata`) | Flat; at most 20 keys; values up to 200 characters; at most 4000 bytes | Team recommendation |
| WV-04 | Identifier shapes | Employee ID 1 to 64 characters; group ID is the site ID written as text; challenge ID 16 to 128 characters | Team recommendation, decision DR-08 |
| WV-05 | Status when a person to verify is not enrolled | HTTP 422 with the code USER_NOT_ENROLLED (Annex D also allows 404) | Low-level design; **open point** |
| WV-06 | Enrolment and the monthly allowance | Enrolment is not counted against the check allowance until query Q-014 is answered | Low-level design |
| WV-07 | Employee who is deactivated | Enrolment is refused with HTTP 409 (EMPLOYEE_DEACTIVATED) | Team recommendation; open point TBD-API01-03 |
| WV-08 | Repeat of the same call | Same key returns the first reply for 24 hours | Low-level design (suggested) |
| WV-09 | Live-person check on enrolment | The tenant setting decides; the caller can only make it stricter, never switch it off | Security design AC-SEC-API-01-14 |
| WV-10 | Image limits | 12 MB, 1280 pixels on the longest side, type decided by content | Security baseline settings |
| WV-11 | Words for a completed verify or identify call | `matched` or `not_matched` (a non-match is an ordinary result, HTTP 200) | Team recommendation (Annex D.2 gives `matched`) |
| WV-12 | Who sees the ranked candidates of an identify call | A device key sees the decision and the matched person only; a key with administrator scope also sees the ranked list of its own tenant and group | Security design AC-SEC-API-02-18 |
| WV-13 | Similarity | Always shown between 0.0 and 1.0 | Security design AC-SEC-API-02-15 |
| WV-14 | Match threshold | Site default 0.42; a platform minimum applies; a caller's threshold can only make matching stricter (a lower one is raised and reported) | Low-level design; open point 2 (refuse or raise) - raise is used |
| WV-15 | Search method | Exact scan below 5,000 faces in a group, index above; index search uses ef_search 40; group size is cached 60 seconds | Low-level design |
| WV-16 | Checks switched off by a tenant | Every reply and log row lists them as `checks_not_run` | Security design AC-SEC-API-02-17 |
| WV-17 | Candidates in an identify call | Default `top_k` 3; allowed 1 to 10; an empty group never matches | Low-level design |
| WV-18 | Live-person burst rules | Rule 1 frozen frames: face change below 0.45; rule 2 appearance: mean real score below 0.58, any photo below 0.42, or under half the photos real; rule 3 flat rigid motion: rigidity 0.88 or more, flow speed 1.2 or more, mean score below 0.85; rule 4 borderline: score 0.58 to 0.78, landmark movement below 0.0022, glare above 0.08; rule 5 screen glare: mean score below 0.72 and glare above 0.14 | Low-level design (proof-of-concept values, to be calibrated on the customer's pictures) |
| WV-19 | Single photo and infrared | Single photo passes at real score 0.58 or more (weaker check, marked so); infrared fails below contrast 14 or brightness outside 20 to 245, and a failed infrared check overrides a pass | Low-level design |
| WV-20 | Challenge life | 45 seconds, single use | Annex D, low-level design |
| WV-21 | What a device key sees of a live-person call | Verdict, tier, a score band (below 0.58 low, 0.58 to 0.78 borderline, 0.78 and above high) and the reason; never the number or the signals (administrator scope only) | Security design AC-SEC-API-03-16; bands are working values |
| WV-22 | Refusal texts | One fixed message and hint per Annex D.5 code; unknown codes get a generic text; no number, model or rule is ever shown | Annex D.5, security design AC-SEC-API-03-17 |
| WV-23 | Infrared switch | Off: an infrared image is ignored and the reply says so. On without an infrared check installed: the call fails closed (503) | Low-level design; tenant switch |
| WV-24 | Challenge | 45 seconds, single use, bound to the tenant of the key; unknown, expired, used and another tenant's all give the same refusal (422); asking for one counts against the key's per-minute limit and leaves one log row | Annex D, security design AC-SEC-API-03-14, -19 |
| WV-25 | Cache down | A challenge that cannot be checked refuses the call (503) and is never let through; a single photo needs the tenant's permission to the weaker tier, never the caller's | Security design AC-SEC-API-03-15 |
| WV-26 | Repeated spoof refusals | 5 spoof refusals of one key in 60 seconds raise one alert to the owner and show in the tenant log; the key is not blocked by this alone; a failing counter never changes the refusal | Security design AC-SEC-API-03-18 (suggested value) |
| WV-27 | Gate limits of a daily check | Face height 18 percent and 80 pixels, centre 32 percent, yaw 22, pitch 22, roll 20, foreground face 1.8 times the next, detector confidence 0.72; enrolment raises the height to 20 percent. Open point: the owner-confirmed enrolment photo limits (CD-06: centre 25, yaw 25, pitch 20, roll 20) differ from these in the other direction; the gate library uses the standard check values and the enrolment pipeline keeps CD-06 until the owner says how the two are to be joined | HLD 12.3 and appendix; presence gate LLD; CD-06 |
| WV-28 | Gate order and measures | Rules run in the order height, centre, head angles (yaw, pitch, roll), second face; centre offset is the larger of the sideways and up-down distance of the face centre from the frame centre in percent of the frame width or height; a face below detector confidence 0.72 is not a face; the largest face decides | Presence gate LLD (suggested order, to confirm) |
| WV-29 | Group limit overrides | Only known limit names with positive finite numbers apply; an override can never switch a rule off; a tenant or group name in a guidance request body is refused; guidance answers HTTP 200 with a hint, writes no log row and keeps nothing | Presence gate LLD, AC-SEC-API-04-02 |
| WV-30 | One current face per person | A person has many saved faces over time but exactly one current; the database enforces it with a partial unique index; every face has a version number counted per person; the old face is kept as history, not deleted | Enrolment LLD 6.3, AC-SEC-API-01-16 |
| WV-31 | Face storage and search index | 512-number vector, cosine distance, HNSW index with m 16 and ef_construction 64; the tenant of a face is read from its employee row, never from the caller; row-level security on both tables | Enrolment LLD 6.3, migration 0011 |
| WV-32 | Same person created twice at once | Two requests creating the same outside id at the same moment: one wins, the other gets 409 DUPLICATE_EMPLOYEE, is rolled back whole and may retry | Enrolment LLD, ST-API01-005-BE-07 |
| WV-33 | Wrong-key limit | 20 wrong keys in 5 minutes from one source address stop that source with 429 for the rest of the window (even a good key from it), and one alert is raised; the address is kept only as a short hash; a failing counter store refuses with 503 | Enrolment LLD, AC-SEC-API-01-12 |
| WV-34 | Size limit on the device API | The largest request body is the image limit (12 MB) as text plus 64 KB for the frame; over that is 413 before the key is checked or anything is read | Security baseline, AC-SEC-API-01-07 |
| WV-35 | Start only with approved models | The service checks every model file against its recorded checksum before the first request; a changed, unlisted or extra model file stops the start | Enrolment LLD, AC-SEC-API-01-13 |
| WV-36 | Failure codes | A service that is down (model, database, cache) is 503 SERVICE_UNAVAILABLE; any other unexpected failure is 500 with no inside detail; both use the standard body | Enrolment LLD, AC-SEC-API-01-08 |
| WV-37 | Enrolment photo choice | Every photo is judged one by one; a photo with a problem is skipped as long as one photo passes; the sharpest passing photo is the one kept; if none passes, the refusal code of the first photo is returned. A second face counts when its own height is 20 percent of the picture or more | Enrolment LLD, AC-API-01-05, AC-API-01-06 |
| WV-38 | Test keys and sandbox | A key whose id starts with `sk_test_` works only in the sandbox tenant and a live key never works there (403 both ways); sandbox calls are marked in the call log and are not counted against the monthly allowance | Enrolment LLD, AC-API-01-18 |
| WV-39 | Load test tool | The enrolment load run uses the test client already in the project (no extra tool); it reports mean, p50, p95, p99 and stage means, and states no target time because none is agreed | Enrolment LLD, AC-API-01-19 |
| WV-40 | Suspended tenant | A call of a suspended or offboarded tenant (or an unknown one) is refused with 403 TENANT_SUSPENDED before any body or picture is read; a failing status check refuses with 503 | Enrolment LLD, AC-API-01-16 |
| WV-41 | Recognition settings | Default threshold 0.42, platform minimum 0.30, top-k default 3 and limit 10, index search width 40 and exact-scan limit 5000 are read from one settings class (env prefix FDAPI_RECOGNITION_); a value out of order is refused at start | Recognition LLD, AC-API-02-06 |
| WV-42 | Deactivated people | A deactivated employee is never found by verify or identify; the search filters on active and current template | Recognition LLD, AC-API-02-05 |
| WV-43 | Processing time header | Every reply carries X-Processing-Time-Ms measured by the server; a value sent by the caller is removed | Recognition LLD, AC-API-02-07 |
| WV-44 | Refusal texts | A photo refusal with a known code gets the message and hint of the standard list; an unknown code keeps its own text | Recognition LLD, AC-API-02-07 |
| WV-45 | Log row and count | The call-log row and the usage count commit together in one unit of work; if one fails both are undone | Recognition LLD, AC-API-02-08 |
| WV-46 | Same guards on every check route | Verify and identify use the same order as enrol: key and scope, tenant from the key, tenant gate, per-key rate limit, then the body; a missing guard service refuses with 503 | Recognition LLD, AC-API-02-09, AC-API-02-11 |
| WV-47 | Result count | `top_k` is a whole number 1 to 10 (null means the default 3); verify refuses it as an unknown field | Recognition LLD, AC-API-02-10 |
| WV-48 | Search against many faces | A group under 5,000 faces is searched exactly; a bigger one by the HNSW index with `ef_search` 80 and strict order: the nearest faces of the tenant are read first (pool 50, grows 4 times to 20,000), then group and active people are kept, then the exact query if still too few | Recognition LLD, AC-API-02-10 |
| WV-49 | Search targets | On 100,000 faces: recall at least 99 percent against an exact scan and search under 5 ms; measured 99.3 percent and 3.0 ms on stand-in faces; to be re-measured on ABC photos | Recognition LLD, AC-API-02-10 |
| WV-50 | Tenant lock on faces | The tenant policy of `face_templates` compares uuid to uuid (migration 0012) so the vector index can be used; same lock, nothing bound gives no rows | Recognition LLD, AC-SEC-API-02-20 |
| WV-51 | Start-up profile | Production refuses to start with `PIPELINE_STAND_INS` on, or without `DATABASE_URL` and `REDIS_URL`; parts without a real version are not installed and their routes answer 503 | Platform runtime, change-list item 89 |
| WV-52 | Real key check and call log | Keys are read from the key table (cache hits are re-compared with the full hash), wrong keys are counted in Redis, refusals go to the audit table; every device call writes one `check_log` row under row-level security; production also needs `AUDIT_HMAC_KEY` | Platform runtime, change-list item 90 |
| WV-53 | Usage counting | `usage_monthly` counts chargeable checks for each tenant and UTC month in one upsert, in the same transaction as the call log row; counting is off until the owner names the chargeable calls (Q-014) | Platform metering, change-list item 91 |
| WV-54 | Refusals of unknown keys | A refusal with no known tenant is still audited: the application role can append tenant-less audit rows but cannot read them | Platform audit, change-list item 92 |

### E.3 Plan: make these settings

The values in E.1 and E.2 will become parameters that an administrator can read and change, with a history of who changed what and when. This work is recorded as **EPIC-PLT-05 Decision parameters as settings** (planned, not yet written). Rules for it:

- Platform-wide defaults are set by a platform administrator; a tenant may override only the values the platform marks as tenant-adjustable (for example match strictness).
- A change is audited and takes effect without a new release; a value outside its safe range is refused.
- Limits that protect security (image size, number of photos, hidden-field rules) can be tightened by a tenant but never loosened below the platform value.
- Until then, each value lives in one named place in the code, so the move to settings does not touch the logic.

New decisions are added to this appendix as they are confirmed; a changed decision keeps its ID and adds a dated line.

### E.4 Decisions from the gap analysis (CR-FDAPI-0001, 10 December 2026)

| ID | Decision | Status |
|---|---|---|
| WV-60 | Head angle is measured by a 3D fit (`solvePnP`) with the earlier estimate as fallback | Built (R103) |
| WV-61 | A dark picture never raises a pass; the pass mark may drop by a small amount, never below the platform floor | Built (R104) |
| WV-62 | The duplicate-face guard is on by default with threshold 0.52, reaches all groups of the tenant, never names the other person, and has no per-request override | Built (R105); **owner decided 10 Dec 2026: stays on**, platform-wide |
| WV-63 | The head-turn challenge stores no photo or face record, is single-use and tenant-bound, and the new burst is judged as a whole new check | Built (R106); **owner accepted the contract change 10 Dec 2026** |
| WV-66 | The flash check, the nose parallax and the setup-script flags were completed on the owner's request (R-16 to R-19); limits not tuned on real material | Built (R114, R115) |
| WV-65 | Further additions R108 to R113 are built on the recommendations R-6 to R-15 (E.5) | Built; defaults until A5 |
| WV-64 | Threshold tuning of all four on ABC's own pictures | **Pending** (no ABC pictures yet; action A5) |

### E.5 Recommendations accepted by default (R-1 to R-15, 10 to 11 Dec 2026)

The owner said "I will go with your recommendations". R-1 and R-2 were decided in so many words; the rest are defaults that can be reversed. Full list with the cost to reverse: `Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`.

| ID | Topic | Recommendation | How accepted | Built in |
|---|---|---|---|---|
| R-1 | Head-turn challenge | Treat it as a change request and record it as accepted (contract: new reply code `HEAD_TURN_CHALLENGE_REQUIRED`, new route `challenge-complete`, `details` in the error body). | Owner, 10 Dec (explicit) | R106, R107 |
| R-2 | Duplicate-face refusal | On by default for every tenant, platform-wide, threshold 0.52. A per-tenant switch later, not now. | Owner, 10 Dec (explicit) | R105 |
| R-3 | Kiosk screen (A8) | Out of Phase 1: the capture agent and the customer's own terminal cover live capture; revisit only if ABC has no terminal software of its own. | Accepted by default | Not built (A8 deferred) |
| R-4 | ABC test pictures (A5) | Use the owner's own pictures locally for a first check; keep them outside the project, never copy or publish them, record only counts and averages. Real tuning still waits for ABC's pictures. | Owner, 10 Dec (explicit) | Local check; A5 pending |
| R-5 | Platform-level face directory (A14) | No: a cross-tenant list of faces for the platform administrator is not allowed under our privacy rules (templates stay inside the tenant; the platform sees counts only). | Accepted by default | Decision only |
| R-6 | Ambiguous-match flag on identify | Flag only: `matched` is not changed by the flag (a look-alike is warned about, never silently refused) | Accepted by default (owner away) | R108 |
| R-7 | Richer burst signals: border movement and screen pattern | Build the ring and pattern signals; do not build nose parallax or the flash colour response now (no hardware to test on); leave the flash colours as they are | Accepted by default (owner away) | R109 |
| R-8 | Richer burst signals: border movement and screen pattern | New rules only refuse a burst whose score is under 0.85 (not clearly real), and reuse old reason codes, so no reply contract changes | Accepted by default (owner away) | R109 |
| R-9 | Genuine and attack benchmark: the trial runner | Do not build a second benchmark screen: the Accuracy page and its CSV export already show the figures; the missing part was the program that makes the scores | Accepted by default (owner away) | R110 |
| R-10 | Database backup and restore test | Backups stay on the India-hosted server or volume, 14 days by default, encrypted when they leave the disk; no cloud copy outside India | Accepted by default (owner away) | R111 |
| R-11 | Identify every face of one photo | Off by default and switched on by the platform owner, platform-wide; a per-tenant capability only when a customer asks for group photos | Accepted by default (owner away) | R112 |
| R-12 | Identify every face of one photo | Never ask a face in a group photo for a head turn; a refused face is simply refused | Accepted by default (owner away) | R112 |
| R-13 | Identify every face of one photo | At most 8 faces per photo, each counted as one check | Accepted by default (owner away) | R112 |
| R-14 | Extra metrics and the one-server setup script | No third-party tunnel in the setup script: data stays on the India-hosted server; a tunnel is a separate decision | Accepted by default (owner away) | R113 |
| R-15 | Extra metrics and the one-server setup script | The setup script never installs software or opens a port and never overwrites an existing settings file | Accepted by default (owner away) | R113 |

The per-tenant switch for the duplicate guard is **later, not now**.
