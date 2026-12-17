# FDAPI on AWS: step-by-step deployment guide

Version 0.1 · 17 December 2026 · Region ap-south-1 (Mumbai) · Written for the person who will build and hand over the AWS environment (a cloud or DevOps engineer, with the owner approving the decisions in section 1).

Companion files in this folder: `AWS-DEPLOYMENT-CHECKLIST.xlsx` (the same steps as a tick-sheet with Done and Notes columns) and `AWS-DEPLOYMENT-GUIDE.html` (this guide for easy reading).

> **What is verified and what is not.** The application side (containers, settings, health checks, migrations, backups, production profile) comes from the repository and the runbooks and has run on Railway and on a laptop. **Nothing has been run on AWS yet.** Every AWS-specific step below is a plan built from the HLD (section 7) and the capacity annex (Annex F). Steps marked **[verify]** are the ones where the first real run may need a change; write what you found in the Notes column of the checklist.

---

## 1. Decisions to take before starting

| # | Decision | Recommended default | Who |
|---|---|---|---|
| D1 | Region | ap-south-1 (Mumbai). The owner decision is "hosting in India" and HLD section 7 assumes it. | Owner |
| D2 | AWS account | A new account (or organisation member) used only for FDAPI, owned by the party that will run it. HLD says "vendor production account (placeholder)"; the customer's own account is possible with the same design. | Owner |
| D3 | Path | **Path A**: one EC2 server running the existing compose stack (fast, cheapest, one server to patch). **Path B**: managed services (ECS Fargate, RDS, ElastiCache, ALB) as drawn in HLD section 7. Start with A for a pilot, move to B for production with availability targets. | Owner |
| D4 | Public name | A DNS name such as `fdapi.<company-domain>`; the console is the only public service. | Owner |
| D5 | Mail | Office 365 SMTP (owner decision 10 Dec); SES is the AWS alternative. | Owner |
| D6 | Open product decisions | PLT-05, TEN-06, PLT-01 (`TENANT_PURGE_ENABLED`, off by default) and the provider papers (encryption at rest, backup retention, restore test, deletion) stay open; they do not block the build. | Owner |
| D7 | Backups | Kept in the same India region (owner decision). They hold face templates, so encrypt them. | Owner |

## 2. What runs where

| Part | Image / source | Port | Public? | Memory to plan |
|---|---|---|---|---|
| console (Next.js) | `source-code/frontend/Dockerfile` | 3000 | **Yes** (through HTTPS) | 0.5 vCPU, 1 GB |
| admin_api | `source-code/backend/Dockerfile`, command `uvicorn apps.admin_api.asgi:app` | 8000 | Only through the console, which forwards its calls | 1 vCPU, 2 GB |
| recognition_api (device API) | same image, default command | 8000 (8020 on the host in compose) | Yes, for gate PCs and terminals (HTTPS) | 4 vCPU, 8 GB per copy (Annex F); real models need about 2 GB at least |
| PostgreSQL 16 with pgvector | `pgvector/pgvector:pg16` or RDS | 5432 | No | start `db.m6g.large` (Annex F) |
| Redis 7 | `redis:7` or ElastiCache | 6379 (TLS) | No | `cache.t4g.small` is plenty |
| migrate | same backend image, one-off | - | No | runs `alembic upgrade head` and exits |
| worker and scheduler | `apps/worker`, `apps/scheduler` in the backend image | - | No | Annex F: 2 vCPU, 4 GB; the scheduler runs one task at a time. Not part of the current compose file; see step B-9 |

Models (4 ONNX files, about 0.3 GB on disk) sit in `source-code/models`. They are fetched once with `bash models/fetch-models.sh`, checked against `models.manifest.json` (SHA-256), copied into the backend image by the Dockerfile and, in compose, also mounted read-only. If a model file changes, the recognition API stops by design.

Sizing reference (Annex F): one 8-core server carries 10 to 15 checks a second with headroom; the planning volume is 300,000 images a month. Two recognition copies are for availability, not for load.

## 3. Settings you will need (names only; never paste values into chat, tickets or git)

Create these once and keep them in AWS Secrets Manager or in `.env.deploy` (mode 600) on the server:

