"""
@file     scripts/test_gate_static_rules.py
@module   Input handling
@description
  Tests of the static rules gate.
  In plain words: plants bad code in a temporary folder and checks the gate names it, and passes clean code.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/test_gate_static_rules.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006, US-SEC01-012, US-SEC01-013
@subtask  ST-SEC01-006-BE-05
"""
from pathlib import Path

from scripts.gate_static_rules import StaticRulesGate, main


def _plant(tmp_path: Path, rel: str, code: str) -> Path:
    path = tmp_path / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(code, encoding="utf-8")
    return path


class TestGateStaticRules:
    """
    @class TestGateStaticRules
    @story US-SEC01-006, US-SEC01-012, US-SEC01-013
    @subtask ST-SEC01-006-BE-05
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_sec01_006_s03(self, tmp_path):
        """
        @tc TC-SEC01-006-S03
        @story US-SEC01-006, US-SEC01-012, US-SEC01-013
        @ac AC-SEC01-006-03
        In plain words: code that starts a shell or a command built from input is refused by the gate.
        """
        _plant(tmp_path, "a.py", "import subprocess\nsubprocess.run(cmd, shell=True)\n")
        _plant(tmp_path, "b.py", "import os\nos.system('ls ' + name)\n")
        _plant(tmp_path, "c.py", "import subprocess\nsubprocess.run(['tool', user_value])\n")
        findings = StaticRulesGate().run(tmp_path)
        assert any("a.py:2" in f and "no-shell" in f for f in findings)
        assert any("b.py:2" in f and "no-shell" in f for f in findings)
        assert any("c.py:2" in f and "no-command-from-input" in f for f in findings)
        assert main(["gate", str(tmp_path)]) == 1

    def test_tc_sec01_006_s01_string_built_sql_is_refused(self, tmp_path):
        """
        @tc TC-SEC01-006-S01
        @story US-SEC01-006
        @ac AC-SEC01-006-01
        In plain words: SQL glued together from text is refused, so a quote in a field cannot change a query.
        """
        _plant(tmp_path, "q1.py", "def f(n):\n    return f\"SELECT * FROM t WHERE n = '{n}'\"\n")
        _plant(tmp_path, "q2.py", "def f(n):\n    return 'DELETE FROM t WHERE n = ' + n\n")
        _plant(tmp_path, "q3.py", "def f(n):\n    return 'SELECT a FROM t WHERE n = {}'.format(n)\n")
        _plant(tmp_path, "q4.py", "def f(n):\n    return 'SELECT a FROM t WHERE n = %s' % n\n")
        findings = StaticRulesGate().run(tmp_path)
        for name in ("q1.py", "q2.py", "q3.py", "q4.py"):
            assert any(name in f and "no-string-built-sql" in f for f in findings), name

    def test_eval_exec_pickle_are_refused(self, tmp_path):
        """
        @story US-SEC01-006
        In plain words: eval, exec and pickle are refused.
        """
        path = _plant(tmp_path, "d.py", "import pickle\neval(x)\nexec(y)\n")
        rules = " ".join(StaticRulesGate().scan_file(path))
        assert "no-eval-exec: eval" in rules and "no-eval-exec: exec" in rules and "no-pickle" in rules

    def test_random_only_refused_in_security_code(self, tmp_path):
        """
        @story US-SEC01-013
        In plain words: the random module is refused in security folders and allowed elsewhere.
        """
        _plant(tmp_path, "libs/accounts/x.py", "import random\n")
        _plant(tmp_path, "libs/other/y.py", "import random\n")
        findings = StaticRulesGate().run(tmp_path)
        assert any("accounts" in f and "no-random" in f for f in findings)
        assert not any("other" in f for f in findings)

    def test_clean_code_and_test_files_pass(self, tmp_path):
        """
        @story US-SEC01-006
        In plain words: fixed commands, bound SQL and test files raise no finding.
        """
        _plant(tmp_path, "ok.py", "import subprocess\nsubprocess.run(['git', 'status'], check=True)\nq = 'SELECT a FROM t WHERE n = :n'\n")
        _plant(tmp_path, "test_bad.py", "eval(x)\n")
        assert StaticRulesGate().run(tmp_path) == []
        assert main(["gate", str(tmp_path)]) == 0

    def test_safe_form_for_a_program_with_data_after_an_option(self, tmp_path):
        """
        @story US-SEC01-006
        @defect DEF-SEC-005
        In plain words: a literal program may take data only as the value of a literal long option or after `--`.
        """
        ok = ("import shutil\nimport subprocess\n"
              "subprocess.run(['curl', '--output', str(d), '--url', u], check=True)\n"
              "subprocess.run([shutil.which('npm') or 'npm', 'audit', '--json'], check=False)\n"
              "subprocess.run(['tool', '--', u], check=True)\n")
        _plant(tmp_path, "ok.py", ok)
        assert StaticRulesGate().run(tmp_path) == []

    def test_data_anywhere_else_in_a_command_is_still_refused(self, tmp_path):
        """
        @story US-SEC01-006
        @defect DEF-SEC-005
        """
        bad = ["['tool', user_value]", "['tool', '-x', user_value]", "[prog, 'a']", "['tool', *more]", "['tool', '--opt=1', user_value]",
               "[shutil.which(name) or 'x', 'a']", "[shutil.which('a') or name, 'a']", "[]", "['tool', '--out', *more]"]
        for i, command in enumerate(bad):
            _plant(tmp_path, f"b{i}.py", f"import shutil\nimport subprocess\nsubprocess.run({command})\n")
        found = StaticRulesGate().run(tmp_path)
        assert len([f for f in found if "no-command-from-input" in f]) == len(bad), found

    def test_the_tool_scripts_pass_their_own_gate(self):
        """
        @story US-SEC01-006
        @defect DEF-SEC-005
        In plain words: the gate scripts of this folder are written in the safe form, so the gate passes when run over scripts/.
        """
        assert StaticRulesGate().run(Path(__file__).resolve().parent) == []
