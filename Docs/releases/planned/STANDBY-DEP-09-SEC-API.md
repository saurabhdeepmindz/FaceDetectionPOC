# STANDBY DEP-09: SEC and API hand-overs

## Trigger

Modules SEC and API are both state Built (all stories built, release gate Go). Written now, before it is needed; no release or sprint number until `/prd` makes it.

## Scope

- Why: platform classes (key check, rate limit, image check, model integrity) used by the device API.
- Hand-over contracts: classes of EPIC-SEC-01 (the Reuse rows of table 7a in each LLD).
- IT journeys: S23 security cases of both modules and the route sweep (TC-SEC01-028-S03).
- Stories touched: the stories whose LLD names these contracts (see `modules/API/rtm/` and the integration matrix in `modules/API/coverage/`).
- Stand-ins to remove: none named in the LLDs; check the stand-in list of each epic before the sprint.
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
