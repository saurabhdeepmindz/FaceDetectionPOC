# Integration pack for ABC's developers

| File | What |
|---|---|
| `INTEGRATION-GUIDE.md` / `.html` | How the calls fit together, the terminal flow, errors and retries, example code, go-live checklist. Start here. |
| `REASON-CODES.md` / `.html` | Every failure code with the HTTP status, the message, the hint and what the program should do. Made from the code. |
| `../openapi/recognition-api.json` and `../openapi/index.html` | The exact fields of every call (OpenAPI 3) and the Swagger page that opens offline. |
| `../customer-testing/fdapi_test.py` | A helper that sends photos from the command line (enrol, verify, identify, liveness, inspect). |

Make the reason code file and the OpenAPI files again after a change (from `source-code/backend/`):
```
python -m scripts.export_reason_codes ../../Docs/integration
python -m scripts.export_openapi ../../Docs/openapi
```
A test fails when the guide lacks a route or `REASON-CODES.md` is out of date.
