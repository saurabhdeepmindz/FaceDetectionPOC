# FRD addendum v0.11 (11 December 2026)

Adds the requirements of releases R117 to R120. They are Suggested (blue) until ABC confirms. Nothing earlier is changed or removed.

| FR | Requirement | Type | Epic | Story | Release |
|---|---|---|---|---|---|
| FR-017.11 | The capture agent shall, when a challenge asks for flash colours, show each colour full screen in turn, take one photo per colour and send the photos in the order of the colours; a challenge id for flash colours starts with `fl-` and no plain id does. | Blue | EPIC-API-03 | US-API03-022 | R117 |
| FR-045.1 | An integrator with a read key shall read the tenant's accuracy parameters, evaluations and step timings, and export a panel as CSV, from /v1/telemetry; the tenant comes from the key and every export is audited. | Blue | EPIC-TEN-10 | US-TEN10-005, US-TEN10-008 | R118 |
| FR-030.4 | The monthly allowance shall count every check that uses the live-person model, including the stand-alone live-person check; it shall warn at 80 per cent and stop at 100 per cent unless the platform owner switches enforcement off (on by default). | Blue | EPIC-API-02, EPIC-PLT-02 | US-PLT02-006 | R119 |
| FR-046.1 | A tenant Administrator shall ask for a report to be made in the background, see its state, download a finished one through a ten-minute signed link, and keep up to five schedules that make a report at 02:00 India time. | Blue | EPIC-API-06 | US-API06-013 | R120 |

See `Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md` (R-20 to R-24).
