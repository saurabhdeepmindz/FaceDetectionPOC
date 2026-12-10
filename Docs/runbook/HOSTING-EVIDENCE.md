# Hosting evidence

Added in R101 (EPIC-API-07, story US-API07-010). It collects what a program can prove about a hosting, and lists what only the provider can state in writing.

## Run it
From `source-code/backend`, with the virtual environment on the path:

```
python -m scripts.hosting_evidence https://<console> https://<admin-api> https://<device-api>
```

Optional: set `FDAPI_EVIDENCE_DB_URL` (in your own shell only, never in a file) to a database address and it also checks that the database connection is encrypted. The script prints no address, key or password. Exit code 1 if any check fails.

## What it proves
- TLS 1.2 or newer is in use, and an old TLS 1.1 connection is refused.
- The certificate has more than 14 days left.
- The headers `Strict-Transport-Security` and `X-Content-Type-Options` are sent.
- (With the database address) the database connection is encrypted.

## What the provider must state in writing
Encryption at rest, backup frequency and retention, one dated restore test, region in India for every part, and deletion of backups when their retention ends. The report lists each as NEEDS PROVIDER EVIDENCE; attach the provider's paper next to the report, then it can go into the privacy proof pack.

Run it again on AWS Mumbai when that is chosen, and keep the report with the signed privacy statement.
