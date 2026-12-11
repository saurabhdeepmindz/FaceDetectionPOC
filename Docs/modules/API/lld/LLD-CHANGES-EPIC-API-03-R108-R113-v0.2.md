# LLD change list EPIC-API-03 v0.2 (10 December 2026)

Change request CR-FDAPI-0002. The code headers name `@lld-file` of the epic's v0.2 document; this file is its change list.

### R109 - US-API03-020 Richer burst signals: border movement and screen pattern
Files:
- `libs/ml_runtime/ports/burst_signals_port.py`
- `libs/ml_runtime/services/opencv_burst_signals_service.py`
- `libs/liveness/policies/burst_decision_policy.py`
- `config/liveness.py`

LLD-EPIC-API-03-live-person-check-v0.2.md

### R114 - US-API03-021 Nose parallax and a real flash-colour check
Files:
- `libs/ml_runtime/services/face_parallax_service.py (new)`
- `libs/ml_runtime/services/opencv_burst_signals_service.py`
- `libs/liveness/policies/burst_decision_policy.py`
- `libs/liveness/services/burst_liveness_service.py`
- `libs/liveness/services/challenge_service.py`
- `config/liveness.py`
- `libs/pipeline/services/capture_stage_service.py, live_person_stage_service.py, check_pipeline_service.py`
- `apps/recognition_api/runtime/pipeline_wiring.py`

Two signals that were missing from the burst check are now built. (1) Nose parallax: a real head is round, so when it moves the nose shifts differently from the eyes and mouth; a held photo or screen moves as one flat sheet. (2) Flash colours: the challenge can already hand the terminal four colours to show; the check now reads the colour of the face in each photo and refuses a face that does not take on the colour shown (a recording or a picture does not react to the light). The colours are now part of the challenge id (it starts with fl-), so nothing extra is stored.
