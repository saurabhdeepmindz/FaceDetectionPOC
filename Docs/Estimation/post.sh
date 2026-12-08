#!/usr/bin/env bash
# After the Excel recalculation: table check and standard checks.
export PYTHONIOENCODING=utf-8
S="/d/Saurabh Verma/NewPresales/Skills/Project-Skills/estimation"; cd "$(dirname "$0")"
python "$S/scripts/fix_tables.py" "$1" | tail -2
python "$S/scripts/check_estimate.py" "$1" | tail -40
