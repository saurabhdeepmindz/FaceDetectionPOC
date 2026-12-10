# PRD R110 / S219 - Genuine and attack benchmark: the trial runner

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (10 December 2026)**.

## 1. Overview
4 tasks (limit 10). Story US-TEN10-015, change request CR-FDAPI-0002, gap A9.

## 2. Goals
`scripts/benchmark_pictures.py` runs the real models over a folder of test pictures and writes the two-column scores file that the evaluation command already stores, so the Accuracy page and its CSV export can show FAR, FRR, APCER and BPCER for ABC's pictures the day they arrive. Tried on four real pictures of the owner (two passed the gate).

## 3. Out of scope
Anything that needs ABC's pictures or a real server; console screens.
