# Brief for the user-story writers (FDAPI Phase 1, 5 Dec 2026)

You write `stories.json` for the epics assigned in your prompt, render it and check it. Epics are written and fixed
(`D:/Saurabh Verma/COE/FaceDetectionPOC/docs/Epics/_work/<epic-folder>/epic.json`); do not edit any epic, source or other epic's folder.

## Read first
1. `D:/Saurabh Verma/NewPresales/Skills/Project-Skills/create-user-stories/SKILL.md` (v1.3): slicing rule, Frontend-backend join, 19-section template, status/colour, size, test plan, security criteria in stories, RTM trace, fields, prevention questions, HF input. Follow exactly.
2. `scripts/render_stories.py` and `scripts/check_stories.py` in that skill folder: the exact `stories.json` shape (meta, sizing, contract_note, screens, contracts, stories) is defined by what they read; open them and mirror every field they use. `meta` needs at least `title`, `colour_note`; read the renderer for the rest.
3. Your epic: `epic.json` (blocks: tables with acceptance criteria `AC-...` and `AC-SEC-...`, requirement table, section 9c classes, section 11 integrations, Appendix A/B), and its `images/` (use them in `screens` map: `{screen code: {"image": "images/<file>", ...}}` as the renderer expects).
4. The HF page(s) of your screens: `docs/HF-Mockups/HighFidelityMockups/<set>/HF-...html` (read visible text, labels, messages, states, role rules). Every Frontend story has `hf`: list of `{file, states[]}`, uses the HF page's own words in criteria, and lists anything on the page it does not cover (covered / moved to story X / out of scope with reason).
5. Sources for API behaviour: `docs/HLD/Annexes/Annex-D_API-Contract-Outline_v0.1.md` (paths, replies, reason codes), HLD `docs/HLD/FDAPI_HLD-v0.9.md` (sections 7, 12, 13, 14, 19), Annex C (tables), G (security), project structure `docs/ProjectStructure/FDAPI_Project-Structure-v0.2.md`, FRD workflows `docs/FRD/workflows/*.html`, secure coding baseline `docs/foundation/SECURITY-BASELINE-v0.1.md` (shared controls `AC-SEC-PLT-nn`).
6. Allowance: `docs/Epics/_work/allowance.json` has `screens`, `fe_per_screen`, `be_per_screen` for each epic: copy them into `sizing` (with `points` {"Low":1,"Medium":2,"High":3} as the renderer expects). Add an **Observation** if the allowance looks too small or large against the stories (say so, do not hide it).

## Rules that matter for this project
- **Every epic criterion** (functional and security, every `AC-...` id in the epic's tables) is covered by at least one story, and every FRD requirement of the epic. The checker fails otherwise. Note: the checker's criterion pattern was widened to `AC-[A-Z0-9]+(-[A-Z0-9]+)*-\d{2}`; if an epic uses another id shape and the checker misses it, tell me in the report (do not edit the checker).
- Put each security criterion in the story that can make it true (server-side in Backend, visible behaviour in Frontend). Use the words of the epic criterion; `owasp` dict per story; or `sec_none` with a reason. `--require-security` must pass. Criteria that reuse a shared platform control say "uses `<platform class>`" (names from the epic's section 9c) and test only behaviour.
- Never mix Frontend and Backend in a story. Types FE / BE / INT. Actors are human roles (Platform Super Admin, Platform Support, Tenant Admin, Viewer, Integrator developer, Terminal operator, Security reviewer ...), never "the system".
- **Contracts**: one per call; the Backend story owns it, the Frontend story uses it by id. Contract ids `C-<EPICSHORT>-nn` (epic short = epic id without `EPIC-` and without hyphen inside the number, e.g. `TEN09`, `API02`, `LGN01`). Story ids `US-<EPICSHORT>-nnn`. Console calls use `/admin/v1/...`, device calls `/v1/...` per Annex D; where Annex D is silent, write "path suggested" in blue and list it in the report. Do not invent fields: where the source is silent, `{blue}` and the epic's Appendix B point.
- **API-only epics** have no Frontend stories and no pictures (`screens` map empty, `pictures` empty). Stories are Backend (owns the endpoint contract) and Integration (end-to-end checks, terminal hand-off, test packs). Test-pack stories carry `test_pack: true` and no hours.
- **Platform epic EPIC-SEC-01**: Backend stories marked `platform: true`, grouped by the 6 control groups; each of the 53 `AC-SEC-PLT-nn` covered.
- Status CONFIRMED or CONFIRMED-PARTIAL with a TBD reference for items that depend on another epic's open point (Appendix B of the epic); basis Stated / Mixed / Suggested; blue text for suggestions. Never a bare TBD.
- Add `wf_steps` to every story (use "none" for foundation stories) and the prevention questions (path identifiers, POST for credentials/personal data, rollback test for multi-row writes, shared day helper for dates, calls after session end) into rules or criteria where they apply.
- Test ids `TC-<epic short>-<story no>-<layer><nn>` (J, P, E, C, S) per the skill.
- Wording: "secure coding baseline"; never "OWASP compliance", "certified", "VAPT"; mark `{blue}CR-baseline` where the epic does. "Suggested", never "proposal". Plain English first.
- Typical size: 12 to 30 stories per epic, small enough to build in a sprint (Low/Medium/High).

## Output and checks
- Write `stories.json` into the epic's folder under `docs/Epics/_work/<epic-folder>/`.
- Render: `python -I "D:/Saurabh Verma/NewPresales/Skills/Project-Skills/create-user-stories/scripts/render_stories.py" stories.json --out-dir . --index-url ../index.html --index-label "All stories"` (inside the epic folder; output file named by the renderer).
- Check: `python -I "D:/Saurabh Verma/NewPresales/Skills/Project-Skills/create-user-stories/scripts/check_stories.py" stories.json epic.json --images-dir . --require-security` must print `RESULT: PASS`; fix and rerun until it does.
- Write via Python scripts in your own scratchpad subfolder, not by hand-typing huge JSON in one call.
- Final report (short, per epic): stories (FE/BE/INT), contracts, criteria covered, check result, paths suggested (blue), allowance observation, Appendix B points you hit that need a decision, anything not sourced.
