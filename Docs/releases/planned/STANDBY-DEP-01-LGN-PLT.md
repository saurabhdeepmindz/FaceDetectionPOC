# STANDBY DEP-01: LGN and PLT hand-overs

## Trigger

Modules LGN and PLT are both state Built (all stories built, release gate Go). Written now, before it is needed; no release or sprint number until `/prd` makes it.

## Scope

- Why: platform users sign in; PLT-04 invitations and unlock use LGN-01 links.
- Hand-over contracts: C-LGN01-06.
- IT journeys: IT-LGN-PLT: W13 TC-LGN01-022-E03, W14 TC-PLT02-011-E04.
- Stories touched: the stories whose LLD names these contracts (see `modules/PLT/rtm/` and the integration matrix in `modules/PLT/coverage/`).
- Stand-ins to remove: Reference-only items: the device-side reply TENANT_SUSPENDED (Annex D.5) is owned by EPIC-API-05 (no C- id yet); the stand-in is `FakeKeyCheck`. The Limits row action opens a screen owned by EPIC-PLT- (EPIC-PLT-01)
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