| Setting | What it is |
|---|---|
| `RELEASE` | the image tag you deploy (for example `R129`) |
| `CONSOLE_BASE_URL` | the public https address, no trailing slash; also used for `CORS_ALLOWED_ORIGINS` |
| `POSTGRES_PASSWORD` | owner password of the database |
| `FDAPI_APP_PASSWORD`, `FDAPI_PLATFORM_PASSWORD`, `FDAPI_RETENTION_PASSWORD` | the three application database roles |
| `AUDIT_HMAC_KEY` | 32 or more random characters; signs the audit log and derives other signing secrets. **Cannot be recovered. Same value on every copy.** |
| `SECRET_CIPHER_KEY` | exactly 32 random bytes as base64 (`openssl rand -base64 32`). **Cannot be recovered.** |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD`, `SMTP_FROM` | mail |
| `ENVIRONMENT=production`, `DATABASE_SSL_MODE=verify-full`, `REDIS_TLS=true`, `HSTS_ENABLED=true`, `DEBUG=false`, `DOCS_ENABLED=false` for the admin API | the production profile; the admin API refuses to start when any of them is open, when a secret still looks like an example, or when the origin is a wildcard |
| `DATABASE_URL`, `PLATFORM_DATABASE_URL`, `REDIS_URL` (`rediss://`), `TLS_CA_FILE` | connections |
| `TRUSTED_PROXIES` | exact addresses of the proxies allowed to say "this was https" |
| `PIPELINE_STAND_INS=false` | real models (true means test stand-ins) |

Keep a copy of the two keys that cannot be recovered in a second secret store (a sealed envelope or a vault with a different owner). Losing them makes old audit entries and sealed secrets unreadable.

---

# PART 1. Common steps (both paths)

## Phase 0. Account and access

1. Create or choose the AWS account (D2). Enable MFA on the root user, then do not use root again.
2. Create an administrator group or SSO role for the engineers; no long-lived access keys for people.
3. Turn on CloudTrail (all regions, to an S3 bucket in ap-south-1) and AWS Config or Security Hub if the customer asks for it.
4. Set a budget alert (for example 80 percent and 100 percent of the monthly figure agreed with the owner).
5. Choose the region **ap-south-1** in the console and in the CLI profile (`aws configure sso`, no keys in files).
6. Request any quota increases early: vCPU quota for the chosen instance family, and the Elastic IP quota if used.

## Phase 1. Network

