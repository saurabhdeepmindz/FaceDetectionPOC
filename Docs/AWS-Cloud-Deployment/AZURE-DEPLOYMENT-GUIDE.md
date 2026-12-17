# FDAPI on Azure: step-by-step deployment guide

Version 0.1 · 17 December 2026 · Region Central India (Pune), pair South India (Chennai) · Written for the person who will build and hand over the Azure environment (a cloud or DevOps engineer, with the owner approving the decisions in section 1). It mirrors the AWS guide in this folder so the two can be compared.

Companion files: `AZURE-DEPLOYMENT-CHECKLIST.xlsx` (the same steps as a tick-sheet with Done and Notes) and `AZURE-DEPLOYMENT-GUIDE.html` (this guide for easy reading). The application facts (settings, health checks, models, migrations, backups) are the same as in `AWS-DEPLOYMENT-GUIDE.md`; this guide repeats only what changes on Azure.

> **What is verified and what is not.** The application side comes from the repository and runbooks and has run on Railway and on a laptop. **Nothing has been run on Azure yet.** The HLD (section 7) draws the cloud option on AWS only, so this Azure mapping is new work: a plan, not a tested design. Steps marked **[verify]** are the likeliest places for the first real run to need a change. Service names, limits and the Redis product line change often at Microsoft: check the current Azure documentation for each service before ordering it.

---

## 1. Decisions to take before starting

| # | Decision | Recommended default | Who |
|---|---|---|---|
| D1 | Region | Central India (Pune), with South India (Chennai) as the paired region for backup copies. Owner decision is "hosting in India". Check that every service you need is offered in the region (Application Gateway, PostgreSQL flexible server with zone-redundant high availability, your Redis choice) **[verify]**. | Owner |
| D2 | Tenant and subscription | A subscription used only for FDAPI, owned by the party that will run it; the customer's own subscription is possible with the same design. | Owner |
| D3 | Path | **Path A**: one Linux virtual machine running the existing compose stack (fast, cheapest). **Path B**: managed services: Azure Container Apps (or AKS), Azure Database for PostgreSQL flexible server, a managed Redis, Application Gateway. Start with A for a pilot, B for production with availability targets. | Owner |
| D4 | Public names | `fdapi.<company-domain>` for the console and `device.<company-domain>` for the device API. | Owner |
| D5 | Mail | Office 365 SMTP (owner decision 10 Dec). Azure Communication Services e-mail is the alternative. | Owner |
| D6 | Open product decisions | PLT-05, TEN-06, PLT-01 and the provider papers stay open; they do not block the build. | Owner |
| D7 | Backups | Kept in India (Central India, copy to South India), encrypted. They hold face templates. | Owner |

## 2. What runs where

Same parts and sizes as the AWS guide (Annex F): console 0.5 vCPU / 1 GB; admin API 1 vCPU / 2 GB; recognition API 4 vCPU / 8 GB per copy (2 copies for availability, up to 6); PostgreSQL 16 with pgvector; Redis; a one-off `migrate` step. Models (4 ONNX files, about 0.3 GB) are copied into the backend image; fetch them once with `bash models/fetch-models.sh` and check against `models/models.manifest.json`.

| AWS | Azure |
|---|---|
| VPC, subnets, security groups | Virtual network, subnets, network security groups (NSG) |
| EC2 | Virtual machine (Linux), for example D4s_v5 (4 vCPU, 16 GB) or D8s_v5 (8 vCPU, 32 GB) |
| ECS Fargate | Azure Container Apps (workload profiles), or AKS |
| ECR | Azure Container Registry (ACR) |
| RDS PostgreSQL 16 + pgvector | Azure Database for PostgreSQL flexible server 16 + `vector` extension |
| ElastiCache Redis | Azure Managed Redis or Azure Cache for Redis (TLS only) **[verify which is offered for new orders]** |
| ALB + ACM + WAF | Application Gateway v2 with WAF (or Front Door) + Key Vault certificate |
| Route 53 | Azure DNS |
| Secrets Manager + KMS | Key Vault (secrets and keys) |
| S3 | Blob Storage (private container, soft delete) |
| CloudWatch | Azure Monitor, Log Analytics |
| IAM roles | Managed identities and Azure RBAC |
| SES / Office 365 | Office 365 SMTP or Azure Communication Services |

