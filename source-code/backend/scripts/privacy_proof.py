"""
@file     scripts/privacy_proof.py
@module   Privacy
@description
  Writes the privacy proof pack (PRIVACY-PROOF-PACK.md) from the code: what is stored about a person, what is never stored, how data is erased, and which proofs are tests and which are checks at deployment.
  In plain words: the pack the customer's privacy reviewer reads is made from the same table definitions the database uses, so it cannot drift; every claim names the test that proves it.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-API-07
@lld-synced v0.1
@status   built
@story    US-API07-013
@subtask  ST-API07-013-BE-01

Usage: python -m scripts.privacy_proof [output folder]   (default: ../../Docs/privacy from backend/)
"""
import sys
from pathlib import Path

from libs.common import DbBase
from scripts.export_openapi import build_app

# table -> what it holds about a person, in plain words (a table not listed here fails the test of the pack)
KEPT = {
    "employees": "Name, outside employee ID, group and custom details of a person. No photo.",
    "face_templates": "The face as a list of 512 numbers (a template) with the model version. Never a photo. Older versions are kept as history until the person is erased.",
    "deletion_records": "That a person was erased: outside ID, who asked, which door, when. No name, no face data.",
    "upload_job_photos": "A photo of an unfinished bulk upload, sealed (encrypted) with the platform secret and deleted as soon as its row is processed or the tenant is offboarded.",
    "upload_job_rows": "One line of a bulk upload: employee ID, name, group, result.",
    "upload_jobs": "The counts of a bulk upload.",
    "report_jobs": "An asked-for report: type, period, gate, state and, until it expires (7 days), the finished CSV of counts. No photo, no template, no person.",
    "group_gate_limits": "The gate limits one group set for itself: face height, centre offset, head angles. Numbers only; no photo, no template, no person.",
    "check_log": "One line per verify, identify or enrol call: time, key and device, group, outcome, reason code, timings, photo count and, since R127, the matched person's outside ID and the match score. Never a name, photo or template. Erasing the person clears the outside ID from every line (the score stays as a number alone).",
    "report_schedules": "A repeating report request: type, rhythm, number of days and the next run time.",
    "api_keys": "The hash of a device key, never the key itself.",
    "admin_users": "Console accounts: user name, role, password as a hash.",
    "admin_sessions": "Console sessions as hashes.",
    "password_history": "Earlier passwords as hashes, to stop reuse.",
    "mfa_factors": "The second-factor secret, encrypted.",
    "invitation_links": "The hash of an invitation link.",
    "reset_requests": "A password reset request.",
    "audit_log": "Who did what and when; ids only, never a name or face data.",
    "idempotency_keys": "A repeat-protection key and the hash of the request.",
    "tenants": "The customer (tenant): name, short code, status, region.",
    "tenant_limits": "Request limit and monthly allowance.",
    "tenant_features": "Switched-on capabilities.",
    "sites": "Groups (gates, sites).",
    "allowance_warnings": "Which allowance warning was sent.",
}

PROOFS = (
    ("No photo is written to disk on the check path", "`tests/security/test_no_image_on_disk.py` (source scan of every folder a photo passes through; a watch on the temp and working folder during device calls)"),
    ("No table has a column for a photo (one sealed exception, above)", "`tests/security/test_stored_data_shape.py`"),
    ("A face is stored as numbers with its model version, tenant-locked", "`tests/security/test_stored_data_shape.py`, `tests/postgres/test_biometrics_on_postgres.py` (row-level security on the real database)"),
    ("Keys and passwords are stored as hashes; the second-factor secret is encrypted", "`tests/security/test_stored_data_shape.py`, `tests/security/test_credential_storage.py`"),
    ("No described reply names a template, vector, image, password or key hash", "`tests/security/test_reply_has_no_template.py`; the console employee list is checked field by field in `test_employees_router.py`"),
    ("A person can be erased for good, from the device API and the console", "`libs/employees/services/test_employee_erasure_service.py`, `tests/api/test_erase_face_route.py`, `apps/admin_api/routers/employees/test_employee_erase_route.py`, `tests/postgres/test_erasure_on_postgres.py`"),
    ("A held photo of an unfinished bulk upload is deleted after 7 days", "`libs/bulk_upload/services/test_held_photo_purge_service.py`, `tests/postgres/test_held_photo_purge_on_postgres.py`"),
    ("A check keeps the matched person's outside ID and score, never a name; erasing the person clears the outside ID from earlier checks, and the application may update that one column only", "`libs/pipeline/services/test_check_record_rows.py`, `tests/postgres/test_check_log_person_on_postgres.py`"),
    ("Offboarding a tenant deletes its face data and its held photos", "`libs/tenants/services/test_offboarding_erases_faces.py`, `tests/postgres/test_erasure_on_postgres.py`"),
    ("Plain HTTP is refused or redirected; links to the database, cache and outside calls are secure", "`tests/security/test_transport.py`, `config/test_production_profile.py`"),
    ("One tenant never sees another tenant's rows", "`tests/security/test_tenant_boundary*.py`, `tests/postgres/test_rls_on_postgres.py`"),
)

