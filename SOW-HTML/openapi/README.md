# openapi

Exported OpenAPI files and the static Swagger page of the APIs. Never served by the production apps (they answer 404 for /docs, /redoc and /openapi.json).

| File | What |
|---|---|
| `admin-api.json`, `recognition-api.json` | the OpenAPI 3 description of each app, with the standard failure body on every operation |
| `index.html` | the Swagger page with both files inside; opens offline; local scripts in `vendor/` (swagger-ui-dist 5.36.0, Apache-2.0) |

Make them again after routes change (from `backend/`):
```
python -m scripts.export_openapi ../docs/openapi
python -m scripts.render_openapi_page ../docs/openapi
```
The contract test `tests/security/test_openapi_contract.py` fails when a route is missing from the files; the docs profile test `tests/security/test_docs_profile.py` keeps production closed. Published to the review site by `SOW-HTML/publish.py`.
