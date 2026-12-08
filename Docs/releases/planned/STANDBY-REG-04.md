# STANDBY REG-04: regression release after module API

## Trigger

Module API becomes Completion-tested (it is number 5 in the Suggested build order).

## Scope

- The whole suites of the earlier modules (SEC, LGN, PLT, TEN): unit, API, access, security (S), journeys, WF and IT journeys. No new feature.
- The S security tests and the OWASP suite (S24) of those modules; static analysis and dependency audit; UX suite of all screens built so far.
- Open-defect gate: a control that regresses is a defect of S1 or S2; the first run fixes the baseline.

## Work

1. Run all suites of the earlier modules against the build that holds the new module. 2. Triage failures. 3. Update the RTM and the checklist.

## Exit

All earlier suites pass; a failure blocks the client UAT of module API.

## Status

standby (not triggered)
