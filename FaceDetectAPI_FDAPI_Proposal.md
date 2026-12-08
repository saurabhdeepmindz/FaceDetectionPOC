# Product: FaceDetectAPI (FDAPI) — Architecture, Requirements & Cost Proposal

> **Document Purpose:** End-to-end technical specification, architecture rationale (Approach C), official cloud cost comparison across all 3 architectures for **300,000 requests/month**, and executive value proposition explaining why a client currently using an **Azure AI Vision / Face wrapper** should adopt **FaceDetectAPI (FDAPI)**.

---

## 1. Functional Features

**FaceDetectAPI (FDAPI)** is an API-first biometric facial recognition and anti-spoofing platform engineered to plug directly into existing biometric terminals, attendance portals, and access-control backends.

1. **Face Enrollment with Strict Quality & Anti-Spoof Gate (`POST /v1/faces/enroll`)**
   - Enrolls members against an external user ID (`external_user_id`), display name, group/site (`group_id`), and custom metadata.
   - Blocks blurry, under/over-exposed, off-center, multi-face, or spoofed (photo/phone screen) enrollment attempts before storing a versioned 128-D L2-normalized face embedding in `pgvector`.
2. **1:1 Face Verification (`POST /v1/faces/verify`)**
   - Verifies a live capture against a single enrolled user ID (ideal for card/PIN + face two-factor gate entry).
   - Returns deterministic `verified` boolean, raw cosine similarity (`0.0–1.0`), active threshold, liveness verdict, and stage timings.
3. **1:N Face Identification (`POST /v1/faces/identify`)**
   - Searches a live capture across an entire tenant/group database using a PostgreSQL `pgvector` HNSW cosine index (< 5 ms search even at 100,000+ faces).
   - Returns top-K ranked candidates, `matched_user`, and full anti-spoofing telemetry.
4. **Multi-Tier Liveness & Anti-Spoofing / Presentation Attack Detection (PAD)**
   - **Tier 2 — Multi-Frame Burst (Recommended Default):** Accepts 2–5 frames (~300 ms apart) and combines a dual-scale passive PAD ensemble (`MiniFASNetV2 + MiniFASNetV1SE`) with temporal anti-static-replay pixel MAD, micro-motion consistency, and specular glare/moiré checks to block printed passport photos, laminated ID cards, and mobile screens.
   - **Tier 1 — Single-Image Passive Fallback:** Works seamlessly when a legacy client device can only transmit 1 JPEG frame.
   - **Tier 3 — Hardware RGB + NIR (Infrared) Hook:** Optional `ir_image` input for dual-lens biometric devices where paper prints and LCD/OLED screens vanish or appear flat in Near-Infrared.
5. **Anti-Roaming & Intentional-Presence Gate**
   - Prevents passersby roaming in the background from triggering accidental detections or false matches:
     - **Proximity / Face Size Gate:** Enforces minimum face height ratio (`>= 18–20%` of frame) and pixel size.
     - **Foreground Dominance Filter:** Automatically ignores smaller background walkers (`background_faces_ignored`) when one primary user stands in front of the terminal (`primary_area / secondary_area >= 1.8x`), while blocking two equally close people (`MULTIPLE_FOREGROUND_FACES`).
     - **Central ROI Zone:** Rejects off-center edge detections (`FACE_OFF_CENTER`).
     - **5-Landmark Frontal Head-Pose Filter:** Estimates `yaw`, `pitch`, and `roll` angles (~0.1 ms) and rejects side-walking or downward-looking faces (`HEAD_TURNED_AWAY`, `HEAD_TILTED_AWAY`).
     - **Device-Side Dwell Trigger:** Live inspection helper (`POST /v1/faces/inspect-frame`) ensures a face stays aligned for ~0.6 s before firing verification.
6. **Multi-Tenant API Key Lifecycle & Metering**
   - Self-service API key creation, prefix inspection, per-key RPM rate limits, and instant revocation (`GET/POST/DELETE /v1/api-keys`).
   - Immutable verification/spoof audit logs (`GET /v1/telemetry/logs`) and real-time KPI rollups (`GET /v1/telemetry/summary`).
7. **Privacy & Right-to-Delete (`DELETE /v1/faces/{external_user_id}`)**
   - Instant erasure of biometric templates per tenant/group for India DPDP Act 2023 / GDPR compliance.

---

## 2. Non-Functional Requirements (NFRs)

