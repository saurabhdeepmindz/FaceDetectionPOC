# FRD addendum v0.12 (11 December 2026)

Adds the requirements of releases R121 to R127 (the epics that do not wait for ABC). They are Suggested (blue) until ABC confirms. Nothing earlier is changed or removed.

| FR | Requirement | Type | Epic | Story | Release |
|---|---|---|---|---|---|
| FR-047.1 | A paired device shall be able to sign each call to the device API with a signing secret made for it, instead of sending its key; a wrong, changed, old (over five minutes), repeated or revoked-device call shall be refused with one answer, and a signed call shall have the same scope as the key. | Blue | EPIC-API-10 | US-API10-009 | R121 |
| FR-021.5 | A tenant Administrator shall set gate limits for each group inside a platform range (standard values where none are set); a limit outside the range shall stop the whole save; every changed limit shall be audited with who, the group, the limit, the old and the new value; a Viewer, a platform person and a device key shall not change them. | Blue | EPIC-API-04 | US-API04-003, US-API04-004 | R122 |
| FR-043.2 | The platform shall give the acceptance round a load and spike run that checks the targets (average and p95 under 250 ms, 15 requests a second, server errors under 0.1 per cent), a route inventory of both APIs and a written scale-out and acceptance procedure. | Blue | EPIC-API-09, EPIC-API-08 | US-API09-005, US-API09-006, US-API09-007 | R123 |
| FR-030.5 | The number of photos a terminal sends for each check shall be a setting (one by default, 1 to 5); a verify or identify call with fewer photos than the setting shall be refused with 400 naming `frames`. | Blue | EPIC-API-02 | US-API02-002 | R124 |
| FR-021.6 | The limits a group sets for itself shall be used by the photo gate of enrol, verify and identify for calls of that group, on top of the tenant's values, and a tenant Administrator shall be able to see, set and reset them on the Match Strictness and Policy page. | Blue | EPIC-API-04 | US-API04-003, US-API04-004 | R125 |
| FR-052.1 | A platform administrator or support person shall see, on the Platform Overview page, the checks of all tenants (or of one chosen tenant) for a period of up to 92 days as tiles, a decision mix, a response-time graph, a checks graph, refusals by reason and the busiest tenants; every figure shall be a count or a time and never a person, name, photo or face; a tenant person shall be refused. | Blue | EPIC-PLT-03 | US-PLT03-020, US-PLT03-021 | R126 |
| FR-054.1 | Each verify or identify check shall keep the matched person's outside ID (never a name) and the match score; erasing a person shall clear that outside ID from earlier checks. | Blue | EPIC-TEN-01 | US-TEN01-030 | R127 |
| FR-054.2 | The tenant Dashboard shall show enrolled profiles, roaming filtered, a security decision mix, the recent checks with person and match % (quick filters and search) and the registered directory with Add and Delete (a Viewer cannot add or delete). | Blue | EPIC-TEN-01 | US-TEN01-030, US-TEN01-031, US-TEN01-032 | R127 |

See `Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md` (R-25 to R-28).
