# Local picture check, 10 December 2026

A first look at how the real models behave on real faces, using four pictures of the owner (kept outside the project, not copied into it, never published). Only counts and averages are recorded here. This is **not** the tuning on ABC's pictures (A5): one person cannot give false-accept or false-reject rates.

| Question | Result |
|---|---|
| Pictures that passed the enrolment quality gate | 2 of 4. One was refused because the face was too small in a large picture (`ROAMING_TOO_FAR`), one as too blurred (`TOO_BLURRY`): the gate refuses what it should |
| Head angles of the two accepted pictures (3D fit) | yaw 0.7 and 1.1 degrees, roll 1.3 and -2.5, pitch 13.8 and 6.5: plausible for faces looking at the camera |
| Same person, two pictures: similarity | 0.773 (match limit 0.42; duplicate limit 0.52). A second enrolment of the same person under another ID would be refused as a duplicate |
| Single-photo live-person score of the two real pictures | 0.80 and 1.00 (pass mark 0.58): both live |
| The same picture shown three times as a burst (a photo held still) | refused `STATIC_REPLAY_DETECTED` for both, as it should |
| The pictures darkened to 35 per cent | still live (0.86 and 0.99): the low-light relief did not have to act; no real dim-room picture was available |
| Pattern strength of natural pictures (new rule 7) | 4.5 to 10.1 (15 when blurred); synthetic screen grids 29 to 510; limit set at 30 |
| Two pictures placed side by side (group photo) | both faces found; the clearer one passed the gate; the other was refused as too blurred |
| Real attack material (printed photo, phone screen, mask) | **none available**: APCER cannot be stated |
| Impostor pairs | **none** (one person only): FAR and the match limit cannot be checked |

## What this means
The real models, the gate, the 3D head pose, the duplicate limit and the static-replay rule behave sensibly on real faces. Nothing here proves the numbers for ABC's people, cameras and lighting. To tune (A5) ABC's pictures are needed: several people with a few pictures each in different light, and attack material (printed photos, phone screens). With them: `python -m scripts.benchmark_pictures --pictures <folder> --out scores.csv`, then `scripts/evaluate.py`, then read the Accuracy page.