AT_DEPLOYMENT = (
    ("Database storage encrypted at rest", "Switch on at the host (for example encrypted storage on the AWS database service) and keep the setting screen or the infrastructure file as evidence. The code does not encrypt the disk."),
    ("Encrypted backups, and the same keep period as the data", "Host setting; evidence needed. A backup made before an erasure still holds the person until it expires; state the backup period to the customer."),
    ("Transport security version and certificate", "Edge or load balancer setting (TLS 1.2 or higher); evidence: the scan report of the live address."),
    ("Where the data is stored", "India near New Delhi (decision of 9 December 2026); production on AWS Mumbai. The Railway test service is not the India production environment."),
    ("Who may read the production database", "Access list of the host account; evidence needed."),
)

NOT_YET = (
    "A photo of a person whose bulk upload has not finished stays sealed in the database until the job finishes, the tenant is offboarded, or 7 days pass (the setting HELD_PHOTO_DAYS, 1 to 30); after that an hourly job refuses the waiting rows (reason UPLOAD_EXPIRED) and deletes their photos.",
    "Erasing one person does not yet remove that person's line in an unfinished bulk upload.",
    "Logs: the log scan test (`test_log_scan`) keeps photos and secrets out of logs; the retention period of logs is a host setting.",
    "The accuracy of the face model on ABC photos is not measured.",
)


# Tables written with plain SQL, so they have no model in the metadata (columns as of migration 0038).
SQL_ONLY = {"check_log": ["id", "occurred_at", "tenant_id", "key_prefix", "group_id", "call", "outcome", "reason_code", "request_id", "timings_ms", "gate_figures", "strictness_used", "liveness_pass_mark", "photos_count", "is_test", "old_template_version", "new_template_version", "external_user_id", "match_score"]}


def _tables() -> dict[str, list[str]]:
    build_app("admin-api")
    build_app("recognition-api")
    found = {t.name: [c.name for c in t.columns] for t in DbBase.metadata.tables.values()}
    return dict(sorted({**SQL_ONLY, **found}.items()))


def render() -> str:
    tables = _tables()
    out = [
        "# FaceDetectAPI privacy proof pack\n",
        "Made from the code by `scripts/privacy_proof.py`; do not edit by hand. Customer: ABC (placeholder).\n",
        "## 1. What is stored about a person\n",
        "| Table | What it holds | Columns | Locked to the tenant |",
        "|---|---|---|---|",
    ]
    for name, columns in tables.items():
        out.append(f"| `{name}` | {KEPT.get(name, 'NOT DESCRIBED')} | {', '.join(f'`{c}`' for c in columns)} | {'yes' if 'tenant_id' in columns else 'not a tenant table'} |")
    out += [
        "\n## 2. What is never stored\n",
        "- A photo or a video frame from a check, an enrolment or a live-person test: it lives in memory for the length of one call.",
        "- A password, a device key, an invitation link or a session token in readable form: only hashes.",
        "- A name or face data in the audit log, the deletion record or any log.",
        "\n## 3. Erasing data\n",
        "| Door | Who | What goes |",
        "|---|---|---|",
        "| `DELETE /v1/faces/{external_user_id}` (device key with the `erase` scope; query `group_id`) | the customer's program | the person and every face version; a deletion record is written |",
        "| `DELETE /admin/v1/employees/{id}` (console, Tenant Administrator) | the customer's administrator | the same |",
        "| Offboarding a tenant (console, Platform Super Admin, typed short code and written reason) | the platform owner | every face version of the tenant and every held photo; people stay as inactive records |",
        "\nErasing is all or nothing. A second call gives 404. Another tenant's person gives the same 404.",
        "\n## 4. What proves it (tests that run on every release)\n",
        "| Claim | Proof |",
        "|---|---|",
    ]
    out += [f"| {claim} | {proof} |" for claim, proof in PROOFS]
    out += [
        "\n## 5. Proofs that need the hosting (checked at deployment, not by a test)\n",
        "| Item | What to do and what to keep as evidence |",
        "|---|---|",
    ]
    out += [f"| {item} | {how} |" for item, how in AT_DEPLOYMENT]
    out += ["\n## 6. Known limits (said openly)\n"] + [f"- {text}" for text in NOT_YET]
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    folder = Path(argv[1] if len(argv) > 1 else "../../Docs/privacy")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "PRIVACY-PROOF-PACK.md"
    path.write_text(render(), encoding="utf-8")
    print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
