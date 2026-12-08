# FaceDetectAPI (FDAPI)

Administrator console (Next.js) and face-recognition service (Python 3.12, FastAPI). Scaffold created from `docs/ProjectStructure/FDAPI_Project-Structure-v0.2.md`.

Start here: `CLAUDE.md` (service map, contract files, commands). One gate before saying done: `make check`.

| Folder | What |
|---|---|
| `frontend/` | the administrator console |
| `backend/` | apps (recognition_api, admin_api, worker, scheduler, control_panel) and libs in layers |
| `docs/openapi/` | committed API contract exports |
| `scripts/` | `check.sh` (the one gate), `repo.sh` (up, down, seed) |

Status: skeleton. No business code yet; the structure checkers pass with 0 violations.