### 2.1 Scalability
- **Target Workload:** **300,000 requests/month** (~10,000/day; `0.12 req/sec` 24h average; **10–15 req/sec peak burst** during morning/evening shift check-ins across gates).
- **Stateless Horizontal Scaling:** Inference API workers hold zero session state (ONNX models loaded in memory at boot). Behind a Load Balancer / Kubernetes HPA (or AWS ECS/Azure Container Apps), pods auto-scale smoothly from **2 replicas (off-peak)** to **6–8 replicas (shift rush)**.
- **Non-Blocking Async Execution:** All CPU/GPU-bound OpenCV + ONNX Runtime inference executes in bounded worker thread pools (`asyncio.to_thread`) with thread-local detector/recognizer instances — preventing event-loop stalls under concurrent bursts.
- **Sub-Millisecond Lookup Tier:** Redis caches SHA-256 API key validations (60 s TTL) and enforces atomic per-key rate limits; PostgreSQL `pgvector` HNSW indexes keep 1:N matching at `O(log N)` instead of full-table scans.

### 2.2 Security

#### A. Authentication & Authorization
- **Cryptographic API Keys:** Issued in `sk_live_<24-hex-keyId>.<64-hex-secret>` format. The raw secret is displayed **once** at creation and **never stored in plaintext** — only its **SHA-256 hash** is persisted.
- **Constant-Time Verification:** Key hash comparison uses `hmac.compare_digest` to prevent timing side-channel attacks.
- **Strict Multi-Tenant Isolation:** Every database query (`enrolled_faces`, `verification_logs`, `api_keys`) is strictly scoped by the authenticated `tenant_id` derived from the verified API key (never trusted from request payloads).
- **Per-Key Rate Limiting:** Atomic Redis fixed-window RPM quotas return standard `429 Too Many Requests` with `X-RateLimit-Limit` and `X-RateLimit-Remaining` headers.

#### B. Encryption & Biometric Data Privacy
- **In Transit:** Mandatory **TLS 1.3 (HTTPS)** at the ingress/load balancer for all client-to-API, API-to-DB, and API-to-Redis links.
- **At Rest:** **AES-256** disk and backup encryption for PostgreSQL (`pgvector` biometric embeddings) and audit stores (AWS KMS / Azure Key Vault / LUKS on-prem).
- **Zero Raw Image Persistence (RAM-Only Processing):** Live verification images are decoded strictly in RAM (`io.BytesIO`), scored, and immediately garbage-collected — **no biometric photos are written to disk**, eliminating PII leakage and storage bloat.
- **Versioned Mathematical Templates Only:** Only irreversible 128-D float vectors stamped with `embed_model_version` are persisted; original faces cannot be reconstructed directly from the stored vectors.

#### C. OWASP API Security Top 10 Alignment
| OWASP Risk | FDAPI Mitigation |
| --- | --- |
| **API1: Broken Object Level Authorization (BOLA)** | All face CRUD, verify, identify, and log queries enforce `WHERE tenant_id = <key.tenant_id>`. |
| **API2: Broken Authentication** | SHA-256 hashed API keys, constant-time compare, instant Redis cache invalidation on revoke, `401` fail-closed. |
| **API3: Broken Object Property Level Auth** | Strict Pydantic v2 response filtering — raw `embedding` vectors and `key_hash` are never returned by list/verify APIs. |
| **API4: Unrestricted Resource Consumption** | Redis per-key RPM rate limits, 12 MB decoded image cap, 1280 px auto-downscale, 50 MB gzip bomb cap (`413 Payload Too Large`). |
| **API5: Broken Function Level Authorization** | Key revocation prohibits self-revocation; admin/tenant management separated cleanly from inference paths. |
| **API7: Server-Side Request Forgery (SSRF)** | API accepts inline base64/binary payloads only — **never fetches client-supplied remote image URLs**. |
| **API8: Security Misconfiguration** | Explicit CORS allowlist, minimal `python:3.12-slim` headless container, zero committed secrets, pre-baked offline models. |
| **API9/10: Inventory & Logging/Monitoring** | Auto-generated OpenAPI 3 (`/docs`), `X-Request-Id` tracing, immutable `verification_logs`, and Prometheus `/metrics`. |

### 2.3 Performance Benchmarks

