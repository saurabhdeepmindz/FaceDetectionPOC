# STANDBY DEP-03: PLT and TEN hand-overs

## Trigger

Modules PLT and TEN are both state Built (all stories built, release gate Go). Written now, before it is needed; no release or sprint number until `/prd` makes it.

## Scope

- Why: tenant exists, limits and suspension; usage router shared with TEN-08.
- Hand-over contracts: C-PLT03-01, C-TEN08-01.
- IT journeys: IT-PLT-TEN: IBW1 TC-PLT01-013-E04, IBW4 TC-PLT01-012-E05, W2 TC-PLT01-012-E04.
- Stories touched: the stories whose LLD names these contracts (see `modules/TEN/rtm/` and the integration matrix in `modules/TEN/coverage/`).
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
