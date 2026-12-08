"""
@file    reset_test_data.py
@module  tests
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  skeleton

Returns the test database to the empty state. Same guard as the seed script; the delete step is
not wired yet (needs the tables), so only the guard runs today.
"""
import os
import sys

if os.environ.get("ENVIRONMENT") not in ("test", "staging"):
    sys.exit("REFUSED: ENVIRONMENT must be test or staging.")
sys.exit("REFUSED: the reset step is not wired yet (needs the tables).")