#### Measured Live CPU Benchmarks (FDAPI POC — Docker on CPU, No GPU)
| Pipeline Operation | Measured Latency (Warmed CPU) | Breakdown |
| --- | ---: | --- |
| **Tier 1 Passive Liveness (`MiniFASNetV2 + V1SE`)** | **31.9 ms** | Decode `2.0 ms` • Detect/Gate `9.3 ms` • Liveness `19.4 ms` |
| **1:1 Face Verification (`YuNet + SFace`)** | **60.6 ms** | Decode `2.1 ms` • Detect/Gate `13.6 ms` • Embed `40.2 ms` |
| **1:N Identification (3-Frame Burst + `pgvector` HNSW)** | **103.6 ms** | Decode `5.9 ms` • 3× Gate `47.0 ms` • Embed `45.8 ms` • HNSW Search `3.1 ms` |
| **Full Tier 2 Burst + Liveness + 1:N Identify (Projected)** | **~145–180 ms (CPU)** / **~20–30 ms (T4 GPU)** | Heavy embedding runs **only once** on the sharpest valid burst frame |

#### Throughput & Accuracy Targets
- **Throughput per Node:** 1× 8-vCPU node (`c7i.2xlarge` / `F8s_v2`) sustains **15–25 req/sec** (~40M+ req/month raw capacity); 1× NVIDIA T4 GPU sustains **40–60 req/sec** (~100M+ req/month capacity).
- **Recognition Accuracy:** OpenCV SFace achieves **99.60% LFW** (5-point affine aligned); target production operating point **FAR < 0.01%**, **FRR < 1.5%** (tunable via `RECOGNITION_THRESHOLD`).
- **Anti-Spoofing Targets:** **APCER** (spoofs falsely accepted) `< 2–5%` on Tier 2 burst (passport photos / ID cards / static phone screens), **BPCER** (genuine users falsely rejected) `< 2%`.

---

## 3. Architecture (Selected: Approach C)

### 3.1 Architecture Options Evaluated (A vs B vs C)

| Dimension | Approach A: 3rd-Party Cloud Wrapper (Azure Face / AWS Rekognition) | Approach B: Legacy Monolith Reuse (`prod/` TensorFlow Stack) | Approach C: **FDAPI New Series (Clean ONNX Engine + Cherry-Pick)** ⭐ |
| --- | --- | --- | --- |
| **Core Engine** | Black-box Azure / AWS APIs | TensorFlow 2.16 + MTCNN + keras-facenet + NestJS + MongoDB + 2 React SPAs | Python 3.12 + FastAPI + **ONNX Runtime** + `pgvector` + Redis |
| **Liveness / Anti-Spoofing** | Strong, but forces Client SDK lock-in & costs **$15–$15.50 / 1K tx** | **0% implemented** (accepts passport photos) | **Tier 2 (3-frame) + Tier 1 (1-frame) + Tier 3 (IR hook)** built-in |
| **Anti-Roaming Gate** | Not built-in (bills every passerby frame) | Enrollment-only; no pose or foreground filter | Full 5-point gate (size, ROI, yaw/pitch/roll, background ignore) |
| **On-Premise Delivery** | ❌ **Impossible** for Azure/AWS Liveness | ⚠️ Heavy (>2 GB TF image, 5 containers, UI bloat) | ✅ **41 MB pre-baked models**, 1-command air-gapped Docker/Helm |
| **Cost @ 300K req/mo** | **$4,650 – $5,100 / month** | ~$650 – $1,100 / month (heavy CPU, slow) | **$380 – $550 / month (CPU HA)** or **$0 cloud bill On-Prem** |
| **What We Reused** | None | Entire legacy codebase (+ 7 P0 security bugs & 49–85% dead UI code) | **Cherry-picked only proven patterns** from `prod/`: SHA-256 `sk_*` keys, quality error codes, provider contract, gzip middleware, log schemas |

### 3.2 Approach C — Part 1: Vision Models & ML Pipeline

All **4 vision models** are **100% commercial-safe (MIT / Apache-2.0)**, pre-baked inside the Docker image (**~41 MB total**), and run on **ONNX Runtime / OpenCV DNN** (avoiding non-commercial research-only InsightFace `buffalo_l` packs).

