# Tasks R112 / S223

Version 0.1 - cut 10 December 2026. Status: **Done (10 December 2026)**. Cut by the owner's instruction to build the P2 and P3 gaps while away, on the recommendations accepted by default.

- [x] Task 1: Tests first: faces checked biggest first, per-face command, refused face as an entry, non-match, face limit, tiny boxes, no face, bad picture and failing model, a failing store, the cropper, the route (off by default, guard, bad bodies) (P1)  [US-API02-019]
  - Completed: 10 December 2026 - built

- [x] Task 2: `FaceCropperService` cuts each face with a margin and returns a JPEG and the box as shares of the photo (P1)  [US-API02-019]
  - Completed: 10 December 2026 - built

- [x] Task 3: `MultiFaceIdentifyService` calls the normal identify pipeline for each face (no head-turn challenge: `allow_challenge` false); `real_parts` also returns the detector (P1)  [US-API02-019]
  - Completed: 10 December 2026 - built

- [x] Task 4: Route, request and reply schemas, pipeline dependency, wiring, OpenAPI entry; settings `multi_face_enabled` (false), `multi_face_max` 8, `multi_face_margin` 0.3 (P1)  [US-API02-019]
  - Completed: 10 December 2026 - built

- [x] Task 5: Tried with the real models on a picture made of two real photos side by side: both faces found; the clearer one passed the gate, the other was refused as too blurred (as it should) (P1)  [US-API02-019]
  - Completed: 10 December 2026 - built

- [x] Task 6: Integration guide row and OpenAPI files regenerated (P1)  [US-API02-019]
  - Completed: 10 December 2026 - built
