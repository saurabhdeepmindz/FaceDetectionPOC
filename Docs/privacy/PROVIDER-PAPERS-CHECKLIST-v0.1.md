# Provider papers checklist (v0.1, 11 December 2026)

What only the hosting provider can state in writing. The program cannot prove these. Attach each paper next to `Docs/releases/planned/hosting-evidence-railway-2026-12-11.md`, then record it in the privacy proof pack.

| # | Item | Paper wanted | Provider (now) | Received | Date | Where kept |
|---|---|---|---|---|---|---|
| 1 | Encryption at rest (database volume and backups) | Statement or console screenshot naming the algorithm (for example AES-256) | Railway | no | | |
| 2 | Backups: frequency, retention, place | Provider backup policy | Railway | no | | |
| 3 | A restore test of a backup | Dated record of one successful restore (our own test: `Docs/runbook/BACKUP-RESTORE.md`) | Railway / us | no | | |
| 4 | Every part is in India (database, API, storage, backups) | Provider region list | Railway | no | | |
| 5 | Backups are deleted when retention ends | Provider statement | Railway | no | | |
| 6 | Signed privacy statement | `PRIVACY-STATEMENT-DRAFT-v0.1.md` reviewed and signed | Owner and ABC | no | | |

**Note for the owner:** Railway's region may not be in India. If paper 4 shows it is not, the earlier decision (India, near New Delhi; AWS Mumbai for production) means production should move to AWS Mumbai before real person data is held. Until then, use test data only on Railway.

Run the program checks again after any hosting change:
`python -m scripts.hosting_evidence <console> <admin-api> <device-api>` (see `Docs/runbook/HOSTING-EVIDENCE.md`).
