# Run the console and the admin API on one machine

Version 0.1 - 7 December 2026 (R39 / S78). Written for the person who starts the solution for a demonstration.

## What you need

Docker (for PostgreSQL 16 with pgvector and Redis), Python 3.12 with the backend virtual environment (`source-code/backend/.venv`), Node 20 or later (`source-code/frontend`, `npm install` done once). Mail is optional: with no mail settings, a created tenant is still saved and the screen says the invitation was not sent.

## Steps

1. Open a shell in `source-code/` with the backend virtual environment first on `PATH` (`backend/.venv/Scripts` on Windows, `backend/.venv/bin` elsewhere).
2. Set these names in the shell, each to a value you make up (a long random text; never save them in a file that is committed): `POSTGRES_PASSWORD`, `FDAPI_APP_PASSWORD`, `FDAPI_PLATFORM_PASSWORD`, `FDAPI_RETENTION_PASSWORD`, `AUDIT_HMAC_KEY` (at least 32 characters) and `SECRET_CIPHER_KEY` (32 random bytes written as url-safe base64: `python -c "import base64,os;print(base64.urlsafe_b64encode(os.urandom(32)).decode())"`).
3. Optional mail: `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD`, `SMTP_FROM`. The links in mails use `CONSOLE_BASE_URL` (the script sets `http://localhost:3000`).
4. Start everything: `bash scripts/run_local.sh` (or `powershell -File scripts/run_local.ps1`). It starts PostgreSQL and Redis, builds the tables, then runs the API on `127.0.0.1:8000` and the console on `http://localhost:3000`. If a port is taken, set `FDAPI_PG_PORT`, `FDAPI_REDIS_PORT` or `FDAPI_API_PORT` first; Next then takes the next free console port (read it from the output and set `CONSOLE_BASE_URL` to match before you seed).
5. Make the first platform super administrator (once, in a second shell with the same names set, `PLATFORM_DATABASE_URL` and `CONSOLE_BASE_URL` as the script exports them): `python backend/scripts/seed_platform_admin.py you@example.org`. It prints one address. Open it in the browser, set a password, register the authenticator app with the picture, then sign in.
6. Sign in; the landing page is the platform overview. Create a tenant from the menu. With mail set the first administrator gets the invitation by mail; without it, the tenant is saved and `invitation_sent` is false (use Resend once mail is set).
7. Stop with Ctrl+C; `docker compose down` stops the databases (`-v` also deletes their data).

8. Forgot password (R40): on the sign-in page choose Forgot password (or I cannot use my app on the code step), enter the username and ask. A signed-in approver (a Super Administrator, or the tenant's Administrator for a viewer) opens **Reset Requests** in the menu and presses **Approve** (R41); the page sends `POST /admin/v1/auth/reset-requests/{request_id}/approve` with its own `Idempotency-Key`. The link goes to the address on the account and **needs mail set up**: with no mail the approval answers 503 and the request stays open. For a trial without a mail provider, run a local mail catcher on port 1025 (for example MailHog) and set `SMTP_HOST=localhost`, `SMTP_PORT=1025`, `SMTP_STARTTLS=false`, `SMTP_FROM=no-reply@localhost`.
9. Unlock (R42, R43): a locked person shows a Locked mark with an **Unlock** button on **Reset Requests** (if a reset was asked for) and on the user lists (**Tenant Users and Roles** for a tenant Administrator, **Platform Administrator Users** for a Super Administrator). If the only Platform Super Administrator is locked, run on the host with the platform database settings: `python scripts/unlock_super_admin.py <username>`; it unlocks a super administrator only and writes one audit entry. Suspending or offboarding a tenant also ends the open console sessions of its accounts.
10. Closed tenant and Disable (R44): the people of a suspended or offboarded tenant are refused at sign-in and on every request until the tenant is active again (the refusal reads like a locked account; the reason is in the audit). On **Tenant Users and Roles** and **Platform Administrator Users**, **Disable** switches a person off and ends their sessions; **Enable** switches them on again.
11. Invite and role (R45): above the table on **Tenant Users and Roles** and **Platform Administrator Users** the **Invite a person** form sends the one-time link by e-mail (needs the mail settings; without them the answer is 503 and nothing is saved). Each row has a role select; a change ends that person's sessions. A role never moves a person between the tenant side and the platform side.
12. Pending invitations (R46): a person still in state Invited shows **Send again** (a new link by e-mail; the earlier link stops) and **Cancel invitation** (the unused account is removed). A tenant Administrator's invitation can only be sent again.
13. API keys (R47): a tenant Administrator opens **API Keys**, enters a label, picks Enrolment and/or Recognition and presses **Make key**. The whole key is shown once (Copy, then "I have saved it"); the list shows only the key id. **Revoke** asks first and ends the key for good.
14. Sites and groups (R48): a tenant administrator opens **Sites and Groups**, adds a name (3 to 60 characters; the same name in other capitals or with other spaces is refused), renames it, deactivates it and activates it again. The group ID never changes. A viewer sees the same table with no form and no button.
15. Employee list (R49): open **Employee List**, search by part of an employee ID, a name or a group name, and filter by state or group. A tenant administrator edits a person's name, group and details in the row and can deactivate and activate; the face data is never shown or touched. A viewer sees the same list with no buttons.
16. Employee photo upload (R50): open **Employee Photo Upload**, enter Employee ID, Name, Group and choose a JPEG or PNG photo, then Enrol employee. The photo goes through the enrolment pipeline; until the real picture models are installed (`app.state.enrolment_pipeline`) the page answers that photo checking is not available and saves nothing. A viewer sees a note and no form.
17. Bulk upload (R51): on **Employee Photo Upload** open **Many employees**, choose the photos (named after the employee ID, for example E-1001.jpg) and the CSV list (employee_id, name, group), and Start upload. The page follows the job and shows the report; the address keeps `?job=` so the report can be opened again. Until the real picture models are installed the upload stays Waiting.
18. Limits and capabilities (R52): open a tenant in the platform console (Tenants, then the tenant). Under the Limits card, **Allowance this month** shows the checks used and warns from 80 per cent; **Capabilities** has two ticks (infrared, standalone live-person check) and a Save button for the Super Administrator. A saved limit or capability is in force on the tenant's next device call. The allowance is only enforced when the setting ENFORCE_MONTHLY_ALLOWANCE is on (it is off). The device API has no key check and no pipelines yet, so the effect cannot be seen from a real device until they are built.

## How the pieces are joined

The browser talks only to the console address. The console passes every `/admin/v1/*` call to the API (`ADMIN_API_ORIGIN`, default `http://127.0.0.1:8000`), so the sign-in cookies belong to one site. The API entry is `uvicorn apps.admin_api.asgi:app`; a production run with an open setting (debug on, a wildcard origin, an example secret) refuses to start.

## Checked on 7 December 2026

The steps above were followed once on this machine with a separate Docker project name and other ports: PostgreSQL and Redis came up healthy, the tables were built, the API answered 401 for a call with no session both directly and through the console address, the console served the sign-in and set-password pages, the seed script printed a set-up address and refused a second seed of the same address. The browser journey from that address to a created tenant is covered by `backend/tests/postgres/test_tenant_journey_on_postgres.py` (PostgreSQL 16) and the browser specs.

## Known limits

- The cache is in memory in one API process, so sign-in limits restart with the process; Redis is started for a later release.
- On a plain http address the `__Secure-` cookies are accepted by current Chrome and Edge only for `localhost`; use `localhost`, not the machine name.
- The reset request and approval routes (R40), the approver's list and the Reset Requests page (R41) are built; the unlock of a locked account is still a command on the host.