## 3. Settings you will need (names only; never paste values into chat, tickets or git)

The same list as in the AWS guide section 3: `RELEASE`, `CONSOLE_BASE_URL`, `POSTGRES_PASSWORD`, `FDAPI_APP_PASSWORD`, `FDAPI_PLATFORM_PASSWORD`, `FDAPI_RETENTION_PASSWORD`, `AUDIT_HMAC_KEY` (cannot be recovered; same on every copy), `SECRET_CIPHER_KEY` (32 bytes base64, cannot be recovered), the SMTP settings, and the production profile (`ENVIRONMENT=production`, `DATABASE_SSL_MODE=verify-full`, `REDIS_TLS=true`, `HSTS_ENABLED=true`, `DEBUG=false`, admin API `DOCS_ENABLED=false`), `DATABASE_URL`, `PLATFORM_DATABASE_URL`, `REDIS_URL` (`rediss://`), `TLS_CA_FILE`, `TRUSTED_PROXIES`, `PIPELINE_STAND_INS=false`. Keep a copy of the two unrecoverable keys in a second store with a different owner.

---

# PART 1. Common steps (both paths)

## Phase 0. Subscription and access

1. Create or choose the subscription (D2); name it for example `fdapi-prod`. Enable MFA for every user and use Conditional Access for administrators.
2. Give engineers Azure RBAC roles through groups (Contributor on the resource group, not on the subscription). Use Privileged Identity Management for owner rights if the licence allows.
3. Export the Activity Log to a Log Analytics workspace in Central India; decide on Microsoft Defender for Cloud (at least the free tier) if the customer wants it.
4. Create a budget with alerts at 80 and 100 percent.
5. Create one resource group per environment, for example `rg-fdapi-prod-cin`, in Central India. Assign an Azure Policy "allowed locations" = Central India and South India so nothing leaves India.
6. Check quotas early: vCPU for the VM family (or Container Apps cores) in the region.

## Phase 1. Network

