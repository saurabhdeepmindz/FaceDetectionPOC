# STANDBY DEP-05: PLT and API hand-overs

## Trigger

Modules PLT and API are both state Built (all stories built, release gate Go). Written now, before it is needed; no release or sprint number until `/prd` makes it.

## Scope

- Why: suspension, offboarding and limits take effect on the device API at once.
- Hand-over contracts: tenant status and limits read by every device call (stories US-PLT01-012, US-PLT02-005 to 007).
- IT journeys: IT-PLT-API: W2 TC-PLT01-012-E04, W14 TC-PLT02-011-E04, IBW1 TC-PLT01-013-E04, IBW4 TC-PLT01-012-E05.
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
