# LLD change list EPIC-API-02 v0.2 (10 December 2026)

Change request CR-FDAPI-0002. The code headers name `@lld-file` of the epic's v0.2 document; this file is its change list.

### R108 - US-API02-018 Ambiguous-match flag on identify
Files:
- `config/recognition.py`
- `libs/recognition/services/identify_service.py`
- `libs/pipeline/services/check_pipeline_service.py`
- `apps/recognition_api/presenters/identify_response_presenter.py`
- `apps/recognition_api/schemas/recognition/identify_response_schema.py`

LLD-EPIC-API-02-recognition-api-v0.2.md

### R112 - US-API02-019 Identify every face of one photo
Files:
- `libs/ml_runtime/services/face_cropper_service.py`
- `libs/pipeline/services/multi_face_identify_service.py`
- `apps/recognition_api/routers/recognition/identify_multi_router.py`
- `apps/recognition_api/schemas/recognition/identify_multi_request_schema.py`
- `apps/recognition_api/schemas/recognition/identify_multi_response_schema.py`
- `apps/recognition_api/dependencies/pipeline_dependency.py`
- `apps/recognition_api/runtime/pipeline_wiring.py`
- `apps/recognition_api/documentation/openapi_enrichment.py`
- `config/recognition.py`

LLD-EPIC-API-02-recognition-api-v0.2.md