| Stage | Model & Artifact | Size | License | Function |
| --- | --- | ---: | --- | --- |
| **1. Detection & Pose** | **OpenCV YuNet** (`face_detection_yunet_2023mar.onnx`) | 228 KB | **MIT** | Bounding box + 5 facial landmarks → Anti-Roaming Gate (`size`, `ROI`, `yaw/pitch/roll`, foreground dominance) |
| **2. Liveness (Tight Crop)** | **MiniFASNetV2** (`MiniFASNetV2.onnx`, `2.7×` crop, `80×80` BGR) | 1.7 MB | **Apache-2.0** | Skin texture, print halftone, paper/screen surface artifacts |
| **3. Liveness (Wide Crop)** | **MiniFASNetV1SE** (`MiniFASNetV1SE.onnx`, `4.0×` crop, `80×80` BGR) | 1.7 MB | **Apache-2.0** | Phone bezel, passport/ID card edges, lighting inconsistency |
| **4. Alignment & Embedding** | **OpenCV SFace** (`face_recognition_sface_2021dec.onnx`, MobileFaceNet) | 37 MB | **Apache-2.0** | 5-point affine alignment (`112×112`) → 128-D L2-normalized embedding (**99.60% LFW**) |

```mermaid
flowchart LR
    Device["Biometric Device / Client App"] -->|"HTTPS + X-API-Key (Gzipped 1 Frame, 3-Frame Burst, or +IR)"| API["FDAPI FastAPI Gateway"]
    API -->|"Sub-1ms Auth + RPM Quota"| Redis[("Redis Cache")]
    API -->|"Stage 1: YuNet ONNX (~10ms)"| Gate["5-Point Anti-Roaming & Quality Gate"]
    Gate -->|"Pass (BG walkers ignored)"| Live["Stage 2: Multi-Tier Liveness (MiniFASNet V2+V1SE + Temporal MAD + IR Hook)"]
    Live -->|"LIVE Confirmed"| Rec["Stage 3: 5-pt Align + SFace 128-D Embedder (Sharpest Frame Only)"]
    Rec -->|"Stage 4: HNSW Cosine Search (~3ms)"| DB[("PostgreSQL 16 + pgvector")]
    API -->|"Async Audit + Metrics"| Obs["Verification Logs + Prometheus / Grafana"]
```

### 3.3 Approach C — Part 2: API Exposure Layer
- **Clean RESTful Interface:** Built with **FastAPI (Python 3.12)** + Pydantic v2 validation + auto-generated **OpenAPI 3 / Swagger UI (`/docs`)**.
- **Single Unified Contract for All 3 Liveness Tiers:** Clients call the same `/v1/faces/identify` or `/v1/faces/verify` endpoint — passing `frames: [f1, f2, f3]` activates **Tier 2**, passing `image` activates **Tier 1**, and adding `ir_image` activates **Tier 3**.
- **Bandwidth & Latency Optimizations:** Bidirectional Gzip compression (`GzipRequestMiddleware` + `GZipMiddleware`) cuts base64 image payload transfer by ~30–40%, and recognition embedding runs **only on the sharpest burst frame**.
- **Observability Out-of-the-Box:** Every response includes `X-Request-Id`, `X-Process-Time-Ms`, `X-RateLimit-Remaining`, and `stage_timings_ms`, backed by Prometheus histograms at `/metrics`.

### 3.4 Deployment Strategy (Dual-Delivery from One Codebase)

| Delivery Mode | Target Infrastructure | How It Deploys | Best Fit For Client |
| --- | --- | --- | --- |
| **Option 1: Cloud Hosted SaaS API** | AWS ECS/EKS, Azure AKS/Container Apps, or GCP Cloud Run/GKE (India Mumbai / Central India region) | CI/CD pushes immutable container images; HPA scales `api` pods from 2 → 8 on CPU/RPS; Managed PostgreSQL (`pgvector`) + Managed Redis + TLS ALB | Zero ops for client; pay-per-tier monthly SaaS pricing |
| **Option 2: Air-Gapped On-Premise Container** | Client's own Linux server or Private VPC (1× 8-core CPU server or 1× NVIDIA T4/RTX GPU box) | Single `docker compose up -d` or Helm Chart; all 4 ONNX models (~41 MB) are **pre-baked inside the image** — zero outbound internet needed | Strict biometric data sovereignty, zero per-request cloud fees, annual license + AMC |

---

## 4. API Details

