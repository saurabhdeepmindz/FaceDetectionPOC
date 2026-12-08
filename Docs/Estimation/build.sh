#!/usr/bin/env bash
# Rebuilds the FDAPI estimate from project.py + team.json. Usage: bash build.sh <out.xlsx>
set -e; export PYTHONIOENCODING=utf-8
S="/d/Saurabh Verma/NewPresales/Skills/Project-Skills/estimation"; cd "$(dirname "$0")"
OUT="$1"
python "$S/scripts/build_estimate.py" project.py "$S/template/Deepmindz_Estimation_Toolkit_Template_v5.xlsx" _a.xlsx >/dev/null
python "$S/scripts/make_team.py" _a.xlsx _b.xlsx team.json >/dev/null
python "$S/scripts/import_queries.py" _b.xlsx "$OUT" "../FRD/downloads/FDAPI_Queries_for_ABC.xlsx" --sheet Questions --status all --customer ABC --map qmap.json --header-row 4 | head -1
python prio.py "$OUT"
echo "built; now recalculate in Excel, then run post.sh"
