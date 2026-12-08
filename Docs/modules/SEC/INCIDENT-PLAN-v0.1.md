# Incident plan - FaceDetectAPI (FDAPI) - v0.1

Story: US-SEC01-019 (AC-SEC01-019-03, AC-SEC-PLT-51). Sub-task: ST-SEC01-019-BE-06. Status: draft for review, 6 December 2026.
Source text: Appendix B of `LLD-EPIC-SEC-01-security-baseline-v0.1.md`. Items in square brackets are Suggested and are filled by the project owner before go-live.

This plan is short on purpose. It says who decides, what to do, who to call and what evidence to keep when a security event is suspected.

| Part | Content |
|---|---|
| Owner | Deepmindz team lead (decides); DevOps engineer (acts); ABC security contact (informed). [Names to be filled by the project owner.] |
| Detect | Alerts of `deploy/monitoring/security_alerts.rules.yml` (failed sign-ins, unusual key use, audit chain broken); the nightly `AuditIntegrityTask`; a report from a user. |
| Contain | Revoke the key (`KeyService.revoke`); lock the account (`AccountLockPolicy`); end sessions (`SessionService.revoke`); block an origin or address at the edge. |
| Recover | Rotate secrets in the secret service; deploy a fixed image built by the pipeline; verify the audit chain (`VerifyAuditChainCommand`). |
| Evidence to keep | Audit log range, security-log lines with request ids, the pipeline report of the release, the image id. |
| Contacts | Operations list address: [to be filled]. ABC contact: [to be filled]. Deepmindz on-call: [to be filled]. |
| Walk-through | Once before go-live. Record the date and attendees in `incident-walkthrough-record.md` (`IncidentPlanDocument.walk_through`). |

## Steps when an alert or report arrives

1. The DevOps engineer opens a note with the time, the alert name and the request ids from the security log.
2. The team lead decides the level: watch, contain or recover.
3. For contain: use the Contain row. Write each action and its time in the note.
4. For recover: use the Recover row, then run the audit chain check and keep its output.
5. Keep the evidence in the Evidence row; do not copy secrets, keys, tokens or images into the note.
6. Inform the ABC security contact; the team lead closes the note with what changed.

## Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 6 December 2026 | First text from LLD Appendix B |
