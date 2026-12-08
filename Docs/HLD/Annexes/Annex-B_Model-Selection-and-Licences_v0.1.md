# Annex B — Model selection and licence note (FDAPI)

**Version:** v0.1 · **Date:** Fri, 4 Dec 2026 · **Status:** Draft; licences must be confirmed by legal review before contract

**Purpose.** FDAPI must be sold as a hosted service and as an on-premise package, so every model that ships must allow **commercial use and redistribution**. This annex records the models in the POC, the models seen in the other sources, and the rule for choosing between them.

> The licence statements below are Deepmindz's reading of the published terms and from the POC's own manifest. They are **not legal advice**. Item B.5 lists what must be confirmed.

## B.1 Models in the POC

| Role | Model | Licence (as stated by the POC) | Size and form | Note |
|---|---|---|---|---|
| Face detector and 5-point landmarks | OpenCV YuNet `face_detection_yunet_2023mar.onnx` | MIT | small ONNX | CPU friendly |
| Recogniser | AuraFace-v1 (`glintr100.onnx`), ResNet-100, 512-D | Apache-2.0 | about 250 MB | Published as commercially usable; training data is stated by its authors |
| Live-person | MiniFASNetV2 (2.7x crop) + MiniFASNetV1SE (4.0x crop) | Apache-2.0 | about 2 MB each | Training data of the public weights must be confirmed |
| Burst analysis | Optical flow, glare, screen-pattern checks (OpenCV, our code) | ours | none | No model needed |

## B.2 Models seen in the other sources

| Source | Model | Why not as the default |
|---|---|---|
| Book ch. 28 | OpenCV Haar cascade, MTCNN | Older, less accurate on angled and small faces; YuNet is better and lighter |
| Book ch. 29 | VGGFace (ResNet-50, Keras) | Needs TensorFlow; weights trained on a research dataset; lower accuracy than current models |
| Book ch. 30 | FaceNet (Keras, 128-D) + SVM | Needs TensorFlow; SVM fits a fixed list of people and must be retrained for every new employee, so it cannot serve open enrolment |
| Smartin | deepface wrapper, `keras-facenet`, InsightFace | TensorFlow 2.16 stack is heavy (about 40 s to load); InsightFace pre-trained models carry a non-commercial licence; **do not ship them** |

## B.3 Selection rule

A model may ship only if **all** are true:

1. The licence allows commercial use and redistribution inside a customer's own package.
2. It runs through ONNX Runtime on **CPU** at the speeds in FR-043 (GPU optional).
3. It is swappable behind a port (structure rule B18); a new model never changes a caller.
4. Its accuracy has been measured on the **customer's** pictures (Annex E), not only on public figures.
5. It can be fetched at build time and baked into the container (no download at run time, so on-premise starts offline).

## B.4 Template versioning

Every stored template carries `embed_model_version` (the POC already does). A model change creates a **new version** of the template, never an in-place edit. The service can hold two versions during a migration, a worker re-embeds from the stored consented source photo only where the customer allows keeping photos, and otherwise asks employees to re-enrol. This must be decided with the customer (privacy position, Annex G) because "templates only" means the photo is gone.

## B.5 To confirm before contract

| # | Item | Owner |
|---|---|---|
| 1 | Written licence terms of AuraFace-v1 weights and of the data they were trained on | Deepmindz legal |
| 2 | Licence and training data of the MiniFASNet weights (the public weights) | Deepmindz legal |
| 3 | Whether a commercial live-person model or SDK is preferred for the customer's required attack level | Customer and Deepmindz |
| 4 | That no model with a non-commercial licence is present anywhere in the delivery package | Delivery lead |
| 5 | A software bill of materials for the container (models and Python packages) | Delivery lead |

## B.6 Recommendation

Keep the POC set (YuNet, AuraFace-v1, MiniFASNet pair) as the **default** because it passes rules 1, 2 and 5 and has measured CPU speed. Keep the port open so that a stronger commercial recogniser or live-person model can replace one stage if Annex E shows a miss on the customer's data.
