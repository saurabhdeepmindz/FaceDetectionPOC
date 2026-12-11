# FaceDetectAPI privacy statement (DRAFT v0.1, 11 December 2026)

**Status: draft for the owner and ABC's data protection contact to review and sign. Nothing here is signed. Items marked `[PROVIDER]` or `[OWNER]` need a written paper or a decision before signing.**

Source of every claim: `PRIVACY-PROOF-PACK.md` (made from the code) and `Docs/releases/planned/hosting-evidence-railway-2026-12-11.md` (made from the live hosting).

## 1. What we keep about a person
- Name, outside employee ID, group and custom details.
- The face as a list of 512 numbers (a template) with the model version. Older versions are kept as history until the person is erased.

## 2. What we never keep
- A photo or video frame from a check, an enrolment or a live-person test. It lives in memory for one call.
- Passwords, device keys, invitation links or session tokens in readable form (hashes only).
- A name or face data in the audit log, the deletion record or any log.
- What a check does keep: the matched person's outside ID and the match score (a number). Never the name. Erasing the person clears the outside ID from earlier checks; the score stays as a number alone.
- One exception: a photo of an unfinished bulk upload is held sealed (encrypted) and deleted when its row is processed, after 7 days at most, or when the tenant is offboarded.

## 3. Erasing
A person can be erased from the device API (`DELETE /v1/faces/{id}`) or the console. All face versions go; a deletion record (outside ID, who asked, when; no name, no face data) is written. Offboarding a tenant removes every face version and held photo.

## 4. Where and how it is held
- Encrypted connections: TLS 1.2 or newer, TLS 1.1 refused, certificate valid (74 days left on 11 Dec 2026), browser-safety headers sent. Proven on all three Railway addresses, 15 of 15 checks passed.
- One tenant never sees another tenant's rows (row-level security, proven by tests on a real database).
- Hosting today: local and Railway; AWS may follow later. `[OWNER]` confirm the hosting named in the signed copy.

## 5. Backups
`[PROVIDER]` Backup frequency, retention and place; a backup made before an erasure still holds the person until it expires. State the backup period to ABC.

## 6. Open items before signing
See `PROVIDER-PAPERS-CHECKLIST-v0.1.md`.
