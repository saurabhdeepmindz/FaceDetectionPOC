# S42 summary (R21, EPIC-API-01: the template maker)

Written for: the project team and the owner.

**Built (5 of 5 tasks):** the AuraFace embedder over ONNX Runtime (CPU) with its model-file checksum check and fail-closed behaviour; the live-person and policy stand-ins were already built in S41.

**Results:** back end 2119 passed, 4 xfailed, 0 failed (+10 this sprint). All gates pass; PostgreSQL 16 run 8 passed; dependency audit pass.

**Not run, honestly:** the real AuraFace model file is not in this repository (models are fetched and checked against `models.manifest.json`), so the embedder is tested with a stand-in session. A real run on sample faces, and the first accuracy measurement, need the model file: owner/lead item.
