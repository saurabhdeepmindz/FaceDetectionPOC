# PRD R114 / S227 - Nose parallax and a real flash-colour check

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (11 December 2026)**.

## 1. Overview
7 tasks (limit 10). Story US-API03-021, change request CR-FDAPI-0002, gap A7 (completion).

## 2. Goals
Two signals that were missing from the burst check are now built. (1) Nose parallax: a real head is round, so when it moves the nose shifts differently from the eyes and mouth; a held photo or screen moves as one flat sheet. (2) Flash colours: the challenge can already hand the terminal four colours to show; the check now reads the colour of the face in each photo and refuses a face that does not take on the colour shown (a recording or a picture does not react to the light). The colours are now part of the challenge id (it starts with fl.), so nothing extra is stored.

## 3. Out of scope
Tuning on ABC pictures; console screens.
