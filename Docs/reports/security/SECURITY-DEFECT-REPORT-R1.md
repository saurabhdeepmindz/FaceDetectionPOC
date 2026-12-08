# Security defect report up to R1 - FaceDetectAPI

Written by `security_report.py` from `DEFECT-REGISTER.csv`. Do not edit by hand. Every security-related defect is listed, whichever test, tool or person found it. **OWASP** means the weakness is one of the OWASP Top 10 classes (2021 codes are the spine, the 2025 name is in brackets); **Other** is a security matter outside the Top 10.

## Summary

| Item | Count |
|---|---|
| Security-related defects | 3 (of 4 in the register) |
| OWASP | 2 |
| Other | 1 |
| Open | 2 |

### By OWASP class

| OWASP class | Defects |
|---|---|
| A01:2021 Broken Access Control | 2 |

### Found per release

| Release | OWASP | Other |
|---|---|---|
| R1 | 2 | 1 |

## The defects

| Defect | Title | Severity | Status | OWASP or Other | OWASP class | Weakness | Root cause | Why it was missed (RCA) | Prevention recommendation | Artifacts to update | Sprint and tasks | Prevention status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DEF-SEC-001 | Row-level security on admin_users hides platform users (null tenant) from the sign-in lookup unless sign-in runs as the platform role; role fdapi_platform must exist before migration 0004 (owner decision for EPIC-LGN-01) [S15: SQL proven on PostgreSQL 16 by 8 tests; open until `alembic upgrade head` runs on PostgreSQL, after migration 0002 is built] | S3 | Open | OWASP | A01:2021 Broken Access Control | RLS hides platform users from sign-in | Design | Not covered by any check: Unit and SQLite tests cannot show row-level security against a real role | Add a sign-in lookup test on PostgreSQL 16 with the platform role; decide the role in EPIC-LGN-01 LLD | LLD EPIC-LGN-01 (sign-in lookup); LLD-CHANGE-LIST-R1-S01 | R8 S15 (Task 3: PostgreSQL 16 run) | Proposed |
| DEF-SEC-003 | Pipeline gates sbom and locked-install need cyclonedx-py, npm and uv on the build host; backend/uv.lock is not yet created | S4 | Fixed | Other | - | Supply-chain gates cannot run | Build or configuration | Release gate: Build host lacks sbom and install tools | Add cyclonedx-py, npm and uv to the build host; create uv.lock | Build checklist; pyproject.toml | R8 S15 (Task 4: build tools and lock files) | Built |
| DEF-SEC-004 | RLS policy compared uuid with text, so tenant rows were never matched | S2 | Verified | OWASP | A01:2021 Broken Access Control | Tenant isolation policy type mismatch | Code | Security test: Found by the S01 security gate; fixed in the same sprint | Keep the cast tenant_id::text in rls_helper and test the generated SQL | migrations/rls_helper.py test | R1 (built in the combined build; tests in `rls_helper` sprint) | Built |
