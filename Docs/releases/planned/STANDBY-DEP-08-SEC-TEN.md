# STANDBY DEP-08: SEC and TEN hand-overs

## Trigger

Modules SEC and TEN are both state Built (all stories built, release gate Go). Written now, before it is needed; no release or sprint number until `/prd` makes it.

## Scope

- Why: platform classes used by tenant administration.
- Hand-over contracts: C-SEC01-01.
- IT journeys: S23 security cases of both modules and the route sweep (TC-SEC01-028-S03).
- Stories touched: the stories whose LLD names these contracts (see `modules/TEN/rtm/` and the integration matrix in `modules/TEN/coverage/`).
- Stand-ins to remove: **Called, not owned:** C-TEN05-07 key verification (owned by EPIC-TEN-05, used by slice D through `ApiKeyAuthenticationService`; stand-in until it exists: a fake key store in `tests/`); C-SEC01-01 sta (EPIC-TEN-07)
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
