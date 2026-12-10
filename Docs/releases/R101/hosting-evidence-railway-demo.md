# Hosting evidence (2026-12-10)

What this program could prove:

| Area | Check | Result | Note |
|---|---|---|---|
| console-production-57a0ab39.up.railway.app | TLS 1.2 or newer in use | PASS | TLSv1.3 |
| console-production-57a0ab39.up.railway.app | TLS 1.1 is refused | PASS |  |
| console-production-57a0ab39.up.railway.app | Certificate valid for more than 14 more days | PASS | 75 days left |
| console-production-57a0ab39.up.railway.app | Header strict-transport-security | PASS |  |
| console-production-57a0ab39.up.railway.app | Header x-content-type-options | PASS |  |
| admin-api-production-f564b58e.up.railway.app | TLS 1.2 or newer in use | PASS | TLSv1.3 |
| admin-api-production-f564b58e.up.railway.app | TLS 1.1 is refused | PASS |  |
| admin-api-production-f564b58e.up.railway.app | Certificate valid for more than 14 more days | PASS | 75 days left |
| admin-api-production-f564b58e.up.railway.app | Header strict-transport-security | PASS |  |
| admin-api-production-f564b58e.up.railway.app | Header x-content-type-options | PASS |  |
| recognition-api-production-85723788.up.railway.app | TLS 1.2 or newer in use | PASS | TLSv1.3 |
| recognition-api-production-85723788.up.railway.app | TLS 1.1 is refused | PASS |  |
| recognition-api-production-85723788.up.railway.app | Certificate valid for more than 14 more days | PASS | 75 days left |
| recognition-api-production-85723788.up.railway.app | Header strict-transport-security | PASS |  |
| recognition-api-production-85723788.up.railway.app | Header x-content-type-options | PASS |  |

What only the hosting provider can state (attach in writing):

| Item | Evidence wanted | Result |
|---|---|---|
| Encryption at rest (database volume and backups) | Provider statement or console screenshot naming the algorithm (for example AES-256) | NEEDS PROVIDER EVIDENCE |
| Backups: frequency, retention and where they are stored | Provider backup policy | NEEDS PROVIDER EVIDENCE |
| A restore test of a backup | Dated record of one successful restore | NEEDS PROVIDER EVIDENCE |
| Region of every part (database, API, storage, backups) is in India | Provider region list | NEEDS PROVIDER EVIDENCE |
| Backups are deleted when their retention ends | Provider statement | NEEDS PROVIDER EVIDENCE |

