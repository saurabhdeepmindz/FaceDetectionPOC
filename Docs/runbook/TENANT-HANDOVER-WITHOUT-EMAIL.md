# Handing a new tenant its sign-in without e-mail

Use this while mail from the server is not working. Never send a password: the platform does not know the administrator's password and should not.

1. Sign in to the console as a Super Administrator and create the tenant (the page says "Invitation not sent"; that is expected).
2. Open the tenant (Tenant List and Status, then the tenant). In the **Invitation** card press **Make invitation link**.
3. The one-time link appears once. Press **Copy link**.
4. Send the link to the tenant administrator by your own mail, a message or a call. It is valid for 7 days and works once.
5. The administrator opens it, chooses their own password and registers the second factor (authenticator app).
6. If the link was lost or expired, make a new one: the older link is cancelled. If the administrator has already set a password the page says so.

Every link made is recorded in the Action Log (who, which tenant, when; never the link). Do not paste the link into a shared chat room.
