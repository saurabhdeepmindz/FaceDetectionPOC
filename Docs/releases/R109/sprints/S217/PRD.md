# PRD R109 / S217 - Richer burst signals: border movement and screen pattern

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (10 December 2026)**.

## 1. Overview
5 tasks (limit 10). Story US-API03-020, change request CR-FDAPI-0002, gap A7.

## 2. Goals
Two new signals join the burst check. The ring ratio compares the movement inside the face area with the band just outside it: a held photo or phone moves with its border, a real head moves against a still background. The pattern strength measures a repeating pattern in the face area (the pixel grid of a screen photographed again). New rules 6 and 7 use them, only on a burst whose score is not clearly real, and reuse the existing reason codes.

## 3. Out of scope
Anything that needs ABC's pictures or a real server; console screens.
