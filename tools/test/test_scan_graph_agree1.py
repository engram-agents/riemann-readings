#!/usr/bin/env python3
"""Contract tests for self-test case AGREE1 of tools/scan_graph.py.

AGREE1 is skipped when `import_closure.py` is not beside scan_graph.py, which is the normal state of this
repository. Each cell copies scan_graph.py into a fresh temporary folder, with or without a stub
`import_closure.py`, and runs `--selftest` on the copy from a different, separate working directory, so the
case is shown to run and to be able to fail, and to look beside the script rather than where it is run from.
"""
import sys
if sys.version_info[:2] < (3, 12):
    raise SystemExit("test_scan_graph_agree1.py: needs Python 3.12 or newer")
import shutil, subprocess, tempfile
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "scan_graph.py"
SKIP_LINE = "CASE AGREE1 SKIP import_closure.py is not in the folder of scan_graph.py"
FAIL_EXIT = 4

# A small closure over the planted tree: follows `import` lines outside block comments to files that exist.
# It appends the entry it was asked for to the marker file, so a cell can tell that it was called.
STUB = r'''import os, re

def closure(root, entry):
    with open(MARKER, "a", encoding="utf-8") as f:
        f.write(entry + "\n")
    seen, stack = set(), [entry]
    while stack:
        mod = stack.pop()
        path = os.path.join(root, *mod.split(".")) + ".lean"
        if mod in seen or not os.path.isfile(path):
            continue
        seen.add(mod)
        with open(path, encoding="utf-8") as f:
            text = re.sub(r"/-.*?-/", "", f.read(), flags=re.S)
        stack += re.findall(r"^import (\S+)$", text, flags=re.M)
    return RESULT(seen), {}
'''


def ok(value, message):
    if not value:
        raise AssertionError(message)


def run_cell(stub_tail=None, decoy_in_cwd=False, raw_stub=None):
    """Run `--selftest` on a fresh copy; `stub_tail` is the definition of RESULT, None for no stub.
    `raw_stub` is instead the whole source of the stub. The working directory is not the script's folder;
    `decoy_in_cwd` puts an `import_closure.py` there.
    Returns (exit status, stdout lines, marker lines, all output for messages)."""
    with tempfile.TemporaryDirectory() as d:
        folder = Path(d) / "tools"
        folder.mkdir()
        shutil.copyfile(TOOL, folder / TOOL.name)
        cwd = Path(d) / "elsewhere"
        cwd.mkdir()
        if decoy_in_cwd:
            (cwd / "import_closure.py").write_text('raise RuntimeError("decoy imported")\n', encoding="utf-8")
        marker = Path(d) / "called"
        if stub_tail is not None:
            source = f"MARKER = {str(marker)!r}\n{stub_tail}\n{STUB}"
            (folder / "import_closure.py").write_text(source, encoding="utf-8")
        if raw_stub is not None:
            (folder / "import_closure.py").write_text(raw_stub, encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", "-B", str(folder / TOOL.name), "--selftest"],
                           cwd=cwd, capture_output=True, text=True, timeout=120)
        calls = marker.read_text(encoding="utf-8").splitlines() if marker.exists() else []
    return r.returncode, r.stdout.splitlines(), calls, f"exit {r.returncode}\n{r.stdout}{r.stderr}"


def agree1(lines):
    """(index, line) of every `CASE AGREE1` line."""
    return [(i, ln) for i, ln in enumerate(lines) if ln.startswith("CASE AGREE1 ")]


def absent_is_skipped():
    rc, lines, _calls, out = run_cell()
    ok(rc == 0, out)
    ok([ln for _i, ln in agree1(lines)] == [SKIP_LINE], out)


def decoy_in_cwd_is_skipped():
    rc, lines, _calls, out = run_cell(decoy_in_cwd=True)
    ok(rc == 0, out)
    ok([ln for _i, ln in agree1(lines)] == [SKIP_LINE], out)


def present_runs_and_passes():
    rc, lines, calls, out = run_cell("RESULT = lambda seen: seen", decoy_in_cwd=True)
    ok(rc == 0, out)
    found = agree1(lines)
    ok(len(found) == 1 and found[0][1].startswith("CASE AGREE1 PASS "), out)
    ok(calls == ["Entry"], (calls, out))
    ok(lines[-1].startswith("SELFTEST PASS"), out)


def expect_failure(detail_parts, expected_calls=("Entry",), **stub):
    rc, lines, calls, out = run_cell(**stub)
    ok(rc == FAIL_EXIT, out)
    ok(calls == list(expected_calls), (calls, out))
    failed = [ln for ln in lines if ln.startswith("CASE ") and ln.split(" ")[2] == "FAIL"]
    found = agree1(lines)
    ok(len(found) == 1 and failed == [found[0][1]], out)
    detail = lines[found[0][0] + 1]
    ok(detail.startswith("  detail: ") and all(p in detail for p in detail_parts), (detail_parts, out))
    ok(lines[-1] == "SELFTEST FAIL", out)


def extra_module_fails():
    expect_failure(["import_closure ['A', 'B', 'C', 'Entry', 'Hidden']"],
                   stub_tail='RESULT = lambda seen: seen | {"Hidden"}')


def missing_module_fails():
    expect_failure(["import_closure ['A', 'B', 'Entry']"], stub_tail='RESULT = lambda seen: seen - {"C"}')


def raising_closure_fails():
    expect_failure(["RuntimeError: stub closure raised"],
                   stub_tail='def RESULT(seen):\n    raise RuntimeError("stub closure raised")')


def failing_import_fails():
    expect_failure(["ModuleNotFoundError: No module named 'no_such_module_for_this_cell'"], expected_calls=(),
                   raw_stub="import no_such_module_for_this_cell\n")


def main():
    cells = [absent_is_skipped, decoy_in_cwd_is_skipped, present_runs_and_passes, extra_module_fails, missing_module_fails,
             raising_closure_fails, failing_import_fails]
    failed = 0
    for cell in cells:
        try:
            cell()
        except Exception as e:
            failed += 1
            print(f"FAIL {cell.__name__}: {type(e).__name__}: {e}")
    if failed:
        return 1
    print(f"PASS test_scan_graph_agree1 ({len(cells)} cells)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
