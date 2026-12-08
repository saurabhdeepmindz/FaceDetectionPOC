# Thin shortcuts; the work is in scripts/
.PHONY: check security up down seed
check:
	bash scripts/check.sh
security:
	mkdir -p test-results/security
	-cd backend && python -m pytest -m security -rA > ../test-results/security/report.txt
	python backend/scripts/run_security_suite.py test-results/security
up:
	bash scripts/repo.sh up
down:
	bash scripts/repo.sh down
seed:
	bash scripts/repo.sh seed
