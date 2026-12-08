# Sub-tasks US-SEC01-025 Configuration and delivery: threat notes for the risky flows - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-025 Configuration and delivery: threat notes for the risky flows (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 1 (025-BE-01) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want a short threat note for sign-in, API key, tenant switch, deletion and terminal-link flows so that abuse cases and their controls are written down with the design.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-025-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-025-01 | AC-SEC-PLT-22 (security) | {blue}Given the sign-in, API key, tenant switch, deletion and terminal-link flows, when the design is reviewed, then a short threat note exists with the abuse cases and the controls that answer them.{/blue} | TC-SEC01-025-S01 | `TC-SEC01-025-S01`: `docs/modules/SEC/THREAT-NOTES-v0.1.md` (ST-SEC01-025-BE-01): `review` | ST-SEC01-025-BE-01 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-025-BE-01 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-025-BE-01: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-025-BE-01 | TC-SEC01-025-S01 (all cases of the story, as placeholders) | `docs/modules/SEC/THREAT-NOTES-v0.1.md` |
| 2 | ST-SEC01-025-BE-01 | TC-SEC01-025-S01 | ThreatNoteDocument |

## 5. The sub-tasks

### ST-SEC01-025-BE-01 - ThreatNoteDocument

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `docs/modules/SEC/THREAT-NOTES-v0.1.md` - New |
| Classes and methods | **ThreatNoteDocument**: `review(flow)` the note per risky flow; first text is Appendix A of this LLD |
| What to do | 1. Write `docs/modules/SEC/THREAT-NOTES-v0.1.md`. The first text is the LLD appendix named in the row above; record the review or walk-through (date and attendees) in the file. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-SEC01-025-S01` (AC-SEC-PLT-22) in `docs/modules/SEC/THREAT-NOTES-v0.1.md` (card ST-SEC01-025-BE-01)<br>This is the test-pack card of the story: it closes the story's tests. Cases: TC-SEC01-025-S01. They run through the suite this card builds; it is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| OWASP | {blue}A04 · AC-SEC-PLT-22 · Threat note for the risky flows kept with the LLD (Appendix A) (ThreatNoteDocument.review){/blue} |
| Done when | the security test `S01` of `AC-SEC-PLT-22` passes, and `@owasp A04 AC-SEC-PLT-22` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-025-BE-01 | AC-SEC01-025-01 | TC-SEC01-025-S01 | `docs/modules/SEC/THREAT-NOTES-v0.1.md` | EPIC-SEC-01 LLD 6.4 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | LLD point 27: `docs/modules/SEC/` is a new folder under `docs` | {blue}Accept (rule G1), it holds the three security documents and the evidence files{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
