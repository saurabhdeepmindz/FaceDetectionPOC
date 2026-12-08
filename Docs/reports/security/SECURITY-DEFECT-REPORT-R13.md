# Security defect report up to R13 - FaceDetectAPI

Written from `DEFECT-REGISTER.csv` by a generator kept with the sprint papers of S26. Do not edit by hand. Every security-related defect is listed, whichever test, tool or person found it. **OWASP** means the weakness is one of the OWASP Top 10 classes (2021 codes are the spine, the 2025 name is in brackets); **Other** is a security matter outside the Top 10.

## Summary

| Item | Count |
|---|---|
| Security-related defects | 5 (of 6 in the register) |
| OWASP | 4 |
| Other | 1 |
| Open | 0 |

### By OWASP class

| OWASP class | Defects |
|---|---|
| A01:2021 Broken Access Control | 3 |
| A03:2021 Injection | 1 |

### Found per release

| Release | OWASP | Other |
|---|---|---|
| R1 | 3 | 1 |
| R2 | 0 | 0 |
| R3 | 0 | 0 |
| R4 | 0 | 0 |
| R5 | 0 | 0 |
| R6 | 0 | 0 |
| R7 | 0 | 0 |
| R8 | 0 | 0 |
| R9 | 0 | 0 |
| R10 | 0 | 0 |
| R11 | 0 | 0 |
| R12 | 1 | 0 |
| R13 | 0 | 0 |

## The defects

| Defect | Title | Severity | Status | OWASP or Other | OWASP class | Weakness | Root cause | Why it was missed (RCA) | Prevention recommendation | Artifacts to update | Sprint and tasks | Prevention status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DEF-SEC-001 | Row-level security on admin_users hides platform users (null tenant) from the sign-in lookup unless sign-in runs as the platform role; role fdapi_platform must exist before migration 0004 (owner decision for EPIC-LGN-01) Run on PostgreSQL 16 (7 Dec 2026): migrations 0000 to 0004 up, down and up; 8 RLS and audit-guard tests pass; the platform role sees the platform user and the app role sees none without a tenant (releases/R13/test-results/postgres/). | S3 | Fixed | OWASP | A01:2021 Broken Access Control | RLS hides platform users from sign-in | Design | Not covered by any check: Unit and SQLite tests cannot show row-level security against a real role | Add a sign-in lookup test on PostgreSQL 16 with the platform role; decide the role in EPIC-LGN-01 LLD | LLD EPIC-LGN-01 (sign-in lookup); LLD-CHANGE-LIST-R1-S01 | R13 gate (full chain run on PostgreSQL 16; the 8 tests were written in R8 S15 Task 3); script source-code/scripts/db/run_pg_gate.sh | Built |
| DEF-SEC-003 | Pipeline gates sbom and locked-install need cyclonedx-py, npm and uv on the build host; backend/uv.lock is not yet created | S4 | Fixed | Other | - | Supply-chain gates cannot run | Build or configuration | Release gate: Build host lacks sbom and install tools | Add cyclonedx-py, npm and uv to the build host; create uv.lock | Build checklist; pyproject.toml | R8 S15 (Task 4: build tools and lock files) | Built |
| DEF-SEC-004 | RLS policy compared uuid with text, so tenant rows were never matched | S2 | Verified | OWASP | A01:2021 Broken Access Control | Tenant isolation policy type mismatch | Code | Security test: Found by the S01 security gate; fixed in the same sprint | Keep the cast tenant_id::text in rls_helper and test the generated SQL | migrations/rls_helper.py test | R1 (built in the combined build; tests in `rls_helper` sprint) | Built |
| DEF-SEC-005 | Static rules gate fails on four tool scripts: scripts/fetch_models.py, gate_dependency_audit.py, gate_locked_install.py and gate_sbom.py start a process with a command that is not a list of literal strings (found by the S17 closing check) - FIXED 7 Dec 2026 (R14): the rule accepts a literal program with literal arguments; the four scripts were rewritten to that form | S3 | Fixed | OWASP | A03:2021 Injection | Gate scripts fail their own gate | Code | Security test: Gate run over backend/ including scripts/; the rule is stricter than the scripts that were written to run on Windows | Give the rule a safe form for a literal program name plus data arguments (for example shutil.which of a literal name, and a -- before a URL), and write the four scripts in that form; run the gate over scripts/ in the pipeline test | gate_static_rules.py; scripts/gate_*.py; fetch_models.py | R14 start (owner go-ahead 7 Dec 2026): gate_static_rules.py _fixed_args; scripts/test_gate_static_rules.py (3 tests); Jenkinsfile already runs the gate over backend/ including scripts/ | Built |
| DEF-SEC-006 | Migration 0004 switches row-level security on for a table named idempotency_records, but the table made by 0002 and used by the model is idempotency_keys; on PostgreSQL the step would fail (found while building 0002 in S23) | S2 | Fixed | OWASP | A01:2021 Broken Access Control | Tenant isolation step names a table that does not exist | Code | Migration test: The RLS migration test runs on SQLite, which skips RLS, and 0004 was written before the table name was fixed; found while building 0002 in S23 and fixed at the R12 release gate (one name, with a test) | Change the name in migrations/versions/0004_row_level_security.py and add a test that every name in TENANT_TABLES is a table of a model or of a migration; run the whole chain on PostgreSQL 16 with DEF-SEC-001/002 | migrations/versions/0004_row_level_security.py; tests/migrations | R12 release gate (S24 Task 10): name changed in 0004; test_every_table_named_for_row_level_security_is_made_by_an_earlier_migration | Built |

## Reading the report

- Tenant isolation (A01) is the class that recurs: DEF-SEC-001 (fixed at the R13 gate by the PostgreSQL 16 run), DEF-SEC-004 (fixed in the sprint that found it) and DEF-SEC-006 (found while building a migration, fixed at the R12 gate). The common point is that row-level security cannot be shown on SQLite; the PostgreSQL run (PA-01, script `source-code/scripts/db/run_pg_gate.sh`) is the control that closes it and now belongs in every release gate.
- DEF-SEC-005 is the gate scripts failing their own rule (A03): the fix needs your go-ahead because it changes the static-rules gate.
- No S1 or S2 defect is open.
