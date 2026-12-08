# Brief for the LLD writers (FDAPI Phase 1, 5 Dec 2026): pass 1 only (LLD document; no pseudo-code files yet)

You write the epic LLD (Markdown, then HTML) for the epics assigned in your prompt. Epics, stories and contracts are written, checked and fixed
(`D:/Saurabh Verma/COE/FaceDetectionPOC/docs/Epics/_work/<epic-folder>/epic.json`, `stories.json`). Do not edit them, the sources or another epic's folder.
Contract ownership is settled: contracts with `owned_by` are reference-only (this epic calls them, the owner epic builds them). See `docs/Epics/_work/contract-overlaps.md`.

## Read first
1. `D:/Saurabh Verma/NewPresales/Skills/Project-Skills/create-epic-lld/SKILL.md` (v1.4): the 12 fixed sections incl. 7a OWASP control table, sub-task id rules, class limits, ports for other epics, check list. Follow exactly. Read `scripts/render_md.py` (usage) and `scripts/check_owasp.py` (table columns and checks) before writing the table.
2. Your epic folder: `epic.json` (sections 9c class inventory with `[security]` tags, 11 integrations, 12 criteria, Appendix B) and `stories.json` (stories, contracts, entities, integ, algo, `cls` hints, `owasp`).
3. Project structure `docs/ProjectStructure/FDAPI_Project-Structure-v0.2.md` (layers, folders, file naming, libraries, apps) and the real skeleton under `source-code/backend` (apps, libs, migrations, tests) and `source-code/frontend/src` (features, components...). **Reuse first**: for every class or file you name, say whether it exists (keep / extend / replace / new). Do not claim a file exists unless you saw it; use `ls`.
4. HLD `docs/HLD/FDAPI_HLD-v0.9.md` and annexes (C data model, D API, G security) for tables, columns and rules; foundation security `docs/foundation/SECURITY-BASELINE-v0.1.md`.
5. Platform security classes: the LLD of EPIC-SEC-01 is written in parallel by another writer. Until it exists, cite platform classes by the names in `EPIC-SEC-01-security-baseline/epic.json` section 9c and its `stories.json` (`cls`), with `Reuse <class> (EPIC-SEC-01)` in 7a. Never redesign a platform control; name it and its epic.
6. For Frontend slices: the HF pages under `docs/HF-Mockups/HighFidelityMockups/<set>/` and the epic's `images/` (HF screen and states per slice, the component that draws each HF block; shared frame component and ported stylesheet listed once in section 6.0).

## Output (write into the epic folder under `docs/Epics/_work/<epic-folder>/`)
- `LLD-<EPIC id>-<short-title>-v0.1.md` (source) and `.html` made with `render_md.py`:
  `python -I "D:/Saurabh Verma/NewPresales/Skills/Project-Skills/create-epic-lld/scripts/render_md.py" <md> --out <html> --title "LLD <EPIC id> <name>" --subtitle "FaceDetectAPI (FDAPI) - Phase 1, draft v0.1" --back-url ../index.html`
- Sections 1 to 12 in the skill's order and headings. Section 1: counts (stories, contracts, screens, slices, sub-tasks), sources and versions (epic v0.1, stories v0.1, HLD v0.9, baseline v0.1).
- **Every story appears in at least one slice; every contract has an owner** (reference-only contracts say "owned by EPIC-X C-...; stand-in until it exists"). Sub-task ids `ST-<EPIC short>-<story no>-<BE|FE|IN>-<nn>` unique (e.g. `ST-TEN02-004-BE-01`; story no = the number in `US-TEN02-004`). One row per file in the slice file table: file path (real repo path from the structure doc), class and methods, story, contract, reserved sub-task id. A steps table for each non-trivial method; a Mermaid sequence diagram for key flows; a status diagram for any lifecycle (suspend, invite, job).
- Class limits: split a service that would pass 250 lines or a method 30 lines. Thin routers/controllers. One owner per contract.
- **7a OWASP control table**, exactly the columns of the skill, all of A01 to A10 present (a real control row or `N/A` with a reason). Every `AC-SEC-...` criterion of your stories is in the table with a class.method and sub-task that exist in a slice; no criterion missing.
- Section 8 Integration and Dependencies: every TBD-Future of the stories/epic has a port (named interface) and a stand-in; list what other epics need from this one. Section 9 build order by dependency. Section 10 test plan by test type (J, P, E, C, S, UX per screen state, WF/IT journeys) with counts taken from the stories' test plans. Section 11 open points with a suggested answer (blue), taken from the epic's Appendix B plus the design questions you hit. Section 12 version history.
- Back end is Python 3.12 / FastAPI (apps `admin_api`, `recognition_api`, `worker`, `scheduler`, `control_panel`; libraries under `backend/libs/<lib>` reached only through their `__init__`), Alembic migrations, PostgreSQL 16 with pgvector, Redis; front end Next.js/TypeScript under `frontend/src/features/<feature>`. Tests: pytest (back end), Vitest and Playwright (front end). Use the structure doc's actual names, not the skill's example names (Jest/Nest are examples of another project: translate "Jest unit" to pytest unit for the back end; keep the letter J for back-end unit tests and say so once).
- Colours: `{blue}...{/blue}` for Suggested. Wording: "secure coding baseline"; no "OWASP compliance", "certified", "VAPT". "Suggested", never "proposal". Short sentences and tables.

## Checks (must pass before you report)
- `python -I "D:/Saurabh Verma/NewPresales/Skills/Project-Skills/create-epic-lld/scripts/check_owasp.py" --lld <md> --stories stories.json --require` prints RESULT: PASS.
- Your own script check: every story id of stories.json appears in the md; every contract id appears with an owner; every ST- id unique and matching the pattern; every TBD reference of the stories appears in section 8.
- Write the md with Python scripts in your own scratchpad subfolder (not hand-typed in one giant call).
- Final report (short, per epic): file paths, counts (stories, slices, files, classes, sub-tasks), checker results, files that already exist in the skeleton (keep/extend) vs new, ports and stand-ins, design questions for the user.