1. One virtual network (for example 10.30.0.0/16) in Central India with subnets: `snet-gw` (Application Gateway, /24), `snet-app` (VM or Container Apps environment, /23 for Container Apps), `snet-data` (database and cache; delegated for PostgreSQL flexible server private access).
2. NSGs: `snet-gw` allows 443 from the internet (or only the customer's address ranges if the gates are at fixed sites) plus the Application Gateway management ports; `snet-app` allows 3000 and 8000 only from `snet-gw`; `snet-data` allows 5432 and the Redis TLS port only from `snet-app`. Nothing public on the data subnet.
3. Outbound for the app subnet: a NAT gateway so servers can pull updates and send mail.
4. Private DNS zones for the database (and the cache if private endpoints are used) linked to the virtual network.
5. Service or private endpoints for Key Vault, ACR and Storage (optional; keeps traffic inside Azure).

## Phase 2. DNS and certificate

1. Azure DNS zone for the company domain (or delegate a sub-domain).
2. Put the certificate in Key Vault (import a company certificate, or use a Key Vault integrated certificate authority). The Application Gateway reads it through a user-assigned managed identity **[verify the current certificate options]**.
3. Plan two names (console, device), as in the AWS guide.

## Phase 3. Secrets

1. Generate each secret on a trusted machine: `openssl rand -base64 24` for passwords, `openssl rand -base64 48` for `AUDIT_HMAC_KEY`, `openssl rand -base64 32` for `SECRET_CIPHER_KEY`.
2. Store them in Key Vault `kv-fdapi-prod` (RBAC authorisation, soft delete and purge protection on, private access). Path A may also keep a mode-600 `.env.deploy` on the server, with a copy in Key Vault.
3. Grant read to the VM or app managed identity only; record who can read each secret.

## Phase 4. Images and models

1. Fetch the models once: `cd source-code && bash models/fetch-models.sh`. Every hash must match `models/models.manifest.json`. Licence confirmation by legal (HLD Annex B.5) is open; note it.
2. Create Azure Container Registry `acrfdapi<unique>` (Standard, or Premium for private link and geo-replication). Turn the admin user off; use managed identities with `AcrPull`.
3. Build and push, tagged with the release: `az acr build -r <acr> -t fdapi/backend:R129 source-code/backend` and `az acr build -r <acr> -t fdapi/console:R129 --build-arg ADMIN_API_ORIGIN=<admin address as the console sees it> source-code/frontend`. The admin address is written into the console image at build time (`http://admin-api:8000` on Path A; on Path B the internal name of the admin Container App). **A different address needs a rebuild.**
4. Read the vulnerability scan (Defender for Containers or your scanner); fix or accept high findings in writing.

---

# PART 2A. Path A: one Azure virtual machine with the compose stack

1. **VM.** Linux (Ubuntu 24.04 LTS), size D4s_v5 for a pilot or D8s_v5 for production, in `snet-app`, **no public IP**, premium SSD 128 GB with encryption at host (or a disk encryption set with a Key Vault key), managed identity on, access through Azure Bastion or Run Command (no password SSH). Add 2 to 4 GB swap.
2. **Docker.** Install Docker 24+ and the compose plugin (`bash scripts/deploy/server_setup.sh --install-docker`).
3. **Project files.** Copy the release to `/opt/fdapi/source-code` (git tag or signed archive; no `.env` files). Run `bash scripts/deploy/server_setup.sh --dry-run`, then for real: it writes `.env.deploy` (mode 600) and makes certificates in `./certs`. Copy `.env.deploy` to Key Vault and a second store; move `certs/ca.key` off the server. Set `RELEASE`, `CONSOLE_BASE_URL`, SMTP, `ENVIRONMENT=production`, `PIPELINE_STAND_INS=false`.
4. **Start.** `docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy up -d --build`. postgres and redis healthy, `migrate` exits 0, then the three services healthy. The first readiness call after start takes 10 to 15 s.
5. **HTTPS in front.** Application Gateway v2 (WAF_v2) in `snet-gw`: HTTPS listeners for both names with the Key Vault certificate; backend pools: the VM on port 3000 (probe `/login`) and port 8020 (probe `/health/ready`); HTTP to HTTPS redirect; request timeout 60 s (the capture agent times out at 20 s, so the gateway must wait longer). The compose file publishes ports on `127.0.0.1`, so either publish them on the VM's private address in a copy of the compose file, or run nginx on the VM. The connection must carry `X-Forwarded-Proto: https` (Application Gateway adds it) **[verify]**. `TRUSTED_PROXIES` takes exact addresses and the gateway uses a range: set uvicorn `FORWARDED_ALLOW_IPS` to the gateway subnet range (uvicorn 0.55 accepts ranges) **[verify]**, or use nginx at a fixed address you list. Add the DNS records in Azure DNS.
6. **First Super Administrator.** `docker compose ... run --rm --no-deps admin-api python scripts/seed_platform_admin.py you@your-company.org` prints a one-time link; open it and set a password and second factor. Do not paste the link in chat.
7. **Backups.** A storage account in Central India (private, soft delete, versioning, encryption with a Key Vault key, lifecycle rule for the agreed retention; ZRS or GRS to South India if the owner agrees). Nightly `scripts/deploy/backup_db.sh` with `BACKUP_PASSPHRASE_FILE`, then `azcopy sync` using the VM's managed identity. Monthly `scripts/deploy/restore_test.sh` with a dated record. Azure Backup for the VM disk as a second layer.

Go on at **PART 3**.

---

# PART 2B. Path B: managed services

### B-1. Database (Azure Database for PostgreSQL flexible server)

1. Flexible server, PostgreSQL **16**, General Purpose 2 vCores to start (compare Annex F: `db.m6g.large` is 2 vCPU, 8 GB), zone-redundant high availability, 7 to 35 days backup retention, **private access** (virtual network integration into `snet-data`), `require_secure_transport` ON, TLS 1.2 minimum.
2. Allow the extension: set the server parameter `azure.extensions` to include `VECTOR`, then in the `fdapi` database run `CREATE EXTENSION IF NOT EXISTS vector;` **[verify the migrations need no other extension]**.
3. Create the three roles with `scripts/db/init_roles.sql` (psql 15+ reads the passwords from your own shell environment: `FDAPI_APP_PASSWORD`, `FDAPI_PLATFORM_PASSWORD`, `FDAPI_RETENTION_PASSWORD`), connected as the administrator. The platform role needs `BYPASSRLS`; the server administrator must be allowed to create it **[verify]**. If Azure refuses, record a blocker and stop; do not give the app role more rights.
4. TLS trust: `verify-full` needs the CA that signed the server certificate. Download the current Azure root certificates (per Microsoft's current guidance) and build one PEM for `TLS_CA_FILE`; the same file must also cover the Redis certificate chain **[verify]**.

### B-2. Cache

Azure Managed Redis (or Azure Cache for Redis, depending on what Microsoft offers for new orders) at a small size, TLS only (non-TLS port disabled), private endpoint into `snet-data`, minimum TLS 1.2. The TLS port differs by product (6380 for Azure Cache for Redis, 10000 for Azure Managed Redis): the URL is `rediss://:<key>@<host>:<port>/0` and the key stays in Key Vault **[verify the port and URL form for the product you order]**.

### B-3. Container Apps environment

1. Create a Container Apps environment in `snet-app` (workload profiles, virtual network, internal only), logs to Log Analytics.
2. Create the apps from the ACR images with a user-assigned managed identity that has `AcrPull` and Key Vault secret read; set secrets as Key Vault references, not plain values:

| App | Image | Command | CPU / memory | Ingress | Replicas |
|---|---|---|---|---|---|
| `migrate` (job, run once per release) | backend | `alembic -x owner_url=postgresql+psycopg://fdapi:<owner password>@<server>:5432/fdapi?sslmode=verify-full&sslrootcert=/certs/ca.pem upgrade head` | 1 / 2 GB | none | 1 |
| `admin-api` | backend | `uvicorn apps.admin_api.asgi:app --host 0.0.0.0 --port 8000 --proxy-headers` | 1 / 2 GB | internal, port 8000 | 2 |
| `recognition-api` | backend | image default | 4 / 8 GB (the largest size of the plan) | internal, port 8000, reached through the gateway | 2, up to 6 |
| `console` | console | image default | 0.5 / 1 GB | internal, port 3000, reached through the gateway | 2 |

3. Mount `ca.pem` as a secret volume at `/certs`. Probes: liveness `/health/live`, readiness `/health/ready` (admin and recognition), `/login` for the console. Recognition scales on HTTP concurrency or CPU with a minimum of 2 replicas, so models stay loaded (a model load takes seconds; do not scale to zero).
4. **Console to admin API:** apps in the same environment reach each other by app name (`http://admin-api`) **[verify the port form]**; build the console image with that address. The admin API sees changing replica addresses, so set `FORWARDED_ALLOW_IPS` to the app subnet range **[verify]**. Every copy uses the same `AUDIT_HMAC_KEY`.
5. Memory check: real models need about 2 GB at least per copy; 8 GB is the working figure from Annex F.

### B-4. Public entry

Application Gateway v2 with WAF in front of the internal Container Apps environment (its static address as backend): listeners for both names with the Key Vault certificate, probes as above, timeout 60 s, HTTP redirect. WAF in detection mode for a week to see false alarms, then prevention, with the rate rules and request size caps of HLD section 7.1. Azure Front Door is the alternative if a global edge is wanted; Application Gateway keeps traffic in the region. **[verify the routing from the gateway into a private Container Apps environment and the host header handling]**

### B-5. Migrations and first administrator

Run the `migrate` job with the new tag and wait for exit 0 **before** updating the apps. First Super Administrator: run a one-off job with `python scripts/seed_platform_admin.py you@your-company.org` and read the one-time link from the job log, or set `FIRST_ADMIN_EMAIL` for the first start and remove it afterwards.

### B-6. Backups

Automated backups with point-in-time restore are the main layer (geo-redundant backup to South India if the owner agrees). Add a nightly `scripts/deploy/backup_db.sh` job writing encrypted dumps to the storage account of Path A step 7, and the monthly restore test into a throwaway server.

### B-7. Worker and scheduler

The compose file does not start them. If the release needs them (`apps/worker`, `apps/scheduler`), add a `worker` app (2 vCPU, 4 GB) and a scheduled Container Apps job. **[verify against the release notes which jobs are required]**

---

# PART 3. Checks after the build (both paths)

## Phase 5. Smoke tests
1. `https://fdapi.<domain>/login` loads; HTTP redirects to HTTPS.
2. `https://device.<domain>/health/live` is 200; `/health/ready` is 200 with database, cache and models ok.
3. Admin API documentation pages return 404. The device API's `/docs` is on in the current compose file; decide with the owner whether to switch it off.
4. Sign in as the Super Administrator; create a test tenant and administrator; the invitation mail arrives (proves SMTP).
5. With a throwaway tenant, enrol 2 people and run checks with one photo each (`Docs/customer-testing/TESTING-STEPS.md`); the key stays in your own shell. Revoke the key and offboard the tenant afterwards.
6. TLS evidence: `python -m scripts.hosting_evidence https://<console> https://<admin-api> https://<device-api>` (see `Docs/runbook/HOSTING-EVIDENCE.md`); file the report with the privacy statement.
7. Confirm the database and cache have no public address, NSGs match phase 1, storage allows no public access, Key Vault has purge protection.

## Phase 6. Performance and availability
1. `scripts/load_run.py` before and after changes (`Docs/runbook/SCALE-OUT.md`); target 15 to 25 checks a second per 8 cores.
2. Stop one recognition copy: the service keeps answering.
3. Restart test: everything returns healthy by itself.

## Phase 7. Monitoring and alerts
1. Log Analytics retention agreed with the owner (for example 90 days); queries on 5xx and failed probes.
2. Azure Monitor alerts: Application Gateway 5xx and unhealthy hosts, CPU and memory above 90 percent, database storage and CPU, Redis memory, backup job missing for 26 h.
3. The apps expose Prometheus metrics (`Docs/runbook/METRICS.md`; restrict with `METRICS_ALLOWED_NETWORKS`); alert rules are in `source-code/deploy/monitoring/*.rules.yml`. Azure Managed Prometheus and Grafana can use them.
4. Alerts go to an action group with the support e-mail and phone numbers.

## Phase 8. Handover
1. Fill the checklist; keep the hosting evidence report, the restore-test record and the table of who can read which secret.
2. Hand over the architecture picture, the resource list, the runbooks, support contacts and the rollback steps.
3. After two weeks compare Cost Management with the budget of phase 0.

---

# PART 4. Operations

**Release update.** Path A: pull the release, `docker compose ... up -d --build` (migrate runs first). Path B: push images to ACR, run the `migrate` job, then create new revisions of the apps one by one. After every update run smoke tests 1 to 3.

**Rollback.** Deploy the previous image tag (Container Apps: activate the previous revision). **A migration that has already run is not undone by an older image**: take a backup before every release and follow `Docs/runbook/BACKUP-RESTORE.md` if data must go back (`init_roles.sql`, `pg_restore --no-owner --exit-on-error`, `alembic upgrade head`).

**Scaling.** Several copies of each API are safe (state is in PostgreSQL and one Redis); each copy needs the same `AUDIT_HMAC_KEY`, `DATABASE_URL`, `REDIS_URL`. Policy changes reach all copies within a minute. Add recognition copies first, then watch database memory (Annex F: 3 times the images means 3 to 4 copies; 10 times means 6 to 8 copies or a GPU node).

| When | What |
|---|---|
| Daily | backup ran; alerts quiet |
| Monthly | restore test; patch the VM (Path A) or rebuild images on a new base (Path B); review NSG changes |
| Before 825 days | renew the private certificates of the compose production profile (Path A) |
| Every release | scan results on the images; migrations before apps |

## Known open points
- Nothing here has been run on Azure; the **[verify]** items are the likeliest places for changes.
- The HLD describes AWS only (section 7). If Azure is chosen, the HLD deployment view and hosting row need an Azure option; the Annex F figures are reused here without Azure-specific measurements.
- Azure Redis offerings and ports, the Application Gateway route into Container Apps, and `BYPASSRLS` on the flexible server are the three points to prove first.
- The device API `/docs` page is on in the compose file; licence confirmation for the models is open (HLD Annex B.5).
- Production hosting provider is an owner decision (API-08-007). Cost is not estimated; use the Azure pricing calculator with the sizes in section 2.
