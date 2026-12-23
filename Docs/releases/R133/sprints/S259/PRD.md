# PRD R133 / S259 - Console fields, preset, replay, documents and gate

Version 0.1 - cut 23 December 2026. Customer: ABC (placeholder). Status: **Planned**. Change request: CR-FDAPI-0003.

## 1. Overview
The Match Strictness and Policy page shows the five new limits, asks for approval like the four older values, and has a one-click preset. The customer's photos are replayed through the real pipeline with the proposed values as acceptance evidence. All documents are brought up to date and the release is closed with the regression gate.

## 2. Goals
- The page lists nine values with ranges, waiting changes and errors; saving asks for each changed value with one reason.
- Button "Fill in the values for photos from phones" fills the form (nothing is sent until the Administrator asks); values are in `policy.constants.ts`.
- The platform parameter pages know the five new keys (names, direct set, approvals, history).
- Replay of the 171 + 59 photos with the phone preset (real gate, live check and matcher): at least 80 percent of the 171 refused enrolments pass, every probe that passes and has its person enrolled is found, no wrong-person match, and the standard values reproduce the customer's run exactly. (Measured: 141 of 171, 46 found, 0 wrong, standard values reproduce 3 and 56.)
- FRD addendum v0.13, HLD v0.16, workflows, epics, stories, test cases, LLD changes, RTM, OpenAPI, runbook, customer testing pack, customer release note, release note, pipeline status, master index and review site are updated.
- Full regression passes; branch is pushed; merge after review.

## 3. User stories
US-TEN06-020, US-TEN06-021, US-PLT05-030 (console side), US-SEC01-030 (customer release note and testing pack).

## 4. Out of scope
Applying the values to the customer's tenant (after their stranger and fake-photo test); push to production; changes to the burst-liveness rules.

## 5. Dependencies
S258 done.
