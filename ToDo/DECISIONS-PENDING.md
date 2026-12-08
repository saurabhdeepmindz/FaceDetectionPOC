# Decisions pending at the owner's end

Updated 7 December 2026. Each row says what is needed, why it matters, what I do meanwhile, and what it blocks. Answer in one line each; I record the answer in HLD Appendix E (WV rows) and the change list.

**Answered 8 December 2026:** A1 (no bundling), B1 to B3, C1, C2, D1, D2, E3, E4 are decided (see CD-16 to CD-22 in DECISIONS-TAKEN.md). E1 and E2 are still waiting for an explicit yes to the action itself.

## A. Planning decisions (new today, they change the plan)
| # | Decision | Why it matters | My default until you answer |
|---|---|---|---|
| A1 | **Bundle small cards into fewer tasks?** Today one card (usually one class) is one task, 10 tasks a sprint. The admin application has 1217 cards to build: 163 sprints, 82 releases; with the API epics about 124 releases. Bundling three cards to a task would bring the admin application to about 28 releases. | Largest effect on calendar time and cost. The estimate you give a customer depends on it. | Keep one card a task (the written rule). R28 is cut that way. |
| A2 | **Admin releases take R28 onward; the device API releases move after them.** The API roadmap had R28 to R55 for API-03 to API-09. | Release numbers and the order the customer sees. The first admin flow that works end to end (sign in) is R32; creating a tenant R37; API keys R40; employee list and photos R47. | Admin first, as in the master to-do. |
| A3 | **Order of the four admin flows** (sign in, create tenant and invite, API keys, employees and photos), then the other epics: TEN-04, TEN-06, PLT-01 rest, LGN-01 rest, TEN-02, TEN-09, TEN-01, TEN-07, TEN-08, PLT-02, PLT-03, PLT-04, TEN-10. | Which screens the customer can try first. | As listed. |

## B. Product and money decisions
| # | Decision | Blocks |
|---|---|---|
| B1 | **Which calls count against the monthly allowance** (verify, identify, both; enrol free or not). The counter is built and proven on PostgreSQL but is off (Q-014). | Usage and billing figures (TEN-08, PLT-03), allowance alert job. |
| B2 | **CD-06: enrol limits versus the standard gate limits.** Does enrolment have its own, looser limits (more photos, larger frames) than the check calls? | Rate-limit settings, enrol route limits. |
| B3 | **Rate limit and key limits** (today 600 a minute a key; failed-key block 20 in 5 minutes). Confirm or change. | Settings, EPIC-PLT-05 parameters. |

## C. ABC (customer) items
| # | Item | Blocks |
|---|---|---|
| C1 | **Real photos from ABC** for the quality set, FAR/FRR and APCER/BPCER. | Real accuracy figures; the R27 conditions stay open without them. |
| C2 | OI-002 terminal make and model; Q-002 and Q-008 photos per check; Q-009 webhook; Q-017 gate fallback. | API-05 (terminal link), API-04 (gate), speed targets. |
| C3 | ABC open issues in the open-points papers. | Customer sign-off. |

## D. Front-end application (new work area, item 8 of the master to-do)
| # | Item | Blocks |
|---|---|---|
| D1 | The **first customer scenario** to design for (guard at the gate, employee self-service, enrolment desk, visitor check-in, kiosk). | The FRD cannot start without it. |
| D2 | The **list of cameras** to support (device camera, USB, network/RTSP, which makes). | Camera integration design and tests. |

## E. Project housekeeping
| # | Item |
|---|---|
| E1 | `git init` for the project (there is no version control yet). I will not run it without your yes. |
| E2 | Confirm deleting `D:\tmp_findings.txt` and the temp files at `D:\` (tmp-start.bat, tmp_*.png, tmp_rv.log). |
| E3 | ESLint versus the lint script; incident-plan walk-through; threat-note review (the 3 expected test failures); LLD v0.2 review. |
| E4 | **Production secrets:** who holds `AUDIT_HMAC_KEY`, `DATABASE_URL`, `REDIS_URL` and the database passwords in the customer's environment (production now refuses to start without them). |

## F. Closed by this session's work (no answer needed)
- Stand-ins refused in production: built (`PIPELINE_STAND_INS`, start-up profile).
- Docker image and compose, real-database mode for the demo: built.
