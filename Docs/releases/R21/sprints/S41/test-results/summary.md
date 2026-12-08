# S41 summary (R21, EPIC-API-04 route and EPIC-API-01 stand-ins)

Written for: the project team and the owner.

**Built (8 of 8 tasks):** the guidance route `POST /v1/faces/inspect-frame`, the refusal-code enum, the OpenCV decoder, the stand-ins for the decoder, embedder, presence gate, live person and tenant policy, and the enrolment settings.

**Results:** back end 2109 passed, 4 xfailed, 0 failed (+21). All gates pass.

**Not run, honestly:** OpenCV is not installed in this environment, so the decoder is tested with a stand-in OpenCV only; adding `opencv-python-headless` to the dependencies needs the dependency audit and the lead's approval (owner item).

**Note:** the stand-ins mark themselves (`stand_in` in the figures or signals); the switch `PIPELINE_STAND_INS` and the production-profile refusal to start with it on are a later card (nothing binds the stand-ins yet).
