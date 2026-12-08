# Threat notes for the risky flows - FaceDetectAPI (FDAPI) - v0.1

Story: US-SEC01-025 (AC-SEC01-025-01, AC-SEC-PLT-22, OWASP A04). Sub-task: ST-SEC01-025-BE-01. Status: draft for review, 6 December 2026.
Source text: Appendix A of `LLD-EPIC-SEC-01-security-baseline-v0.1.md`. Reviewed again whenever a flow changes.

This note is short on purpose. For each risky flow it says how someone could abuse it and which control in the code answers that abuse. The last column gives the criterion numbers (`AC-SEC-PLT-nn`) the control belongs to. Each control named here is a class of this code base; the test `tests/security/test_threat_notes.py` checks that.

## Threat note per flow

| Flow | Abuse case | Control (class.method) | Criterion |
|---|---|---|---|
| Sign-in | Guessing passwords, credential stuffing | `SignInService.sign_in` rate limit, `AccountLockPolicy.register_failure`, `MfaService.verify` | 36, 39, 42 |
| Sign-in | Finding which accounts exist | One message and a dummy hash check (`SignInService.sign_in`) | 39 |
| Sign-in | Replaying a second-factor code | `MfaService.verify` refuses a used time step | 42 |
| Sign-in | Stealing or fixing a session | `SessionCookieService.attributes`, new value at sign-in, rotating refresh | 38, 40 |
| API key | Key found in a log or a repository | `LogMaskingService.filter`, `SecretsScanGate.run`, `LogScanGate.run` | 08, 09, 48 |
| API key | Guessing a key, timing differences | `KeyVerificationService.verify` constant-time compare | 07 |
| API key | Using a revoked key | `KeyService.revoke` evicts the cache at once | 19 |
| API key | A key used against another tenant | `TenantScopeService.scope_for` takes the tenant from the key | 02 |
| Tenant switch | A platform user acts on the wrong tenant, or a body names a tenant | Tenant from the route only, audit names the tenant (`TenantScopeService.scope_for`) | 02, 47 |
| Deletion | Double submit, a half-done delete, another tenant's id | `IdempotencyService.begin`, `UnitOfWorkService.run`, `TenantScopedQueryService.apply` | 20, 24, 02 |
| Terminal link | A stolen terminal key sends floods or oversized or forged images | `RateLimitService.hit`, `RequestLimitService`, `ImageCheckService.check` | 21, 15 |
| Terminal link | A slow infrared hook holds requests | `OutsideCallService.call`, `CircuitBreakerService.allow` | 52, 53 |

## Review record

Record the date and the attendees of each review of this note. The first row is the authoring entry; the review itself is an owner action before go-live.

| Date | What was done | Attendees |
|---|---|---|
| 2026-12-06 | First text written from Appendix A of the LLD (draft) | [Reviewers to be filled by the project owner] |
