#!/usr/bin/env bash
# The one gate. Add lint, types and tests here as the code arrives; a step that does not exist yet says so.
set -e
python backend/scripts/check_structure.py backend
node frontend/scripts/check-structure.mjs frontend
# Security suite: run the tests marked `security`, save the results, then let the runner judge them.
mkdir -p test-results/security
(cd backend && python -m pytest -m security -rA > ../test-results/security/report.txt) || true
python backend/scripts/run_security_suite.py test-results/security
echo "check: structure and security suite OK (lint, types, other tests: not wired yet)"