### 4.1 Complete Endpoint Catalog
| Method & Path | Auth | Purpose |
| --- | --- | --- |
| `POST /v1/faces/enroll` | `X-API-Key` | Enroll/update user face with Quality + Liveness gate into `pgvector` |
| `POST /v1/faces/verify` | `X-API-Key` | **1:1 Verification** (Anti-Roaming + Tier 2/1/3 Liveness + SFace match) |
| `POST /v1/faces/identify` | `X-API-Key` | **1:N Identification** (Anti-Roaming + Tier 2/1/3 Liveness + HNSW top-K search) |
| `POST /v1/faces/liveness` | `X-API-Key` | Standalone liveness / anti-spoofing check (Tier 2 / 1 / 3) |
| `POST /v1/faces/inspect-frame` | `X-API-Key` | Ultra-fast (~15 ms) webcam guide for dwell trigger & anti-roaming overlay |
| `GET /v1/faces` | `X-API-Key` | List enrolled members for tenant/group (embeddings never leaked) |
| `DELETE /v1/faces/{external_user_id}` | `X-API-Key` | Delete member biometric template (DPDP / GDPR compliance) |
| `GET /v1/telemetry/summary` & `/logs` | `X-API-Key` | Live KPI rollups (spoofs blocked, roaming filtered, p95 latency) & audit logs |
| `GET/POST/DELETE /v1/api-keys` | `X-API-Key` | Create (one-time secret), list, and revoke tenant API keys |
| `GET /health/live`, `/health/ready`, `/metrics` | Public / Internal | Kubernetes probes, model license manifest, and Prometheus metrics |

### 4.2 Sample Request & Response (`POST /v1/faces/identify` — Tier 2 Burst)
**Request:**
```json
{
  "group_id": "hq-gate-1",
  "frames": ["<base64_frame_1>", "<base64_frame_2>", "<base64_frame_3>"],
  "threshold": 0.42,
  "require_liveness": true,
  "enforce_anti_roaming": true
}
```

**Response (`200 OK`):**
```json
{
  "request_id": "req_8f2c4a1d9b0e317a",
  "status": "matched",
  "matched": true,
  "threshold": 0.42,
  "embed_model_version": "sface-2021dec-onnx-v1",
  "anti_roaming": {
    "passed": true,
    "background_faces_ignored": 1,
    "metrics": { "face_height_ratio": 0.34, "yaw_deg": 2.1, "pitch_deg": 4.3, "sharpness": 248.5 }
  },
  "liveness": {
    "is_live": true,
    "tier_used": "tier2_multi_frame",
    "score": 0.8642,
    "reason": "LIVE_MULTI_FRAME_VERIFIED",
    "model_version": "minifasnet-v2-v1se-onnx-v1"
  },
  "matched_user": {
    "external_user_id": "EMP-1001",
    "full_name": "Sarthak Parashar",
    "cosine_similarity": 0.9124
  },
  "stage_timings_ms": {
    "decode_ms": 4.8,
    "detect_gate_ms": 38.2,
    "liveness_ms": 58.1,
    "embed_ms": 42.6,
    "vector_search_ms": 3.1,
    "total_ms": 148.4
  }
}
```

### 4.3 Deterministic Rejection Codes
- **Anti-Roaming / Quality:** `NO_FACE`, `ROAMING_TOO_FAR`, `FACE_OFF_CENTER`, `HEAD_TURNED_AWAY`, `HEAD_TILTED_AWAY`, `MULTIPLE_FOREGROUND_FACES`, `TOO_BLURRY`, `TOO_DARK`, `TOO_BRIGHT`
- **Anti-Spoofing:** `SPOOF_DETECTED_MULTI_FRAME_PAD`, `SPOOF_DETECTED_PASSIVE_PAD`, `STATIC_REPLAY_DETECTED`, `SCREEN_GLARE_SPOOF_SUSPECTED`, `IR_NO_LIVE_FACE`, `IR_FLAT_SURFACE_SPOOF`
- **Security / Quota:** `401 MISSING_API_KEY` / `INVALID_API_KEY`, `413 PAYLOAD_TOO_LARGE`, `429 RATE_LIMIT_EXCEEDED`

---

## 5. Environment

### 5.1 Software Stack
- **Inference Engine:** Python `3.12-slim`, FastAPI `0.115`, Uvicorn (`--workers 2+`), ONNX Runtime `1.21`, OpenCV Headless `4.11`, Pillow `11.1`, Prometheus Client.
- **Vector & Relational Store:** PostgreSQL `16` with `pgvector` extension (HNSW cosine index).
- **Cache & Rate Limiter:** Redis `7-alpine`.
- **Edge / Demo Console:** Nginx `1.27-alpine` reverse proxy.

