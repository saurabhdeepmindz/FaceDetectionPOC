# STANDBY MCT-API: module completion testing, Device and integration interface

## Trigger

Every story of module API (EPIC-API-01, EPIC-API-02, EPIC-API-03, EPIC-API-04, EPIC-API-05, EPIC-API-06, EPIC-API-07, EPIC-API-08, EPIC-API-09) is built and its last release gate is Go. State becomes Built.

## Scope

- Functional re-run of all 128 stories from the RTM (`modules/API/rtm/`), proposed cases of S20 and S21 turned into automated tests.
- Workflow journeys of the module: IBW2 TC-API02-015-E05, IBW3 TC-API05-014-E03, W12 TC-API05-014-E02, W5 TC-API01-013-E03, W6 TC-API02-015-E03, W7 TC-API02-015-E04, W8 TC-API04-007-E06, W9 TC-API07-011-E02.
- Integration journeys with the modules that already exist (rows of the checklist where API is on one side).
- Access pack: role and tenant tests of the module (abuse cases of S23).
- Security: every S test of the module, the route sweep and the OWASP probes (S24), static analysis, dependency audit, secrets scan.
- UX suite: all screens of the module against the high-fidelity pages (`check-hf-fidelity`); no failing screen, no accepted difference without a recorded decision.
- RTM check with `--require-security` and the workflow coverage check (S25); Coming soon register of the module: no open line of its own.
- Defect gate: no open S1 or S2 defect of the module; every open S3 has a release and sprint; no S3 raised by a security or workflow test.
- Staging performance smoke of the heaviest scenarios of the module, when staging exists (indicative while staging is smaller than production).

## Work

1. Task 0: baseline. 2. Run the suites above. 3. Fix or plan every failure (defect sprint if S1 or S2). 4. Update the RTM and the checklist.

## Exit

All suites pass, the defect gate holds, state becomes Completion-tested.

## Status

standby (not triggered)
