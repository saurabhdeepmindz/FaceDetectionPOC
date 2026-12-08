"""
@file     scripts/gate_static_rules.py
@module   Input handling
@description
  Static rules gate: scans the Python source for a shell, a command built from input, string-built SQL,
  pickle, random in security code, and eval/exec.
  In plain words: reads the code (it does not run it) and lists every place where hostile text could reach
  the operating system, the database or the interpreter.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_static_rules.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006, US-SEC01-012, US-SEC01-013
@subtask  ST-SEC01-006-BE-05
"""
import ast
import re
import sys
from pathlib import Path

SKIP_DIRS = {"__pycache__", ".venv", "venv", "node_modules", ".pytest_cache", ".mypy_cache", ".ruff_cache", "dist", "build", "migrations"}
SECURITY_DIRS = {"accounts", "api_keys", "access", "audit", "common", "security"}
SQL_WORDS = re.compile(r"\b(select\s.+\sfrom|insert\s+into|update\s.+\sset|delete\s+from|drop\s+table)\b", re.IGNORECASE | re.DOTALL)
SHELL_CALLS = {"os.system", "os.popen", "commands.getoutput"}
PROCESS_CALLS = {"subprocess.run", "subprocess.call", "subprocess.Popen", "subprocess.check_call", "subprocess.check_output"}
BAD_CALLS = {"eval": "eval", "exec": "exec"}
PICKLE_NAMES = {"pickle", "cPickle", "dill"}


def _dotted(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return f"{_dotted(node.value)}.{node.attr}"
    return ""


def _const_text(node: ast.AST) -> str:
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else ""


def _is_literal(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def _is_program(node: ast.AST) -> bool:
    """The program: a string literal, or `shutil.which("literal") or "literal"` (finds a .cmd file on Windows)."""
    if _is_literal(node):
        return True
    if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.Or) and len(node.values) == 2:
        left, right = node.values
        return (isinstance(left, ast.Call) and _dotted(left.func) == "shutil.which" and len(left.args) == 1
                and _is_literal(left.args[0]) and _is_literal(right))
    return False


def _fixed_args(node: ast.AST) -> bool:
    """
    True when the command is a list or tuple whose program is literal and whose other items are literal strings.
    Safe form for data: an item that is not a literal is allowed only straight after a literal long option
    (`"--output", path`, `"--url", url`) or after a literal `"--"`, so the data can only be read as the value of that option.
    """
    if not isinstance(node, (ast.List, ast.Tuple)) or not node.elts or not _is_program(node.elts[0]):
        return False
    for before, item in zip(node.elts, node.elts[1:], strict=False):
        if _is_literal(item):
            continue
        if isinstance(item, ast.Starred) or not (_is_literal(before) and before.value.startswith("--") and "=" not in before.value):
            return False
    return True


def _check_call(node: ast.Call) -> list[tuple[int, str]]:
    name = _dotted(node.func)
    if name in BAD_CALLS:
        return [(node.lineno, f"no-eval-exec: {name}() runs text as code")]
    if name in SHELL_CALLS:
        return [(node.lineno, f"no-shell: {name}() starts a shell")]
    if name in PROCESS_CALLS:
        return _check_process(node)
    return []


def _check_process(node: ast.Call) -> list[tuple[int, str]]:
    for kw in node.keywords:
        if kw.arg == "shell" and not (isinstance(kw.value, ast.Constant) and kw.value.value is False):
            return [(node.lineno, "no-shell: subprocess with shell enabled")]
    if not node.args or not _fixed_args(node.args[0]):
        return [(node.lineno, "no-command-from-input: command is not a fixed list of literal arguments")]
    return []


def _is_sql_text(node: ast.AST) -> bool:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return bool(SQL_WORDS.search(node.value))
    if isinstance(node, ast.JoinedStr):
        literal = " ".join(_const_text(v) for v in node.values)
        return bool(SQL_WORDS.search(literal))
    return False


def _check_sql(node: ast.AST) -> list[tuple[int, str]]:
    msg = "no-string-built-sql: SQL built from text, use bound parameters"
    if isinstance(node, ast.JoinedStr) and any(isinstance(v, ast.FormattedValue) for v in node.values):
        return [(node.lineno, msg)] if _is_sql_text(node) else []
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Mod)):
        left = node.left
        return [(node.lineno, msg)] if _is_sql_text(left) and not isinstance(left, ast.JoinedStr) else []
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "format":
        return [(node.lineno, msg)] if _is_sql_text(node.func.value) else []
    return []


def _check_import(node: ast.Import | ast.ImportFrom, security_code: bool) -> list[tuple[int, str]]:
    mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
    found = []
    for mod in mods:
        root = mod.split(".")[0]
        if root in PICKLE_NAMES:
            found.append((node.lineno, f"no-pickle: {root} can run code when it loads data"))
        if root == "random" and security_code:
            found.append((node.lineno, "no-random-in-security: use the secrets module"))
    return found


def _is_security_code(path: Path) -> bool:
    return bool(SECURITY_DIRS & set(path.parts))


class StaticRulesGate:
    """
    @class StaticRulesGate
    @story US-SEC01-006, US-SEC01-012, US-SEC01-013
    @subtask ST-SEC01-006-BE-05
    @owasp A03 AC-SEC-PLT-18
    In plain words: Input handling: hostile text, line breaks and operating-system commands.
    @dependencies none
    Class RTM: US-SEC01-006, US-SEC01-012, US-SEC01-013 | ST-SEC01-006-BE-05 | no contract | A03 AC-SEC-PLT-18
    """

    def run(self, root) -> list[str]:
        """
        @method StaticRulesGate.run
        @story US-SEC01-006, US-SEC01-012, US-SEC01-013
        Scans every non-test Python file under root; returns the findings (empty list means the gate passes).
        """
        findings: list[str] = []
        base = Path(root)
        for path in sorted(base.rglob("*.py")):
            rel = path.relative_to(base)
            if SKIP_DIRS & set(rel.parts) or path.name.startswith(("test_", "conftest")):
                continue
            findings.extend(self.scan_file(path))
        return findings

    def scan_file(self, path) -> list[str]:
        """
        @method StaticRulesGate.scan_file
        @story US-SEC01-006, US-SEC01-012, US-SEC01-013
        Reads one file and returns "path:line: rule: message" for each broken rule.
        """
        file = Path(path)
        try:
            tree = ast.parse(file.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError) as exc:
            return [f"{file}:0: unreadable: {type(exc).__name__}"]
        secure = _is_security_code(file)
        hits: list[tuple[int, str]] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                hits.extend(_check_call(node))
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                hits.extend(_check_import(node, secure))
            hits.extend(_check_sql(node))
        return [f"{file}:{line}: {msg}" for line, msg in sorted(set(hits))]


def main(argv: list[str]) -> int:
    findings = StaticRulesGate().run(argv[1] if len(argv) > 1 else ".")
    for line in findings:
        print(line)
    print("Static rules gate: FAIL" if findings else "Static rules gate: PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
