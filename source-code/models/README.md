# Model files (not committed)

Downloaded 9 December 2026 from the sources the HLD (Annex B) and the POC name. The files stay out of git (`models/*.onnx` is ignored); `models.manifest.json` (committed) lists their SHA-256 and `bash models/fetch-models.sh` downloads and checks them. Since R78 the device API on your PC loads them (mounted read-only at `/app/models`); a listed file that is missing or changed stops the service from starting.

| File | Source | Licence (as the HLD states) | SHA-256 |
|---|---|---|---|
| face_detection_yunet_2023mar.onnx | github.com/opencv/opencv_zoo | MIT | 8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4 |
| glintr100.onnx (AuraFace-v1) | huggingface.co/fal/AuraFace-v1 | Apache-2.0 | a7933ea5330113b01c9b60351d8f4c33003f145d8470ac5f0e52ee2effe25c60 |
| MiniFASNetV2.onnx | github.com/yakhyo/face-anti-spoofing (releases/weights) | Apache-2.0 | b32929adc2d9c34b9486f8c4c7bc97c1b69bc0ea9befefc380e4faae4e463907 |
| MiniFASNetV1SE.onnx | github.com/yakhyo/face-anti-spoofing (releases/weights) | Apache-2.0 | ebab7f90c7833fbccd46d3a555410e78d969db5438e169b6524be444862b3676 |

Licence and training-data confirmation by legal is still open (HLD Annex B.5). Measured so far (R78, one public sample face on a laptop CPU): a template takes about 2.7 s on the first call (model load) and a live-person score about 0.3 s. Accuracy on ABC pictures has not been measured.
