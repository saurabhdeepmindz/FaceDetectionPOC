# FDAPI FRD - project status
State (Fri, 4 Dec 2026, IST): FRD v0.5 (dashboard: FR-024 extended, WF-03 redrawn, WF-17 added, CQ-07); workflows and wireframes follow the IA; 17 wireframes; HLD v0.5 section 12.5 matches; NOT yet redeployed to Vercel; deployed to https://fdapi-abc-sow.vercel.app.
Parameters table (FAR, FRR, APCER, BPCER, latency, p95, throughput) is in FR-043; Definitions point to it.
Publishing: ..\SOW-HTML (python SOW-HTML\publish.py; deploy.bat). Vercel deploy BLOCKED: token from IPL .env refused for its team (SAML re-auth needed). Run `npx vercel login` then deploy.bat.
Rebuild: python _build\run_all.py then python ..\SOW-HTML\publish.py. Never edit the master JSON by hand.
Next: review wireframes; Word file last.

## 6 Dec 2026 - FRD v0.8 FINAL (with open items)
Final Word file: downloads/FDAPI_FRD-v8.docx; HTML: FDAPI_FRD-v8.html. Verify RESULT: PASS. Links use https://fdapi-abc-sow.vercel.app/FRD (live only after deploy). Open: OI-001..005, OI-008; 18 queries; AI-001, AI-002 (ABC). Rebuild: python _build/build.py then the render steps; master backup of v0.7 in _work/master_v0.7_backup.json.

## 6 Dec 2026 - deploy
Deploy works with the token in SOW-HTML/.env: `npx vercel deploy --prod --yes --token <VERCEL_TOKEN>` (the SAML block of 4 Dec no longer applies). Live: https://fdapi-abc-sow.vercel.app (FRD, Releases, openapi). The site is behind the vercel_authentication protection of the project.