1. Create one VPC (for example 10.20.0.0/16) with two availability zones: `ap-south-1a` and `ap-south-1b`.
2. Per zone, one public subnet (load balancer, NAT) and one private subnet (servers, database, cache); a separate "data" private subnet pair is better still.
3. Internet gateway for the public subnets; one NAT gateway (two for full availability) so private servers can pull images and updates.
4. Security groups (names are suggestions):
   - `sg-alb`: inbound 443 from the internet (or only from the customer's address ranges if the gates are fixed sites); outbound to `sg-app`.
   - `sg-app`: inbound 3000 (console) and 8000 (recognition API) from `sg-alb` only; outbound to `sg-data`, to the internet through NAT (mail, image pulls).
   - `sg-data`: inbound 5432 and 6379 from `sg-app` only. Nothing public.
7. VPC endpoints (optional but good): S3 gateway endpoint, ECR, Secrets Manager and CloudWatch Logs interface endpoints, so traffic stays inside AWS.

## Phase 2. DNS and certificate

1. Route 53 hosted zone for the company domain (or delegate a sub-domain).
2. Request an ACM public certificate for the public name (D4), validate by DNS. For CloudFront (if used for static files) the certificate must be in us-east-1; the load balancer one stays in ap-south-1.
3. Plan two names if you wish to separate the audiences: `fdapi.<domain>` (console and admin) and `device.<domain>` (device API). One name with path rules also works; the checklist assumes **two names** because it keeps the load-balancer rules simple.

## Phase 3. Secrets

1. Generate each secret on a trusted machine, not in a browser:
   - passwords: `openssl rand -base64 24 | tr -d '/+=' ` (one per setting)
   - `AUDIT_HMAC_KEY`: `openssl rand -base64 48`
   - `SECRET_CIPHER_KEY`: `openssl rand -base64 32` (must decode to exactly 32 bytes)
2. Store them in Secrets Manager (path `fdapi/prod/...`) using a customer-managed KMS key `alias/fdapi-prod`. Path A may also use a mode-600 `.env.deploy` file, plus a copy in Secrets Manager.
3. Write down who can read them (IAM policy) and record that in the checklist.

## Phase 4. Images and models

1. Fetch the model files once on a build machine: `cd source-code && bash models/fetch-models.sh`. It must end with every hash matching `models/models.manifest.json`. Licence confirmation by legal (HLD Annex B.5) is still open; note it.
2. Create three ECR repositories (scan on push on): `fdapi/backend`, `fdapi/console`. (The admin and recognition APIs share the backend image.)
3. Build and push, tagged with the release:
   - backend: `docker build -t <acct>.dkr.ecr.ap-south-1.amazonaws.com/fdapi/backend:R129 source-code/backend`
   - console: `docker build --build-arg ADMIN_API_ORIGIN=<address of the admin API as the console sees it> -t .../fdapi/console:R129 source-code/frontend`. The admin address is written into the image at build time: `http://admin-api:8000` on Path A (compose network name), or the internal address of the admin service on Path B. **A different address needs a rebuild.**
4. Read the scan results; fix or accept high findings in writing.

---

# PART 2A. Path A: one EC2 server with the compose stack

This reuses `docker-compose.deploy.yml`, `docker-compose.production.yml` and `scripts/deploy/server_setup.sh`, the same files that run the proof on a laptop. Suitable for pilot and for a first production with a single-server risk accepted by the owner.

### A-1. Server

1. Launch an EC2 instance in a **private** subnet (or public with strict security group if there is no bastion). Suggested: `m6i.2xlarge` (8 vCPU, 32 GB, matches the "one 8-core, 16 GB" on-premise row with room to spare) or `m6i.xlarge` (4 vCPU, 16 GB) for a pilot; Ubuntu 24.04 LTS (or Amazon Linux 2023); 100 GB gp3 encrypted volume (KMS key from phase 3), IMDSv2 required, no public key pair (use Session Manager).
2. Attach an IAM instance role with: SSM Session Manager, read of the `fdapi/prod/*` secrets, ECR pull, write to the backup S3 bucket.
3. Add 2 to 4 GB swap (`server_setup.sh --swap-gb 4`) as the script advises.
4. Install Docker 24 or newer with the compose plugin (`server_setup.sh --install-docker`).

### A-2. Project files

1. Copy `source-code` (without `node_modules`, `.venv`, `.env` files) to `/opt/fdapi/source-code` with `git clone` of the release tag, or with a signed archive from your build machine.
2. Run a dry run first: `bash scripts/deploy/server_setup.sh --dry-run`. It checks Docker, swap, and shows what it will write.
3. Run it for real. It writes `.env.deploy` (mode 600) with random secrets and makes the private certificate authority and the certificates in `./certs`. Copy `.env.deploy` into Secrets Manager **and a second store** and move `certs/ca.key` off the server.
4. Open `.env.deploy` and set `RELEASE`, `CONSOLE_BASE_URL` (the https name from phase 2), the SMTP settings (D5), `ENVIRONMENT=production`, `PIPELINE_STAND_INS=false`.

### A-3. Start

```
cd /opt/fdapi/source-code
docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy up -d --build
```

1. Watch `docker compose ... ps`: postgres and redis healthy, `migrate` exits 0, then the three services healthy.
2. The first start after the models load is slow (10 to 15 s for the first readiness call).
3. If the admin API stops at start, its log names the open setting (never a value). Fix and start again.

### A-4. HTTPS in front

The compose file publishes ports only on `127.0.0.1` (console 3000, admin API 8000, recognition API 8020). Put an Application Load Balancer in the public subnets:

1. Target groups: `tg-console` (instance, port 3000, health check `/login`), `tg-device` (port 8020, health check `/health/ready`, success code 200). Idle timeout above 20 seconds (the capture agent times out at 20 s); 60 s is fine.
2. Listener 443 with the ACM certificate; host rule `fdapi.<domain>` to `tg-console`, `device.<domain>` to `tg-device`; listener 80 redirects to 443.
3. The ports are bound to 127.0.0.1, so the load balancer cannot reach them. Either (a) change the published ports in a copy of the compose file to the instance's private address, or (b) run nginx on the instance listening on the private address and proxying to 127.0.0.1. Either way **the connection must carry `X-Forwarded-Proto: https`** (the ALB does by default) **[verify]**.
4. `TRUSTED_PROXIES` lists exact addresses (not ranges). Behind an ALB the connection comes from changing ALB addresses, so for the device API set the uvicorn setting `FORWARDED_ALLOW_IPS` to the private subnet range (uvicorn 0.55 accepts ranges) **[verify]** or use option (b), nginx with a fixed address that you list. The console's admin proxy address 172.28.0.10 already comes from the compose file.
5. Route 53: alias records for both names to the ALB.
6. Optional: attach AWS WAF with the rate rules in HLD section 7.1 and request size caps.

### A-5. First Super Administrator

```
docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy \
  run --rm --no-deps admin-api python scripts/seed_platform_admin.py you@your-company.org
```

It prints a one-time set-up link. Open it, set a password and the second factor. Do not paste the link in chat.

### A-6. Backups

1. Create an S3 bucket in ap-south-1: block public access, versioning on, default encryption with KMS, lifecycle to delete after the retention agreed (BACKUP_KEEP_DAYS default 14).
2. Cron or systemd timer on the server: `BACKUP_DIR=/var/backups/fdapi BACKUP_PASSPHRASE_FILE=/root/.fdapi-backup-pass bash scripts/deploy/backup_db.sh` nightly, then `aws s3 sync` to the bucket (the script writes `.counts` and `.sha256` files; keep them with the dump).
3. Once a month run `scripts/deploy/restore_test.sh` against the newest backup and file the result with the date; this is the "dated restore test" the provider papers ask for.
4. Daily EBS snapshots (AWS Backup) of the instance volume as a second layer.

Go on at **PART 3**.

---

# PART 2B. Path B: managed services (ECS Fargate, RDS, ElastiCache, ALB)

Follows HLD section 7.1. More to build, nothing to patch, availability across two zones.

### B-1. Database (RDS PostgreSQL 16 with pgvector)

1. Create an RDS PostgreSQL **16** instance, class `db.m6g.large` to start (Annex F), Multi-AZ, storage encrypted with the KMS key, 7 to 14 days automated backups, deletion protection on, in the data subnets with `sg-data`, not public. Pick the parameter group that forces SSL (`rds.force_ssl=1`).
2. Connect from a bastion or Session Manager host in the VPC with `psql` 15 or newer. As the master user run `CREATE EXTENSION IF NOT EXISTS vector;` in the `fdapi` database **[verify the migrations do not need other extensions]**.
3. Create the three roles with `scripts/db/init_roles.sql`. It reads the passwords from the environment (`psql` 15+ `\getenv`) so export `FDAPI_APP_PASSWORD`, `FDAPI_PLATFORM_PASSWORD`, `FDAPI_RETENTION_PASSWORD` in your own shell and run `psql "<master connection>" -f scripts/db/init_roles.sql`. The platform role needs `BYPASSRLS`; the RDS master user (`rds_superuser`) must be allowed to create it **[verify]**. If AWS refuses, record it as a blocker and stop; do not work around it by giving the app role more rights.
4. Download the RDS certificate bundle (`global-bundle.pem`). Because the application takes one `TLS_CA_FILE` for both database and cache, build one file that contains the RDS bundle plus the Amazon Root CAs that ElastiCache certificates chain to **[verify]**.

### B-2. Cache (ElastiCache for Redis)

1. Replication group, Redis 7, `cache.t4g.small`, in-transit encryption **on** (the production profile needs TLS), at-rest encryption on, subnet group in the data subnets, `sg-data`.
2. The address is `rediss://<primary-endpoint>:6379/0`. If you turn on Redis AUTH, put the token in the URL the same way as in the compose file and keep it in Secrets Manager.

### B-3. Models

Models are copied into the backend image (phase 4), so Fargate needs no model volume. The image grows by about 0.3 GB. Each recognition task needs the memory in section 2.

### B-4. ECS cluster and task definitions

Create an ECS cluster (Fargate) with these services, all in the private subnets with `sg-app`, logs to CloudWatch, secrets injected from Secrets Manager (the settings of section 3, never plain values in the task definition):

| Service | Image | Command | CPU / memory | Port | Count |
|---|---|---|---|---|---|
| `migrate` (run once per release, not a service) | backend | `alembic -x owner_url=postgresql+psycopg://fdapi:<owner password>@<rds>:5432/fdapi?sslmode=verify-full&sslrootcert=/certs/ca.pem upgrade head` | 1 vCPU / 2 GB | - | 1 task |
| `admin-api` | backend | `uvicorn apps.admin_api.asgi:app --host 0.0.0.0 --port 8000 --proxy-headers` | 1 vCPU / 2 GB | 8000 | 2 |
| `recognition-api` | backend | image default | 4 vCPU / 8 GB | 8000 | 2, up to 6 |
| `console` | console | image default | 0.5 vCPU / 1 GB | 3000 | 2 |

1. Mount the CA file (`TLS_CA_FILE=/certs/ca.pem`) from a Secrets Manager value or a sidecar init step; the compose file mounts it read-only from `./certs`.
2. Set `FORWARDED_ALLOW_IPS` to the private subnet range so the "this was https" header from the ALB is believed **[verify]**; set `TRUSTED_PROXIES` for the console to admin-API hop (see below).
3. **Console to admin API:** the console reaches the admin API at the address built into its image (`ADMIN_API_ORIGIN`). Use ECS Service Connect or Cloud Map to give the admin API a stable name such as `http://admin-api:8000`; the console's traffic then arrives from changing task addresses, so list the console's private subnet range in `FORWARDED_ALLOW_IPS` of the admin API **[verify]**. The same-key rule applies: every copy gets the **same** `AUDIT_HMAC_KEY`.
4. Health checks: container `/health/live`; load balancer target group `/health/ready` for the recognition and admin services, `/login` for the console.

### B-5. Load balancer

Application Load Balancer in the public subnets with `sg-alb`: listener 443 with the ACM certificate; rules: `fdapi.<domain>` to the console target group, `device.<domain>` to the recognition target group; HTTP 80 redirects. Idle timeout 60 s (above 20 s). Deregistration delay 30 s. Optional WAF.

### B-6. Migrations

Run the `migrate` task once with the new release tag and wait for exit code 0 **before** updating the services. Roll the services after it succeeds.

### B-7. First Super Administrator

Run a one-off task from the backend image with the command `python scripts/seed_platform_admin.py you@your-company.org` and read the one-time link from the task log, or set `FIRST_ADMIN_EMAIL` on the admin service for the first start and **remove it afterwards**.

### B-8. Backups

RDS automated backups with point-in-time recovery are the main layer. Add a nightly `scripts/deploy/backup_db.sh` run from a scheduled task (EventBridge Scheduler) writing encrypted dumps to the S3 bucket described in A-6, and the monthly restore test into a throwaway database. AWS Backup can copy snapshots to a second account in the same region.

### B-9. Worker and scheduler

The compose file does not start them. If the release you deploy needs them (bulk jobs, audit retention and integrity tasks live under `apps/worker` and `apps/scheduler`), add one `worker` task (2 vCPU, 4 GB) and a scheduled single task per HLD 7.1. **[verify against the release notes of the version you deploy which jobs are required]**

---

# PART 3. Checks after the build (both paths)

## Phase 5. Smoke tests

1. `https://fdapi.<domain>/login` shows the sign-in page; HTTP redirects to HTTPS.
2. `https://device.<domain>/health/live` returns 200; `/health/ready` returns 200 with database, cache and models all ok (the first call after a start takes 10 to 15 s).
3. Admin API documentation pages are **not** reachable (404). The device API's `/docs` is on by design in the current compose file; decide with the owner whether to switch it off for production.
4. Sign in as the Super Administrator with the one-time link; create a test tenant and a tenant administrator; invitation mail arrives (proves SMTP).
5. With a throwaway tenant, enrol 2 people and run `fdapi_test.py` or the steps in `Docs/customer-testing/TESTING-STEPS.md` (one photo per check; the key goes only in your own shell). Revoke the key and offboard the test tenant afterwards.
6. TLS evidence: from `source-code/backend`, `python -m scripts.hosting_evidence https://<console> https://<admin-api> https://<device-api>` (see `Docs/runbook/HOSTING-EVIDENCE.md`). Keep the report with the signed privacy statement.
7. Security: confirm the database and cache have no public address; confirm the security groups match phase 1; confirm S3 buckets block public access.

## Phase 6. Performance and availability

1. `scripts/load_run.py` against the device address before and after changes (see `Docs/runbook/SCALE-OUT.md`). The HLD target is 15 to 25 checks a second on one 8-core server.
2. Stop one recognition copy: the service keeps answering (one copy can carry the peak).
3. Reboot test: restart the server or tasks; services return healthy by themselves.

## Phase 7. Monitoring and alarms

1. CloudWatch log groups (retention agreed with the owner, for example 90 days); metric filters on 5xx and on the health check.
2. CloudWatch alarms: ALB 5xx rate, target unhealthy count, CPU and memory (90 percent), RDS free storage and CPU, Redis memory, backup job failed or missing for 26 h.
3. Metrics: the apps expose Prometheus metrics (`Docs/runbook/METRICS.md`, restrict by `METRICS_ALLOWED_NETWORKS`); alert rules are in `source-code/deploy/monitoring/*.rules.yml`. Use Amazon Managed Prometheus and Grafana if wanted.
4. Send alarms to an SNS topic with the support e-mail and phone numbers.

## Phase 8. Handover

1. Fill the checklist (Done, Notes) and keep the hosting evidence report, restore-test record and the table of who can read which secret.
2. Hand over: the architecture diagram of what you built, the list of AWS resources with their names, the runbooks (`Docs/runbook`), contact for support, and the rollback steps below.
3. Tell the owner the monthly cost seen after two weeks (Cost Explorer) and compare with the budget set in phase 0.

---

# PART 4. Operations

## Release update

Path A: pull the new release, `docker compose ... up -d --build` (the `migrate` step runs first). Path B: push new images, run the `migrate` task, then update the services one by one with a rolling deployment. After every update: smoke tests 1 to 3.

## Rollback

Application only: deploy the previous image tag. **A migration that has already run is not undone by an older image**: take a backup before every release (A-6 or an RDS snapshot), and follow the restore steps in `Docs/runbook/BACKUP-RESTORE.md` if the data must go back (roles from `init_roles.sql`, `pg_restore --no-owner --exit-on-error`, then `alembic upgrade head`).

## Scaling

Several copies of each API are safe (state is in PostgreSQL and one Redis); each copy needs the same `AUDIT_HMAC_KEY`, `DATABASE_URL`, `REDIS_URL`. Policy cache is 30 s and device limit 60 s, so a changed policy reaches all copies within a minute. Add recognition copies first; watch database memory next (Annex F section on growth: 3 times the images means 3 to 4 recognition copies, 10 times means 6 to 8 copies or one GPU node).

## Routine

| When | What |
|---|---|
| Daily | backup ran; alarms quiet |
| Monthly | restore test; patch the server (Path A) or rebuild images on a new base (Path B); review security group changes |
| Every 825 days or sooner | renew the private certificates of the compose production profile (Path A) |
| Every release | scan results on the ECR images; migrations before services |

## Known open points

- Nothing here has been run on AWS; the **[verify]** items are the likeliest places for the first run to need a change.
- The device API's `/docs` page is on in the current compose file; the production profile checks only the admin API.
- Licence and training-data confirmation for the models by legal is open (HLD Annex B.5).
- Production hosting provider is an owner decision (API-08-007); this guide assumes it will be AWS Mumbai.
- Cost is not estimated here; use the AWS pricing calculator with the sizes in section 2 and the estimate workbook.
