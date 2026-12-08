# PRD R45 / S89 - Invite an account and change a role (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN09-002, US-PLT04-002, US-PLT04-005.

## 2. Goals
A tenant Administrator invites a Tenant Viewer into their own tenant. A Platform Super Administrator invites Platform Support or another Super Administrator. Either may change the role of a person they manage, within the person's own side. The invited person gets the one-time link by e-mail and sets a password and registers the app as every invited person does (R36 to R38).

## 3. Decisions applied
- Who may invite or change whom is the same rule as for Unlock, Disable and approval (rule L-D3), checked on the server.
- Tenant Administrators are not invited here: the first one is invited when the tenant is created (R33). Inviting further tenant Administrators and reading a tenant's own users from the platform side are left to a later release.
- A role never crosses sides: a tenant account stays a tenant account, a platform account stays a platform account.
- A role change ends the person's open sessions, so the new rights count from the next sign-in.
- The invite and the mail are one step: if the mail does not go, no account and no link are kept (503). Until Deepmindz IT supplies the mail settings every invite answers 503.
- The audit holds the role names and the ids; never the link.

## 4. Out of scope
Send an invitation again, cancel an invitation, second-factor re-registration approval, removing an account (next release).

## 5. Tests carried forward
All tests of S01 to S88: the closing counts of S88 and the R44 release gate.
