# STANDBY DEP-04: TEN and API hand-overs

## Trigger

Modules TEN and API are both state Built (all stories built, release gate Go). Written now, before it is needed; no release or sprint number until `/prd` makes it.

## Scope

- Why: keys, policy, employees and logs that the device API reads and writes.
- Hand-over contracts: C-API05-07, C-API05-08, C-API07-02, C-TEN02-04, C-TEN05-05, C-TEN06-05, C-TEN07-04, C-TEN07-05.
- IT journeys: IT-TEN-API: IBW2 TC-API02-015-E05, IBW3 TC-API05-014-E03, W3 TC-TEN04-012-E03, W4 TC-TEN03-011-E03, W10 TC-TEN07-014-E04, W11 TC-TEN06-013-E04.
- Stories touched: the stories whose LLD names these contracts (see `modules/API/rtm/` and the integration matrix in `modules/API/coverage/`).
- Stand-ins to remove: `CheckLogService.write` | EPIC-TEN-07 (contract C-TEN07-05) | not built yet | reuse; stand-in is a fake in the pipeline tests | 002 (EPIC-API-04); `PolicyService` / `policy_port` (C-TEN06-05) | EPIC-TEN-06 | not built yet | reuse through `GateLimitsPort`; stand-in returns the standard values | 003 (EPIC-API-04); Reference only (owned elsewhere, called here): C-TEN06-05 `policy_port.read` (EPIC-TEN-06), C-TEN07-05 `check_log_service.write` (EPIC-TEN-07), C-API05-01 reply envelope (EPIC-API-05); stand-ins as in (EPIC-API-04)
- Security: the S cases of both modules that cross this hand-over (abuse cases of S23); open-defect gate for both modules (no open S1 or S2).

## Work

1. Task 0: baseline run of both modules (suites green before any change).
2. Write the IT journeys first (tests first), with screenshots for screen steps, then switch the stand-ins off one by one.
3. Run the S security cases that cross the hand-over and the OWASP probes of the touched routes (S24).
4. Update the RTM (`maintain-rtm --require-security`) and the integration matrix; release gate.

## Exit

Every IT journey passes with the real module on both sides; no stand-in of this hand-over is left; no open S1 or S2 defect in either module.

## Status

standby (not triggered)