### 5.2 Environment & Hardware Sizing Matrix
| Environment | Compute | Database & Cache | Target Capacity |
| --- | --- | --- | --- |
| **Local / POC (Current)** | Docker Desktop (4 vCPU, 4 GB RAM) | Containerized `pgvector` + Redis | Demo & functional validation (~10 RPS) |
| **Staging / QA** | 1× 4 vCPU / 8 GB RAM VM | Managed Postgres (2 vCPU) + Redis Basic | Integration, golden dataset eval & load testing |
| **Production Cloud — CPU HA** | 2× 4–8 vCPU nodes (HPA up to 6 nodes) — Azure `Standard_D4s_v5` / `F8s_v2` or AWS `c7i.xlarge` / `c7i.2xlarge` | Managed PostgreSQL HA (`pgvector`) + Redis HA + ALB | **300K → 5M req/month** (30–60 RPS burst) |
| **Production Cloud — GPU HA** | 1–2× NVIDIA T4 nodes — Azure `Standard_NC4as_T4_v3` or AWS `g4dn.xlarge` | Managed PostgreSQL HA (`pgvector`) + Redis HA + ALB | **30M → 100M req/month** (40–100+ RPS burst) |
| **Client On-Premise Server** | 1× 8-core x86_64 Linux server (16 GB RAM, optional RTX/T4 GPU) | Local Docker/K8s Postgres + Redis (SSD + encrypted backups) | **300K → 3M req/month** zero cloud dependency |

### 5.3 Configuration & Secrets Governance
- All tunable thresholds (`RECOGNITION_THRESHOLD`, `LIVENESS_PASSIVE_THRESHOLD`, `ANTI_ROAMING_*`, `RATE_LIMIT_RPM`) are injected via environment variables — zero code changes needed to calibrate per client site.
- Production secrets (`DATABASE_URL`, `REDIS_URL`, `ADMIN_MASTER_KEY`, TLS certs) are injected via **Azure Key Vault / AWS Secrets Manager / Kubernetes Secrets** — never committed to Git.

---

## 6. Testing Strategy

1. **Automated Unit & API Integration Testing (`pytest` + `httpx`)**
   - Auth guard (`401` on missing/invalid/revoked keys), Redis rate limiting (`429`), gzip decompression & 50 MB bomb rejection (`413`), malformed base64 (`400`), tenant isolation cross-access denial, and full `Enroll → Identify → Verify → Delete` lifecycle.
2. **Biometric & Anti-Spoofing Golden Dataset Evaluation (MLOps Gate)**
   - Before every model or threshold release, run an automated benchmark suite across real office/gate conditions:
     - **Genuine Set (BPCER / FRR):** Real employees across bright sunlight, dim corridors, glasses, facial hair, slight pose variations.
     - **Impostor Set (FAR):** Cross-matching 1,000+ non-matching face pairs to verify `FAR < 0.01%`.
     - **Spoof Attack Set (APCER):** Printed matte/glossy passport photos, laminated employee ID cards, mobile phone OLED/LCD photo displays, identical-frame API replays, and blank/flat IR frames.
     - **Anti-Roaming Set:** Background people walking behind the primary user, distant passersby (< 18% frame height), and side-walking heads (`yaw > 25°`).
3. **Load, Concurrency & Soak Testing (`k6` / `Locust`)**
   - Simulate realistic morning shift rush (**15 RPS sustained for 30 min** + **50 RPS peak spike**) verifying `p95 latency < 250 ms`, `0% 5xx errors`, stable RAM usage (confirming zero raw-image memory leaks), and HPA autoscaling recovery.
4. **Security & OWASP Verification**
   - Container vulnerability scanning (`Trivy`), dependency audit (`pip-audit`), OWASP API Top 10 checklist verification, and penetration test of API-key & tenant boundaries.

---

## 7. Cost Comparison — All 3 Architectures (300,000 Requests / Month)

> **Workload Baseline:** **300,000 verification requests/month** (10,000/day, peak rush 10–15 req/sec). All cloud prices below are verified against official provider pricing pages (East US / standard Linux 730 hrs/month baseline).

### 7.1 Side-by-Side Cost Table (Monthly & Annual)

