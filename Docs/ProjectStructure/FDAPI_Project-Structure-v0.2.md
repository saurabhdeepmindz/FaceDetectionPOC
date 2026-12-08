# FaceDetectAPI (FDAPI) — Project Structure (Admin console and Python service)

**Changes in v0.2:** compared with the structure of another face-recognition project of Deepmindz (`biometric-prod`). Adopted: a short `CLAUDE.md` at the root and in each side, a `scripts/` folder with one `make check` gate, a committed `docs/openapi/` contract, model back-ends behind one `ports` + `factory` in `ml_runtime`, an enrolment photo-quality gate, `uv` with a lock file, a `.dockerignore`. Not adopted: the pnpm multi-package workspace, a kiosk UI package, an `archive/` folder, PM2. Rules added: [G10](#rule-G10), [G11](#rule-G11), [B18](#rule-B18). See [§6a](#s-6a).

**Version:** v0.2 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft for review
**Based on:** FDAPI FRD v0.4 (modules M001 to M012, the two admin Information Architectures IA 01 and IA 02, wireframes WF-01 to WF-16), the FDAPI proof-of-concept design (Python, ONNX Runtime, OpenCV, PostgreSQL with `pgvector`, Redis), and the structure document and rules of an earlier full-stack project (Next.js and NestJS), which this document follows part by part. The rules are those of the skill `create-project-structure`, profile `nextjs-fastapi` (v1.3).

**What is different from the earlier project.** The front end is the same kind of application (Next.js, features by module). The back end is **Python** instead of NestJS: the same idea of `apps/` (what runs) and `libs/` (the business knowledge) in layers, written in Python names, plus two rules that Python needs ([B16](#rule-B16) model runtimes are isolated, [B17](#rule-B17) one public door per library).

**How to read this file**

| Section | What it is | Who it is for |
|---|---|---|
| **0. Rules** | Short numbered rules, "if you add X, put it in Y" | People, prompts and skills that create files |
| **1. Collapsed view** | Every folder, one line each, in plain words | Anyone new, and future projects |
| **2. Expanded view** | Folder trees with the strategy: what goes where and why | Developers and reviewers |
| **3. Module map** | Each FRD module linked to its front-end feature, Python library, app and status | Project managers, reviewers |
| **4. Module view** | Full trees for the first modules, front end and Python | Developers building a module |
| **5. Starter set** | What exists on day one and how the skill creates it | Developers |
| **6. Points to confirm** | Open decisions, each with a recommendation | The team |

---

<a id="s-0"></a>

# 0. Rules for any prompt, skill or person creating files

> **Rule IDs:** **F** = front end ([§0.2](#s-0-2)), **B** = Python back end ([§0.3](#s-0-3)), **G** = general ([§0.1](#s-0-1)). A prompt or skill must follow these rules exactly; each rule can be quoted by its ID. Rules marked **[checked]** are tested by the structure checkers (`check-structure.mjs` for the front end, `check_structure.py` for the back end).

<a id="s-0-1"></a>

## 0.1 General rules

| ID | Rule |
|---|---|
| <a id="rule-G1"></a>G1 | **One thing, one place.** If a file has a home in the tables below, put it there. Do not invent a folder without asking. |
| <a id="rule-G2"></a>G2 | **Check first.** Look whether the folder exists and follow its naming. Never overwrite, rename or delete an existing file unless asked. |
| <a id="rule-G3"></a>G3 | **Dependencies run one way.** Front end: `app` → `features` → `components` / `lib`. Back end: `apps` → `libs`. A lower layer never imports a higher one. **[checked]** |
| <a id="rule-G4"></a>G4 | **Never commit machine-made folders:** `node_modules`, `dist`, `.next`, `storybook-static`, `test-results`, `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.venv`, `*.tsbuildinfo`, model files (`models/*.onnx`, fetched at build time), `.env` (only `.env.example`). **[checked: the ignore files list them]** |
| <a id="rule-G5"></a>G5 | **`.gitkeep` only in an empty folder;** delete it when the first file arrives. **[checked]** |
| <a id="rule-G6"></a>G6 | **Every source file starts with the standard header** (`@file`, `@module`, `@description`, `@story`): a comment block in TypeScript, a module docstring in Python. A separate check tests it. |
| <a id="rule-G7"></a>G7 | **Tests sit next to the code** (`*.test.tsx`, `test_*.py`). End-to-end, API, security, load and accuracy tests live in the top-level `tests/` folder of each side. |
| <a id="rule-G8"></a>G8 | **Each module owns its slice:** group by feature (front end) and by domain library (back end), not by file type across the project. |
| <a id="rule-G10"></a>G10 | **One gate, one guide.** `make check` at the root runs every check (both structure checkers, header check, lint, types, tests) and is the only command to run before saying "done". A short `CLAUDE.md` at the root (service map, ports, who calls whom, the contract files to read first) and one in `frontend/` and `backend/` (commands, gotchas) tell a person or a prompt where to start. |
| <a id="rule-G11"></a>G11 | **Never bake secrets into an image or a repository.** `.env` is not copied into a container (`.dockerignore` lists it); settings arrive from the environment at run time ([B12](#rule-B12)); no password or connection string in source. **[checked: G4 lists `.env`; B12 forbids `os.environ` outside `config/`]** |
| <a id="rule-G9"></a>G9 | **Module codes.** Name a module by its FRD code (M001 to M012) and its name. The module map ([Part 3](#s-3)) gives the feature, library and app for each. |

<a id="s-0-2"></a>

## 0.2 Front-end rules (`frontend/src`) — the admin console

The front end is the **administrator console** only (Phase 1: Platform Super Admin and Tenant Admin). The end-user web apps of Phase 2 (module M010) will be new features and, if needed, a new route group.

| ID | Rule |
|---|---|
| <a id="rule-F1"></a>F1 | **`src/app/` holds routes only.** A `page.tsx` is a thin wrapper: it reads the URL and renders one feature component. |
| <a id="rule-F2"></a>F2 | **Every component has its own PascalCase folder** with `Name.tsx` and `index.ts` (add `Name.test.tsx`; `Name.types.ts` only if the types are large). **[checked]** |
| <a id="rule-F3"></a>F3 | A whole screen is named `<Thing>Page`; a wrapper that reads URL parameters and renders a page is `<Thing>Route`; nothing else uses these suffixes. |
| <a id="rule-F4"></a>F4 | No kebab-case folders in `components/`; URL names live in `src/app/`. **[checked]** |
| <a id="rule-F5"></a>F5 | Used by one feature: `features/<feature>/components/<Name>/`. Used by two or more features: `src/components/<area>/<Name>/` (`ui`, `layout`, `console`). |
| <a id="rule-F6"></a>F6 | **Feature anatomy:** `components/ hooks/ services/ schemas/ types/` plus `utils/ constants/ store/` when needed, and `index.ts`. No other folder. **[checked]** |
| <a id="rule-F7"></a>F7 | A feature's `index.ts` is its public door: other code imports a feature only from `features/<feature>`. **Exception:** a server page in `src/app` imports the component folder it renders. **[checked]** |
| <a id="rule-F8"></a>F8 | Server data uses TanStack Query through a hook in `features/<feature>/hooks/`; the hook calls a service; the service calls the shared HTTP client (`lib/api-client.ts`, which talks to the admin API). A component or page never imports the HTTP client. **[checked]** |
| <a id="rule-F9"></a>F9 | A Zustand store holds client-only state (the signed-in session, the tenant being managed); never a copy of a server list. |
| <a id="rule-F10"></a>F10 | Forms use react-hook-form with a zod schema in `schemas/`, named `<thing>Schema.ts`. |
| <a id="rule-F11"></a>F11 | Styling = Tailwind classes plus design tokens (`tokens/`, the ABC client brand guidelines); no `.module.css`. **[checked]** |
| <a id="rule-F12"></a>F12 | Every shared building block has a Storybook story in `frontend/stories/<area>/<Name>.stories.tsx`. |
| <a id="rule-F13"></a>F13 | **File names:** component `PascalCase.tsx`; hook `useThing.ts` or `<feature>.keys.ts`; service `thing.service.ts`; types `thing.types.ts`; schema `thingSchema.ts`. **[checked]** |
| <a id="rule-F14"></a>F14 | No loose file in a feature root except `index.ts`. **[checked]** |
| <a id="rule-F15"></a>F15 | Test folders: unit tests beside code; browser journeys in `tests/e2e`; accessibility in `tests/ux`; screen comparisons with the wireframes in `tests/visual`. |
| <a id="rule-F16"></a>F16 | **Route groups are by shell, not by role:** `(public)` for the sign-in pages, `(platform)` for the Platform Super Admin console (IA 01), `(tenant)` for the Tenant Admin console (IA 02). The menu of each shell comes from its IA. |
| <a id="rule-F17"></a>F17 | **Features are named by FRD module, not by role.** `users` serves both consoles (platform administrators and tenant users); `usage` serves the platform report and the tenant view, which show the same counts (FR-004, FR-010). |
| <a id="rule-F18"></a>F18 | **The address of a page follows the menu and is written in one place** (`src/constants/addressMap.ts`): menu group, then page, then action or record, lower case, no dash (for example `/tenants/tenantlist`, `/employees/photoupload`). A renamed address goes in `LEGACY_ADDRESSES` and redirects with 308. The check is switched on by `routeMap.prefixes`. **[checked]** |

<a id="s-0-3"></a>

## 0.3 Back-end rules (`backend`, Python 3.12, FastAPI)

The back end has two top-level packages, `apps` and `libs`; the back-end folder is the source root, so code imports `apps.<app>` and `libs.<lib>`. Folder and file names are `lower_snake_case`.

| ID | Rule |
|---|---|
| <a id="rule-B1"></a>B1 | **`apps/` holds things that run** (an API, a worker, a scheduler, a command tool). Each app has `__init__.py`, `main.py` (with `create_app()`, or the worker entry) and the folders it needs among `routers dependencies schemas presenters middleware tasks commands utils constants enums`. |
| <a id="rule-B2"></a>B2 | **`libs/` holds the business knowledge** several apps share. Each lib is a package with `__init__.py` (its public door, with `__all__`) and the folders it needs among `services repositories models errors ports policies enums`. **[checked]** |
| <a id="rule-B3"></a>B3 | **Direction of imports:** `apps` import `libs`; a lib never imports an app; an app never imports another app (share code through a lib). Libraries are in four layers (below); a lib imports only its own layer or a lower one; every library is listed in a layer; two libraries must not import each other. **[checked]** |
| <a id="rule-B4"></a>B4 | **Routers are thin:** route, dependency (guard), schema validation, one service call. No repository and no database tool is imported. **[checked]** |
| <a id="rule-B5"></a>B5 | **Repositories are the only code that touches the database.** One folder per entity: `contract.py` (a `Protocol`, the promise), `database.py` (the SQLAlchemy version), `__init__.py`; no repository file directly in `repositories/`. Services depend on the contract. The database tools (`sqlalchemy`, `asyncpg`, `pgvector`) are imported only in `libs/database`, in `models/` and in `repositories/<entity>/database.py`. **[checked]** |
| <a id="rule-B6"></a>B6 | **SQLAlchemy 2 (async) is the only ORM and Alembic the only migration tool.** Migrations live in `backend/migrations/`. A model lives in the library that owns the table (`models/<entity>_model.py`); the migration environment imports them through `libs/database`. The face-template column uses `pgvector` with an HNSW cosine index. Hand-written SQL only inside a migration. |
| <a id="rule-B7"></a>B7 | **One exception per file**, `<reason>_exception.py`, in the library's `errors/` folder, extending the base exception in `libs/common`. Every rejection code of the API (FR-031, for example `HEAD_TURNED_AWAY`) is one exception. **[checked: suffix]** |
| <a id="rule-B8"></a>B8 | **Request and response shapes are Pydantic schemas**, one per file, `<thing>_schema.py`, in the app's `schemas/<area>/`, never directly in `schemas/`. A response is shaped by a `*_presenter.py`, so secrets (a key hash, a password hash, a face template) never leave the server. **[checked]** |
| <a id="rule-B9"></a>B9 | **File names are snake_case with a role suffix:** `_router.py _service.py _schema.py _dependency.py _middleware.py _presenter.py _exception.py _port.py _policy.py _model.py _task.py _command.py _util.py`; tests `test_*.py`; test stand-ins `*_fakes.py`. **[checked]** |
| <a id="rule-B10"></a>B10 | **Two callers, two apps, two sign-ins.** The device-facing API (`recognition_api`) authenticates with an API key; the administrator API (`admin_api`) with user, password and a second factor. Shared sign-in rules live in `libs/access`. |
| <a id="rule-B11"></a>B11 | **Background work:** queue names and job contracts in `libs/queues`; the code that runs a job in `apps/worker/tasks/`; timed jobs in `apps/scheduler`; command-line tasks (seed data, first administrator) in `apps/control_panel/commands/`. |
| <a id="rule-B12"></a>B12 | **Settings come from `config/`** (typed, read from environment variables with pydantic-settings). No `os.environ` or `os.getenv` outside `config/`. **[checked]** |
| <a id="rule-B13"></a>B13 | **Tests:** `test_*.py` beside the code; `tests/api`, `tests/e2e`, `tests/security` (OWASP API checks, key and tenant boundaries), `tests/load` (the 15 to 25 checks per second target), `tests/accuracy` (the labelled picture set: FAR, FRR, APCER, BPCER, latency; see FR-043). |
| <a id="rule-B14"></a>B14 | **A new FRD module gets a new library, not a bigger old one.** Use the library name in the module map ([Part 3](#s-3)). |
| <a id="rule-B15"></a>B15 | **Routers are grouped by module** once an app serves more than one module or has more than three routers: `routers/<module>/<thing>_router.py`. **[checked]** |
| <a id="rule-B18"></a>B18 | **Model back-ends are swappable behind one port.** Inside `ml_runtime`, each model family (detector, embedder, live-person) has a `ports/` contract, one file per back-end, and a `factory.py` that picks the back-end from `config/` settings. Callers never name a back-end. The enrolment photo-quality gate (no face, many faces, too small, off-centre, blurred, dark, bright) is a service of `presence_gate` and returns a coded, structured error, never a bare 500. |
| <a id="rule-B16"></a>B16 | **Model runtimes are isolated.** `onnxruntime` and `cv2` are imported only inside `libs/ml_runtime`, behind a port. Tests use a fake port; heavy work runs in one bounded thread pool owned by `ml_runtime`, so a slow image never blocks other requests (FR-042). **[checked]** |
| <a id="rule-B17"></a>B17 | **A library's `__init__.py` is its public door.** Code outside a library imports it as `libs.<lib>`, never `libs.<lib>.<file>`. **[checked]** |

## 0.4 Quick decision table

| I am adding… | Put it in… |
|---|---|
| A new page address (URL) | `frontend/src/app/(platform)` or `(tenant)/<menu group>/<page>/page.tsx`, thin, and its value in `ROUTES` ([F18](#rule-F18)) |
| A whole screen | `features/<f>/components/<Thing>Page/` |
| A button, input or modal used everywhere | `src/components/ui/<Name>/` |
| The menu, top bar or shell of a console | `src/components/layout/<Name>/` |
| A call to the admin API | `features/<f>/services/<thing>.service.ts`, used by a hook |
| A new API endpoint of the device API | `apps/recognition_api/routers/<module>/<thing>_router.py` + schema + one service call |
| A new endpoint of the console | `apps/admin_api/routers/<module>/<thing>_router.py` + schema + one service call |
| A request or response shape | `apps/<app>/schemas/<area>/<thing>_schema.py` (+ a presenter for a response) |
| A guard (key, session, role, tenant) | `apps/<app>/dependencies/<thing>_dependency.py` |
| A business rule | `libs/<domain>/services/<thing>_service.py` |
| A database read or write | `libs/<domain>/repositories/<entity>/` |
| A table change | `libs/<domain>/models/<entity>_model.py` and an Alembic migration in `backend/migrations/` |
| A rejection code | `libs/<domain>/errors/<reason>_exception.py` |
| A face-detect, embed or live-person model step | `libs/ml_runtime/` behind a port; callers use the port |
| A background job | contract in `libs/queues`, runner in `apps/worker/tasks/<name>_task.py` |
| A timed job (retention purge, 80% allowance warning) | `apps/scheduler/tasks/<name>_task.py` |
| A command-line task (seed data, first administrator) | `apps/control_panel/commands/<name>_command.py` |
| A new setting | `backend/config/<area>.py` and `.env.example` |
| Code for a new FRD module | A new feature (front end) and a new library (back end), named in the module map |

## 0.5 Checks before finishing

1. No file sits where a rule says it should not (loose files in a feature root, kebab-case component folders, a repository file outside its entity folder).
2. Every new library has `__init__.py`; every new component folder has `index.ts`.
3. No import goes upward ([G3](#rule-G3)); nothing reaches into another library or feature ([B17](#rule-B17), [F7](#rule-F7)); `onnxruntime` and `cv2` appear only in `ml_runtime` ([B16](#rule-B16)).
4. `npm run lint` (front end) and `make lint-structure` (back end) show 0 violations; unit tests, type check and header check pass.

---

<a id="s-1"></a>

# 1. Part 1 — Collapsed view (every folder, in plain words)

Think of the project as a **building with two wings**: the **console** (what administrators see in a browser) and the **service** (the Python engine that recognises faces, keeps the data and applies the rules).

## 1.1 Whole project

```text
source-code/
├── frontend/              the administrator console (website)
├── backend/               the Python service: device API, console API, workers
├── docs/                  design notes; openapi/ holds the committed API contract exports
├── scripts/               check.sh (the one gate: `make check`), repo.sh (up, down, seed)
├── Makefile               thin shortcuts to scripts/ (check, up, down, seed)
├── docker-compose.yml     starts PostgreSQL (pgvector) and Redis on a laptop
├── .dockerignore          keeps .env, models and caches out of images
├── CLAUDE.md              service map, ports, contract files, fast checks (read first)
├── README.md              start here
└── .env.example           the settings the service reads, values empty (never the real .env)
```

## 1.2 Front end (the console)

```text
frontend/
├── .storybook/            settings for Storybook, the catalogue of screen pieces
├── public/                pictures and fixed files
├── scripts/               small helpers (build colours, structure check, header check)
├── stories/               one Storybook card per shared piece
├── tests/                 e2e/ (browser journeys) · ux/ · visual/ (compare with wireframes)
├── tokens/                brand colours, sizes and fonts, written once
└── src/
    ├── app/               the addresses (URLs) of the console, and nothing else
    ├── components/        building blocks used by two or more features
    │   ├── ui/            button, input, modal, tabs, status pill
    │   ├── layout/        shell, side menu, top bar, breadcrumbs
    │   └── console/       shared console pieces (confirm with reason, copy-once secret, empty state)
    ├── features/          one folder per FRD module area; each self-contained
    │   ├── auth/          sign-in and second factor (both consoles)
    │   ├── tenants/       create, list, suspend, limits; platform overview
    │   ├── users/         platform administrators and tenant users, roles
    │   ├── usage/         the usage report and the tenant usage view
    │   ├── sites/         sites and groups
    │   ├── api-keys/      create, list, revoke keys
    │   ├── policy/        match strictness and presence limits
    │   ├── employees/     list, edit, photo upload (single and bulk)
    │   └── monitoring/    tenant dashboard (KPIs) and audit logs
    ├── lib/               server client, errors, settings
    ├── constants/         routes (the address map), configuration
    ├── providers/         wrappers that give every page shared services
    ├── store/             memory kept in the browser (who is signed in, which tenant)
    ├── styles/            style sheets and brand tokens
    ├── types/             TypeScript shapes used everywhere
    └── proxy.ts           checks the address and the sign-in before a page opens
```

## 1.3 Back end (the Python service)

```text
backend/
├── apps/                  programs that actually run
│   ├── recognition_api/   the device-facing API: enrol, verify, identify, live-person check, telemetry
│   ├── admin_api/         the console's API: tenants, users, keys, policy, employees, usage, logs
│   ├── worker/            slow jobs away from the request: bulk photo enrolment, report export
│   ├── scheduler/         jobs on a clock: log retention, allowance warnings, usage roll-up
│   └── control_panel/     command-line tools: load first data, create the first administrator
├── libs/                  shared business knowledge, used by the programs above
│   ├── common/            error base, ids, clock (IST), helpers every part uses
│   ├── database/          the connection, session and the model base
│   ├── cache/             Redis: key cache, rate limits
│   ├── queues/            the waiting line of background jobs
│   ├── audit/             the record of every check and every administrator action
│   ├── observability/     health, metrics, request tracing
│   ├── ml_runtime/        the face models behind ports: decode, detect, embed, live-person
│   ├── tenants/           tenants, lifecycle, limits, feature switches
│   ├── accounts/          administrator users, roles, second factor, sessions
│   ├── sites/             sites and groups
│   ├── api_keys/          keys: create, hash, verify, revoke
│   ├── policy/            match strictness, presence limits, pass marks
│   ├── employees/         enrolled employees and their face templates
│   ├── recognition/       one-to-one verify, one-to-many identify, the decision
│   ├── liveness/          the live-person check (multi-photo, single, infrared hook)
│   ├── presence_gate/     close, centred and facing the camera; ignore passers-by
│   ├── usage/             counting checks per tenant, day and month
│   ├── telemetry/         summary figures, logs view, reports
│   ├── privacy/           delete an employee's data, retention rules
│   ├── access/            who is calling and what they may do (keys, sessions, tenant filter)
│   └── pipeline/          one full check: gate, live-person, embed, match, decide, count, record
├── config/                settings read from the environment, checked on start
├── migrations/            Alembic: the history of table changes
├── models/                the model files (ONNX), fetched at build time, not committed
├── tests/                 api/ · e2e/ · security/ · load/ · accuracy/
├── scripts/               check_structure.py, header check, model fetch
├── pyproject.toml         dependencies and tool settings (ruff, mypy, pytest), managed with uv
├── uv.lock                the exact versions (committed); no requirements.txt
├── CLAUDE.md              the commands and gotchas of this side
├── Makefile               lint-structure, test, run
└── Dockerfile             the small headless container (python 3.12 slim, models pre-baked)
```

## 1.3a Things that exist on disk but are not part of the structure

`node_modules`, `.next`, `storybook-static`, `test-results`, `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.venv`, `models/*.onnx`, `*.tsbuildinfo`. They are made by tools and are never committed ([G4](#rule-G4)).

---

<a id="s-2"></a>

# 2. Part 2 — Expanded view (strategy: what goes where, and why)

## 2.1 The idea in one paragraph

The **front end** is a thin console: pages hold no logic, each business area is a self-contained feature, and the menu of each console comes from its Information Architecture. The **back end** keeps *what runs* (apps) apart from *what the business knows* (libs). Both callers, the biometric terminal and the console, go through thin routers into the same services, so the same rule is written once. The face models sit behind one port, so they can be faked in a test and swapped (CPU to GPU) without touching a rule.

## 2.2 Front end, expanded

```text
frontend/src/
├── app/                                      ROUTES ONLY (rule F1)
│   ├── layout.tsx  page.tsx  globals.css
│   ├── (public)/login/page.tsx               renders SignInPage (both consoles)
│   ├── (platform)/                           Platform Super Admin console (IA 01)
│   │   ├── layout.tsx                        wraps every page in PlatformShell
│   │   ├── overview/page.tsx                 landing: Platform Overview
│   │   ├── tenants/                          menu group "Tenants" (rule F18)
│   │   │   ├── tenantlist/page.tsx           Tenant List and Status
│   │   │   ├── createtenant/page.tsx         Create Tenant
│   │   │   └── tenantlimits/[tenantId]/page.tsx   Tenant Limits and Features
│   │   ├── usage/platformusage/page.tsx      Platform Usage Report
│   │   └── administration/platformusers/page.tsx   Platform Administrator Users
│   ├── (tenant)/                             Tenant Admin console (IA 02)
│   │   ├── layout.tsx                        wraps every page in TenantShell
│   │   ├── dashboard/page.tsx                landing: Tenant Dashboard (KPIs)
│   │   ├── employees/{employeelist,photoupload}/page.tsx
│   │   ├── sitesandkeys/{sitesandgroups,apikeys}/page.tsx
│   │   ├── policy/matchpolicy/page.tsx       Match Strictness and Policy
│   │   ├── monitoring/{auditlogs,tenantusage}/page.tsx
│   │   └── users/tenantusers/page.tsx        Tenant Users and Roles
│   └── api/                                  server-side route handlers, only if needed
│
├── components/                               USED BY TWO OR MORE FEATURES (rule F5)
│   ├── ui/                                   Button/ Input/ Select/ Switch/ Tabs/ Modal/ Pill/ + index.ts
│   ├── layout/                               PlatformShell, TenantShell, SideMenu, TopBar, Breadcrumbs
│   └── console/                              ConfirmWithReason, SecretShownOnce, EmptyState, FilterBar
│
├── features/<feature>/                       ONE BUSINESS AREA (rule F6)
│   ├── components/<Name>/                    screens (…Page), glue (…Route), pieces
│   ├── hooks/                                useThing.ts, <feature>.keys.ts
│   ├── services/                             thing.service.ts (calls the admin API)
│   ├── schemas/                              thingSchema.ts (zod)
│   ├── types/  utils/  constants/  store/    only what the feature needs
│   └── index.ts                              the public door (rule F7)
│
├── lib/                                      api-client.ts, errors.ts, env.ts, queryClient.ts
├── constants/                                addressMap.ts (ROUTES, LEGACY_ADDRESSES), config.ts
├── providers/  store/  styles/  types/
└── proxy.ts
```

### What goes where, and the benefit

| Folder | Put here | Do not put here | Benefit |
|---|---|---|---|
| `app/` | URL folders, `page.tsx`, `layout.tsx` | Logic, data calls | Every address of both consoles is in one place |
| `components/ui` | Look-and-feel pieces with no business meaning | Anything that knows about tenants | One button for the whole console |
| `components/layout` | The two shells and their menus (from the IAs) | Screen content | A menu change does not touch screens |
| `components/console` | Shared pieces with console meaning (confirm with reason, secret shown once) | Pieces of one feature | Same wording and behaviour everywhere |
| `features/<f>/components` | The feature's screens and parts | Pieces another feature uses (promote them) | Everything about the area is together |
| `features/<f>/hooks` | Load and save with TanStack Query | Markup | Screens stay readable |
| `features/<f>/services` | The exact admin-API calls | Screen logic | One place to change when an API changes |
| `lib/` | The configured client, errors | Feature code | One error format |
| `store/` | Browser-only memory | Copies of server lists | No stale data |

<a id="s-2-3"></a>

## 2.3 Back end, expanded

```text
backend/
├── apps/
│   ├── recognition_api/                      DEVICE-FACING API (key sign-in)
│   │   ├── main.py                           create_app(): settings, routers, middleware
│   │   ├── routers/<module>/                 thin routes
│   │   │   ├── enrollment/                   faces_router.py (enrol, replace, delete), …
│   │   │   ├── recognition/                  verify_router.py, identify_router.py
│   │   │   ├── liveness/                     liveness_router.py
│   │   │   ├── telemetry/                    summary_router.py, logs_router.py
│   │   │   ├── keys/                         keys_router.py (key-management calls, FR-008.4)
│   │   │   └── health/                       health_router.py (health, ready, metrics)
│   │   ├── schemas/<area>/                   one file per request / response shape
│   │   ├── dependencies/                     api_key_dependency.py, tenant_dependency.py, rate_limit_dependency.py
│   │   ├── presenters/                       shape the reply, remove secrets
│   │   ├── middleware/                       request_id_middleware.py, body_size_middleware.py (413)
│   │   └── constants/  enums/  utils/
│   ├── admin_api/                            CONSOLE API (user, password, second factor)
│   │   ├── main.py
│   │   ├── routers/{tenants,accounts,workspace,employees,usage,monitoring}/
│   │   ├── schemas/  dependencies/  presenters/  middleware/
│   ├── worker/                               SLOW JOBS (no web port)
│   │   ├── main.py
│   │   └── tasks/                            bulk_enrol_task.py, export_report_task.py
│   ├── scheduler/                            TIMED JOBS
│   │   └── tasks/                            log_retention_task.py, allowance_warning_task.py, usage_rollup_task.py
│   └── control_panel/commands/               seed_demo_command.py, create_super_admin_command.py
│
├── libs/<lib>/                               BUSINESS KNOWLEDGE (rule B2)
│   ├── services/                             the rules, with test_*.py beside each
│   ├── repositories/<entity>/                contract.py, database.py, __init__.py
│   ├── models/                               <entity>_model.py (SQLAlchemy tables)
│   ├── ports/                                what the lib needs from outside (Protocols)
│   ├── policies/                             decision rules (account lock, allowance warning)
│   ├── errors/                               one <reason>_exception.py per file
│   ├── enums/
│   └── __init__.py                           the public door (rules B2, B17)
│
├── config/                                   app, auth, database, cache, models, limits + env validation
├── migrations/                               Alembic env.py and versions/
├── models/                                   *.onnx (fetched at build, not committed)
├── tests/                                    api/ e2e/ security/ load/ accuracy/
├── scripts/  pyproject.toml  Makefile  Dockerfile
└── structure.config.json  structure-allowlist.json
```

### Back-end layers (rule B3)

```text
apps       recognition_api · admin_api · worker · scheduler · control_panel
   ↓ may use
core       access · pipeline                                           (application core)
   ↓
domain     tenants · accounts · sites · api_keys · policy · employees
           recognition · liveness · presence_gate · usage · telemetry · privacy
   ↓
technical  database · cache · queues · audit · observability · ml_runtime
   ↓
base       common
```

A layer may use anything below it and nothing above it. Inside the domain layer two libraries must not import each other; where they need each other they go through a port (for example `recognition` needs the stored templates of `employees` through a port that the application core fills).

### What goes where, and the benefit

| Folder | Put here | Do not put here | Benefit |
|---|---|---|---|
| `apps/*/routers` | Routes, guard, one service call | Business rules, database calls | Easy to read and secure |
| `apps/*/schemas` | Input checks and response shapes | Logic | A bad request is stopped at the door |
| `apps/*/presenters` | Shaping what is returned | Database calls | Secrets never leave the server |
| `libs/*/services` | The rules | HTTP code | Rules are shared by every app and tested alone |
| `libs/*/repositories` | Database reads and writes behind a contract | Rules | The database can be faked in tests |
| `libs/*/errors` | One error per reason | Generic errors | Every rejection code is stable and documented |
| `libs/ml_runtime` | Model sessions, image decode, the one thread pool | Business rules | CPU to GPU is a change in one place; tests use a fake |
| `libs/pipeline` | The full check, step by step | HTTP code | One tested path for every caller (terminal, console, sandbox) |
| `libs/queues` + `apps/worker` | Queue names and contracts / the job runners | HTTP | A slow task never blocks a terminal |
| `migrations/` | The history of table changes | Hand-written SQL elsewhere | One owner of the database shape |
| `config/` | Typed settings | Secrets in code | Safe deployment per environment (cloud and on-premise) |

### Database and tenant rule in plain words

SQLAlchemy describes the tables and Alembic changes them. Code reads and writes through repositories only. Every tenant-owned table carries the tenant identifier (the model is flat, FR-007.3) and every repository method takes the tenant from the verified caller, never from the request body (FR-044). Face templates are stored only as versioned 128-number vectors in a `pgvector` column; the photo is never stored.

---

<a id="s-3"></a>

# 3. Part 3 — Module map (FRD modules to folders)

> **Colour rule:** module names come from FRD v0.4 (stated). The feature, library, app and route-group columns are **Suggested by Deepmindz — ABC to confirm** (the team confirms them in [§6](#s-6)).

## 3.1 The map

Status is what exists today: **POC** = the proof of concept has the behaviour as scripts or routes, not yet in this structure; **Planned** = no code.

| FRD | Module | Front-end feature | Console shell | Python library(ies) | App(s) | Status |
|---|---|---|---|---|---|---|
| M001 | Platform and Tenant Management | `tenants`, `users`, `usage` | `(platform)` | `tenants`, `accounts`, `usage` | `admin_api`, `scheduler` | Planned |
| M002 | Tenant Workspace Administration | `sites`, `api-keys`, `policy`, `users`, `usage` | `(tenant)` | `sites`, `api_keys`, `policy`, `accounts`, `usage` | `admin_api`, `recognition_api` (key calls) | Planned |
| M003 | Employee Enrollment | `employees` | `(tenant)` | `employees` (+ `ml_runtime`, `pipeline`) | `recognition_api`, `admin_api`, `worker` | POC (API), Planned (console) |
| M004 | Recognition | none | none | `recognition`, `pipeline` | `recognition_api` | POC |
| M005 | Live-Person (Anti-Spoofing) Checks | none | none | `liveness` (+ `ml_runtime`) | `recognition_api` | POC |
| M006 | Presence Gate | none | none | `presence_gate`, `policy` | `recognition_api` | POC |
| M007 | Audit, Monitoring and Reporting | `monitoring`, `usage` | `(tenant)` | `audit`, `telemetry`, `observability` | `recognition_api`, `admin_api`, `worker` | POC (logs, KPIs), Planned (console, reports) |
| M008 | Privacy and Data Protection | `employees` (delete) | `(tenant)` | `privacy`, `employees` | `recognition_api`, `admin_api`, `scheduler` | POC (in-memory images), Planned (delete, retention) |
| M009 | Integration (REST API) | none | none | `access`, `common` (rejection codes) | `recognition_api` | POC |
| M010 | End-User Web Applications | later features | later shell | later | later | Phase 2, not started |
| M011 | Deployment and Tenancy Models | none | none | `config`, `database` (tenant filter) | all | Planned |
| M012 | Non-Functional Requirements | none | none | `observability`, `cache`, `tests/load`, `tests/accuracy` | all | POC (measured) |

### What the map tells us

* **The device API already exists as a proof of concept.** M003 to M009 are the behaviour that the POC proved (32 ms, 61 ms and 104 ms on CPU). The structure gives each piece a named home, so the POC code is moved in library by library, with its tests.
* **The console is new.** Features and libraries for M001 and M002, and the console parts of M003, M007 and M008, are planned.
* **`pipeline` is the one place that joins the domain libraries into a check.** The routers of `recognition_api`, the console's enrol-by-photo and the sandbox call it, so the order (gate, live-person, embed, match, decide, count, record) is written once.
* **M010 (Phase 2 web apps) is deliberately empty.** It gets new features and, if the look differs, a new shell when its wireframes exist.

<a id="s-3-2"></a>

## 3.2 Planned folders for later modules (names only)

* Front end: `features/enrollment-app`, `features/verification-terminal`, `features/operator`, `features/self-service` (M010, Phase 2), route group `(workspace)`.
* Back end: `libs/reports` (M007 export and schedule), `libs/dpdp` (M008 consent and retention roadmap), `libs/deployment` (M011 on-premise licence and update checks) if the on-premise delivery needs them.

---

<a id="s-4"></a>

# 4. Part 4 — Module view (expanded, folder by folder)

## 4.1 Module M003 — Employee Enrollment (device API, console, worker)

### Front end

```text
frontend/src/
├── app/(tenant)/employees/employeelist/page.tsx      → EmployeeListPage
├── app/(tenant)/employees/photoupload/page.tsx       → PhotoUploadPage
└── features/employees/
    ├── components/
    │   ├── EmployeeListPage/          search, filter, row actions
    │   ├── EmployeeTable/             the table (cards on a phone)
    │   ├── EditEmployeeDialog/        name, groups, custom details
    │   ├── PhotoUploadPage/           one employee or bulk
    │   ├── SinglePhotoForm/           ID, name, group, one photo
    │   ├── BulkUploadPanel/           photos and list file
    │   └── UploadResultReport/        accepted / refused with reason
    ├── hooks/        useEmployees.ts  useEnrollEmployee.ts  useBulkEnroll.ts  employees.keys.ts
    ├── services/     employees.service.ts  enrollment.service.ts
    ├── schemas/      employeeSchema.ts  enrollSchema.ts
    ├── types/        employee.types.ts  enrollment.types.ts
    ├── utils/        parseBulkList.ts
    ├── constants/    employees.constants.ts
    └── index.ts
```

### Back end

```text
backend/
├── apps/recognition_api/
│   ├── routers/enrollment/faces_router.py                 POST /v1/faces/enroll, replace, delete
│   ├── schemas/enrollment/{enroll_request_schema.py, enroll_response_schema.py}
│   ├── presenters/enroll_response_presenter.py            no template in the reply
│   └── dependencies/{api_key_dependency.py, tenant_dependency.py}
├── apps/admin_api/
│   ├── routers/employees/{employees_router.py, photo_upload_router.py}
│   └── schemas/employees/{employee_schema.py, bulk_upload_schema.py}
├── apps/worker/tasks/bulk_enrol_task.py                   runs a bulk upload photo by photo
├── libs/employees/
│   ├── services/{enrollment_service.py, employee_service.py}
│   ├── repositories/{employee/, face_template/}           contract.py, database.py, __init__.py each
│   ├── models/{employee_model.py, face_template_model.py} template = pgvector column
│   ├── ports/quality_gate_port.py                         the quality check, filled by pipeline
│   ├── errors/{duplicate_employee_exception.py, photo_rejected_exception.py}
│   └── __init__.py
├── libs/ml_runtime/                                       decode, detect, embed behind ports
└── libs/pipeline/services/enrollment_pipeline_service.py  quality gate, live-person, embed, store
```

Tests: `libs/employees/services/test_enrollment_service.py`, `tests/api/test_enroll.py`, `tests/security/test_tenant_boundary_enroll.py`, `tests/accuracy/test_enrollment_quality_set.py`.

## 4.2 Module M004 to M006 — one check at the gate (device API)

```text
backend/
├── apps/recognition_api/routers/recognition/{verify_router.py, identify_router.py}
│                         routers/liveness/liveness_router.py
├── libs/pipeline/services/check_pipeline_service.py       gate → live-person → embed → match → decide → count → record
├── libs/presence_gate/services/{presence_gate_service.py, dwell_service.py}
│                      policies/presence_limits_policy.py
├── libs/liveness/services/{burst_liveness_service.py, single_photo_liveness_service.py, infrared_hook_service.py}
├── libs/recognition/services/{verify_service.py, identify_service.py, decision_service.py}
│                    repositories/vector_search/{contract.py, database.py, __init__.py}   HNSW cosine search
├── libs/ml_runtime/{ports/, services/}                    one bounded thread pool
├── libs/usage/services/usage_counter_service.py           one check = one count, photos recorded too
└── libs/audit/services/check_log_service.py               one row per check, cannot be changed
```

Tests: `tests/api/test_verify_identify.py`, `tests/accuracy/test_far_frr_apcer_bpcer.py` (FR-043 table), `tests/load/locustfile.py` (15 to 25 checks per second per 8-core server).

## 4.3 Module M001 and M002 — tenants, keys and policy (console)

```text
frontend/src/features/
├── tenants/components/{TenantListPage, CreateTenantPage, TenantLimitsPage, PlatformOverviewPage, ConfirmOffboardDialog}/
├── api-keys/components/{ApiKeysPage, CreateKeyDialog, SecretShownOnceDialog}/
├── policy/components/{MatchPolicyPage, StrictnessSlider, PresenceLimitsForm}/
└── users/components/{PlatformUsersPage, TenantUsersPage, InviteUserDialog}/

backend/
├── apps/admin_api/routers/{tenants/tenants_router.py, tenants/limits_router.py, workspace/{sites,api_keys,policy}_router.py, accounts/users_router.py}
├── libs/tenants/{services/{onboarding_service.py, lifecycle_service.py, limits_service.py}, repositories/tenant/, models/tenant_model.py, errors/, policies/allowance_warning_policy.py}
├── libs/api_keys/{services/{key_service.py, key_verification_service.py}, repositories/api_key/, models/api_key_model.py, errors/}
├── libs/policy/{services/policy_service.py, repositories/policy_value/, models/policy_value_model.py, policies/platform_limits_policy.py}
├── libs/accounts/{services/{sign_in_service.py, mfa_service.py, user_service.py}, policies/account_lock_policy.py, repositories/{user/, session/}, models/}
└── libs/access/…                                  see 4.4
```

Guards are written in the **app** (`dependencies/`); `libs/access` holds the rules they call.

## 4.4 Shared — access, platform and the shells

```text
backend/libs/
├── access/services/{api_key_authentication_service.py, session_authentication_service.py, tenant_scope_service.py}   who is calling, which tenant
├── common/{errors/base_exception.py, services/clock_service.py (IST), enums/outcome_enum.py}
├── database/{services/session_service.py, models/base_model.py}                    the async session and the model base
├── cache/services/{key_cache_service.py, rate_limit_service.py}                    Redis, per-key requests per minute
├── queues/{ports/job_queue_port.py, services/job_names_service.py}
├── observability/services/{health_service.py, metrics_service.py, tracing_service.py}
└── audit/{services/audit_service.py, repositories/audit_log/, models/audit_log_model.py}
```

---

<a id="s-5"></a>

# 5. Part 5 — Starter set (day one)

The project starts empty, so there are no differences to list. On day one the skill creates:

1. `frontend/` and `backend/` folders with the checkers and their configuration:
   `python -I <skill>/scripts/init_structure.py --root source-code --profile nextjs-fastapi --author "Deepmindz presales"`
2. The five apps, then the libraries in their layers, then one feature per module area:
   `new_item.py ... app recognition_api` · `app admin_api` · `app worker` · `app scheduler` · `app control_panel`
   `new_item.py ... lib common --layer 0` · `lib database --layer 1` · `lib ml_runtime --layer 1` · `lib tenants --layer 2` · … · `lib pipeline --layer 3`
   `new_item.py ... feature tenants` · `feature employees` · …
3. `backend/structure.config.json` with the layers of [§2.3](#s-2-3), `inferenceLib: ml_runtime`, and in the front end `routeMap.prefixes`: `["/tenants", "/usage", "/administration", "/employees", "/sitesandkeys", "/policy", "/monitoring", "/users"]`.
4. `make lint-structure` and `npm run lint` at 0 violations, both in the continuous-integration job.

---

<a id="s-6"></a>

<a id="s-6a"></a>

## 5a. What was compared with the other face project (biometric-prod)

| Their idea | Decision | Why |
|---|---|---|
| Root `CLAUDE.md` with a service and port map, and a scoped one per app | **Adopted** ([G10](#rule-G10)) | Cheap, and it stops a person or prompt grepping the whole repository |
| `docs/` contract files and a committed `openapi.json` (their own review flags it as ignored yet documented) | **Adopted**: `docs/openapi/` is committed and regenerated by `make check` | One contract both sides read |
| `providers/` with `contract.py`, `factory.py`, `errors.py`, `settings.py` (deepface, insightface, mtcnn) | **Adopted** as [B18](#rule-B18) inside `ml_runtime` | Same idea we need to swap detectors and embedders |
| Enrolment quality gate with coded errors (NO_FACE, TOO_BLURRY ...) | **Adopted** in `presence_gate` | Matches FR on enrolment quality |
| `scripts/check.sh` and `make check` as the final gate | **Adopted** ([G10](#rule-G10)) | One command for all checks |
| `uv` + `pyproject.toml` + `uv.lock`, no `requirements.txt` | **Adopted** | Repeatable installs |
| pnpm multi-package workspace, `packages/ui`, `packages/device-sdk`, `shared/branding` | Not adopted | One console only; devices call REST, so there is no kiosk UI or SDK in this scope. Revisit if a kiosk client is added |
| `archive/` of the legacy server, PM2 `ecosystem.config.cjs` | Not adopted | No legacy code; the service runs in containers |
| A flat `recognition` app (routes, providers, auth, quality in one package) | Not adopted | Their own review lists dead code, duplicated front ends and a hard-coded database password; our layered `libs/` with checkers ([B3](#rule-B3), [B12](#rule-B12), [B17](#rule-B17)) prevents those |
| Hard-coded database URL, `COPY .env` in the Dockerfile (flagged in their review) | **Lesson**: [G11](#rule-G11) | Make it a rule, not advice |

---

# 6. Points for the team to confirm

| # | Question | Recommendation |
|---|---|---|
| 1 | Is the back end Python (FastAPI) with the proof-of-concept models kept, and Next.js used only for the admin console? | Yes: the measured speed was on Python and ONNX Runtime |
| 2 | Two APIs (`recognition_api` for terminals, `admin_api` for the console) with separate sign-in ([B10](#rule-B10)), or one? | Two: different callers, different sign-in, and the device API can scale on its own |
| 3 | Where do the key-management calls of FR-008.4 live? | In `recognition_api` (`routers/keys`), protected by an administrator-scope key; the console uses `admin_api` |
| 4 | Are `pipeline` and `access` in the top layer, and may domain libraries reach each other only through ports? | Yes (rule [B3](#rule-B3)) |
| 5 | Which queue and worker tool (for example Redis-based) and which scheduler? | Decide in the HLD; the structure only needs the `queues` port |
| 6 | Where do tenant rules live: a tenant column on every table with a repository filter, or row-level security in PostgreSQL, or both? | Both: the repository filter is the rule, row-level security is the safety net |
| 7 | Models in `backend/models/` fetched at build time (not committed) or kept in object storage? | Fetched at build and baked into the container for offline start (on-premise needs this) |
| 8 | Do we keep one front-end app with two shells, `(platform)` and `(tenant)`, or two apps? | One app, two shells ([F16](#rule-F16)); split later only if the release cycles differ |
| 9 | Planned folders in [§3.2](#s-3-2): agreed? | Yes; create each library or feature only when its first story is built |
| 10 | The look of the console follows the ABC client brand guidelines created by Deepmindz (published with the wireframes). Confirm, or supply the customer's own. | Confirm now; tokens are replaceable in one place (`tokens/`) |
| 11 | Is a kiosk client (SDK or UI package) in scope later? If yes, add `packages/` and a pnpm workspace then. | Not now; devices use the REST API |
