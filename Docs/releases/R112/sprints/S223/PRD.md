# PRD R112 / S223 - Identify every face of one photo

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (10 December 2026)**.

## 1. Overview
6 tasks (limit 10). Story US-API02-019, change request CR-FDAPI-0002, gap A11.

## 2. Goals
`POST /v1/faces/identify-multi` takes one photo and a group, cuts out every usable face and puts each through the normal single identify check (live person, gate, search), so a doorway or group photo gives one answer per face. A refused face is an entry with its reason code, not an error. It is off unless the platform owner switches it on (a group photo is a different use of the service), never asks a face for a head turn, shows no candidate list and counts and logs every checked face as one check.

## 3. Out of scope
Anything that needs ABC's pictures or a real server; console screens.