| Architecture | Infrastructure / Billing Model | Monthly Cost @ 300K req | Cost per Request | 1-Year Cost | On-Prem Ready? |
| --- | --- | ---: | ---: | ---: | :---: |
| **Arch A1: Azure AI Face + Liveness Wrapper** *(Client's current ecosystem + Liveness)* | Azure Face Liveness + Verify (`$15.50 / 1K tx`) + optional 1:N Identify (`$1.00 / 1K tx`) | **$4,650 – $4,950 / mo** *(~₹3.9L – ₹4.2L/mo)* | **$0.0155 – $0.0165** *(~₹1.30 – ₹1.40)* | **$55,800 – $59,400 / yr** | ❌ No |
| **Arch A2: AWS Rekognition + Face Liveness** | `SearchFacesByImage` (`$1.00 / 1K` = `$300`) + `Face Liveness` (`$15.00 / 1K` = `$4,500`) | **$4,800 / mo** *(~₹4.0L/mo)* | **$0.0160** *(~₹1.35)* | **$57,600 / yr** | ❌ No |
| **Arch B: Legacy TensorFlow Stack (`prod/` patched)** | Heavy TF 2.16 CPU nodes (3–4× 8-vCPU needed for bursts) + MongoDB + 5 containers | **~$750 – $1,100 / mo** *(+ high maintenance debt)* | **$0.0025 – $0.0037** | **$9,000 – $13,200 / yr** | ⚠️ Bloated |
| **Arch C (FDAPI) — Hosted CPU HA (Recommended)** ⭐ | 2× Azure `Standard_D4s_v5` (`2 × $140` on-demand, or `2 × $86.50` 1-yr RI) **OR** 2× AWS `c7i.xlarge` + Managed PG (`pgvector`) + Redis + LB + Monitoring | **$380 – $550 / mo** *(~₹32K – ₹46K/mo)* | **$0.0013 – $0.0018** *(~₹0.11 – ₹0.15)* | **$4,560 – $6,600 / yr** | ✅ Same Image |
| **Arch C (FDAPI) — Hosted GPU HA (Ultra-Scale)** | 1–2× NVIDIA T4 (`Azure NC4as_T4_v3` `$384` OD / `$226` 1-yr RI, or `AWS g4dn.xlarge` `$384` OD / `$242` 1-yr RI) + Managed PG + Redis + LB | **$600 – $950 / mo** *(~₹50K – ₹80K/mo)* | **$0.0020 – $0.0032** *(~₹0.17 – ₹0.27)* | **$7,200 – $11,400 / yr** | ✅ Same Image |
| **Arch C (FDAPI) — Client On-Premise** | Deployed on client's own 8-core server (or 1× `Standard_F8s_v2` @ `$247/mo`) | **$0 per-request API fee** *(License + AMC model)* | **~Fixed / Near-Zero** | **License + AMC only** | ✅ Air-Gapped |

### 7.2 Commercial Win-Win Pricing Example (Hosted SaaS Option)
- **Client's cost on Azure Face + Liveness:** **~$4,650–$4,950 / month** (~$56K/year)
- **Our FDAPI Hosted Infra Cost (CPU HA):** **~$450 / month**
- **Proposed Client SaaS Quote (Example @ $0.005/req = $1,500/month for 300K tier):**
  - **Client saves ~$3,150–$3,450 / month (~$38,000+ / year = 68% cost reduction!)**
  - **Our gross margin stays ~70%** while scaling effortlessly as client grows to 1M+ requests/month.

### 7.3 Official Pricing Sources Cited
1. **Microsoft Azure AI Face API & Face Liveness Pricing** (`$1.00 / 1K` standard S0 Detect/Verify/Identify; `$15.00 / 1K` Face Liveness; `$15.50 / 1K` Face Liveness + Verification):
   - https://azure.microsoft.com/en-us/pricing/details/cognitive-services/face-api/
2. **Microsoft Azure Virtual Machines Pricing** (`Standard_D4s_v5` `$140.16/mo` OD / `$86.50/mo` 1-yr RI; `Standard_F8s_v2` `$246.74/mo` OD; `Standard_NC4as_T4_v3` `$383.98/mo` OD / `$225.75/mo` 1-yr RI):
   - https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/
3. **AWS Rekognition & Face Liveness Pricing** (`SearchFacesByImage` `$0.001/image` first 1M; `Face Liveness` `$0.015/check` first 500K; face metadata `$0.01/1K/mo`):
   - https://aws.amazon.com/rekognition/pricing/
4. **AWS EC2 On-Demand & Reserved Pricing** (`c7i.2xlarge` `$260.61/mo` OD / `$172.40/mo` 1-yr RI; `g4dn.xlarge` `$384.00/mo` OD / `$241.60/mo` 1-yr RI):
   - https://aws.amazon.com/ec2/pricing/on-demand/

---

## 8. Why Client Will Switch From Their Current Azure Vision Wrapper to FaceDetectAPI (FDAPI)

Even though the client already uses an **Azure Vision / Face wrapper**, moving to **FaceDetectAPI (FDAPI)** solves **7 concrete business and technical blockers** that Azure cannot solve cost-effectively:

| # | Pain Point with Client's Current Azure Wrapper | How FaceDetectAPI (FDAPI) Solves It |
| --- | --- | --- |
| **1. 10×–15× Bill Shock When Adding Liveness** | Basic Azure Face Detect/Identify costs `$1/1K` (~`$300–$600/mo`), **with zero anti-spoofing**. The moment client enables **Azure Face Liveness** to stop passport-photo fraud, Azure jumps to **`$15.50 / 1K`** = **`$4,650–$4,950/month` (~₹4 Lakh/mo)**! | FDAPI includes **Tier 2 + Tier 1 + Tier 3 Liveness** at **`$0.0013–$0.0018/req` infra** — delivering **65–85% annual savings ($38K–$50K/year)** even at managed SaaS pricing. |
| **2. Azure Liveness CANNOT Run On-Premise** | Microsoft **does not offer an on-premise Docker container** for Azure Face Liveness — every check must stream live frames/video to Azure Cloud. Client loses their On-Premise option completely. | FDAPI ships as a **self-contained Docker/Helm image with 41 MB pre-baked ONNX models** — runs **100% air-gapped on-premise** OR cloud-hosted with zero code change. |
| **3. Azure Liveness Breaks Simple REST Wrappers (SDK Lock-In)** | Azure Face Liveness cannot be invoked by simply POSTing frames from a custom backend or Linux biometric terminal — Microsoft mandates embedding their proprietary **Azure Face Client SDK** (Android/iOS/Web). | FDAPI is a **pure, vendor-agnostic REST API** (`POST /v1/faces/identify` with 3-frame burst or 1-frame fallback) — integrates into any hardware kiosk, web app, or backend in hours. |
| **4. Azure Charges for Every Roaming & Failed Frame** | Azure has no built-in kiosk anti-roaming gate and **bills for every transaction** (including passersby, blurry frames, and failed spoof retries). Background traffic at busy entry gates can easily double their 300K bill to **$9,000+/mo**. | FDAPI's **5-Point Anti-Roaming Gate** (face size, center ROI, 5-landmark `yaw/pitch/roll`, foreground dominance ignoring background walkers, + dwell trigger) filters roaming noise upfront and prevents wasted billing. |
| **5. Limited Access Gating & 10 TPS Default Ceiling** | Azure Face API & Liveness require formal Microsoft **Limited Access approval** (slow compliance hurdles) and default to **10 TPS on S0**, risking throttling during morning shift rush. | Zero vendor approval delays, immediate horizontal scaling to **30–60+ RPS**, and full control over SLAs. |
| **6. Biometric Data Sovereignty (DPDP Act 2023)** | Every employee face image/video session leaves the client's boundary into Microsoft's multi-tenant AI endpoints. | FDAPI processes live frames **strictly in RAM** (zero disk writes), stores only irreversible versioned vectors in client's region or own data center, and provides instant `DELETE /v1/faces/{id}`. |
| **7. Zero Hardware / Site Customizability in Azure** | Azure is a black box — cannot plug in client's **NIR/IR dual-lens biometric camera** or tune pose/glare/liveness thresholds for specific Indian factory/office lighting. | FDAPI offers a ready **Tier 3 RGB+IR hook**, configurable env thresholds per site, and white-label full IP control. |

### Executive Bottom Line for Monday's Pitch
> *"Aapka current Azure wrapper basic face detection ke liye theek tha, par jaise hi aap **anti-spoofing (liveness)** aur **anti-roaming** add karoge, Azure ka bill **~$500/mo se seedha ~$4,800/mo** jump kar jayega, aapko mandatory Microsoft SDK lock-in milega, aur **On-Premise deployment impossible** ho jayega. **FaceDetectAPI (FDAPI)** aapko **ek clean REST API** deta hai jisme Multi-Tier Liveness + Anti-Roaming built-in hai, **65–85% kam cost** par, aur **Cloud ya On-Premise** dono mein deploy ho sakta hai."*
