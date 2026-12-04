#!/usr/bin/env python3
"""The pin of the proof these readings are about: read, print and check `PROOF-PIN` (the repository root). Read-only.

`PROOF-PIN` names the proof repository, the commit and the Lean toolchain that the readings and the notation table were written
against. It is exactly three lines:

    repo: <owner>/<name>
    commit: <40 lower-case hex digits>
    toolchain: leanprover/lean4:v<MAJOR>.<MINOR>.<PATCH>[-rc<N>]

usage: proof_pin.py check [--root DIR] [--proof DIR]
       proof_pin.py get {repo|commit|toolchain} [--root DIR]
       proof_pin.py --selftest
       proof_pin.py --help
`--root` is the repository that holds `PROOF-PIN` (default: the folder above `tools/`). `--proof` is a checkout of the proof.

CONTRACT (cases, prefix PP-; the cases were written before the code and are run by --selftest)
 PP-FILE      `PROOF-PIN` is a regular file (a symlink is refused, never followed) of at most 4096 bytes, in UTF-8: else `PIN-MISSING`
              (absent or cannot be read), `PIN-NOT-REGULAR`, `PIN-TOO-LARGE` or `PIN-NOT-UTF8`.
 PP-FORMAT    Exactly the keys `repo`, `commit`, `toolchain` in that order, one per line, each written `key: value` with one space, LF
              line ends and exactly one final newline. A blank, extra, missing, duplicate or comment line, or a CR: `PIN-FORMAT`.
 PP-VALUE     `repo` is `owner/name` (ASCII letters, digits, `.`, `_`, `-`; neither part is `.` or `..`); `commit` is 40 lower-case hex
              digits; `toolchain` is `leanprover/lean4:vMAJOR.MINOR.PATCH`, optionally `-rcN`. Each is a full match. Else one
              `PIN-VALUE` line per bad value.
 PP-GET       `get KEY` prints that value and a newline, only if the file passes PP-FILE, PP-FORMAT and PP-VALUE; else exit 1 with the
              same refusals and nothing on stdout.
 PP-NOTATION  `check` requires `readings/en/notation.json` under the root: its `source.commit` equals the pin commit and its
              `source.repo` equals the name part of the pin `repo`. Else `PIN-NOTATION`, one line per fault; a file that is absent, not a
              regular file (no symlink on the path is followed), over 8 MiB, not UTF-8 or not JSON, that writes a key twice in one object at
              any level (`check_notation.py` cannot read such a table either), or whose `source` is not an object, is the same code.
 PP-PROOF     With `--proof DIR`: DIR is the top of a git work tree (a folder inside another repository does not pass), else
              `PIN-PROOF-TOP` (also when git cannot be run); its HEAD equals the pin commit, else `PIN-PROOF-HEAD`. The git variables
              that point at another repository (`GIT_DIR`, `GIT_WORK_TREE` and the like) are removed before git is asked.
 PP-TOOLCHAIN With `--proof DIR`: the regular file `DIR/grh/lean-toolchain` (no symlink on the path under DIR is followed, at most 4096
              bytes), stripped of surrounding whitespace, equals the pin toolchain. Else `PIN-TOOLCHAIN`.
 PP-REFUSE    Every refusal is exactly one stderr line starting `PIN-<CODE> `; text taken from a file is escaped with repr, and a repr
              over 200 characters is cut there and marked `...(cut)`. A refusal of PROOF-PIN itself stops the run; otherwise every
              fault found is listed. Never a traceback.
 PP-USAGE     Anything else on the command line, an empty `--root` or `--proof` included, is a usage error: exit 2.

Exit codes: 0 all pass; 1 one or more refusals; 2 usage error; `--selftest`: 0 all pass, 4 any fails. A normal run does not run the
self-test first. The self-test needs `git` and no network.
LIMIT. `--proof` compares HEAD and one file; it does not check that the work tree of the proof is clean.
"""

import sys
if sys.version_info[:2] < (3, 12):
    raise SystemExit("proof_pin.py: needs Python 3.12 or newer (tested with 3.12); this is %d.%d.%d at %s" % (sys.version_info[0], sys.version_info[1], sys.version_info[2], sys.executable))

import contextlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
USAGE = "usage: proof_pin.py check [--root DIR] [--proof DIR] | get {repo|commit|toolchain} [--root DIR] | --selftest | --help"
KEYS = ("repo", "commit", "toolchain")
PIN_LIMIT = 4096
TOOLCHAIN_LIMIT = 4096
NOTATION_LIMIT = 8 * 1024 * 1024
ECHO_LIMIT = 200           # characters of the repr of a text taken from a file that a refusal line shows
_VALUES = {"repo": re.compile(r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"),
           "commit": re.compile(r"[0-9a-f]{40}"),
           "toolchain": re.compile(r"leanprover/lean4:v[0-9]+\.[0-9]+\.[0-9]+(?:-rc[0-9]+)?")}
# the variables that make git answer about a repository other than the folder it is asked in
_GIT_LOCATION = ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                 "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE")


class Refusal(Exception):
    """One refusal: `code` (without the `PIN-` prefix) and a reason that holds no unescaped text from a file."""

    def __init__(self, code, why):
        super().__init__(why)
        self.code, self.why = code, why

    def line(self):
        return "PIN-%s %s" % (self.code, self.why)


class _Unreadable(Exception):
    """A file that is not read: `kind` is `missing`, `type` or `size`."""

    def __init__(self, kind, why):
        super().__init__(why)
        self.kind, self.why = kind, why


class _Repeated(Exception):
    """A key written twice in one JSON object."""

    def __init__(self, key):
        super().__init__(key)
        self.key = key


def _shown(value):
    """The repr of a value taken from a file, cut after ECHO_LIMIT characters and marked."""
    text = repr(value)
    return text if len(text) <= ECHO_LIMIT else text[:ECHO_LIMIT] + "...(cut)"


def _unique_keys(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise _Repeated(key)
        out[key] = value
    return out


def _read_regular(base, parts, limit):
    """The bytes of the regular file base/parts..., of at most `limit` bytes. No symlink below `base` is followed."""
    path = base
    try:
        for n, part in enumerate(parts, 1):
            path = os.path.join(path, part)
            mode = os.lstat(path).st_mode
            if stat.S_ISLNK(mode):
                raise _Unreadable("type", "%r is a symlink: not read" % path)
            if n == len(parts) and not stat.S_ISREG(mode):
                raise _Unreadable("type", "%r is not a regular file" % path)
        # O_NONBLOCK: a FIFO put there after the lstat cannot make the open wait
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, "rb") as f:
            if not stat.S_ISREG(os.fstat(f.fileno()).st_mode):
                raise _Unreadable("type", "%r is not a regular file" % path)
            data = f.read(limit + 1)
    except OSError as e:
        raise _Unreadable("missing", "%r cannot be read: %s" % (path, e.strerror))
    if len(data) > limit:
        raise _Unreadable("size", "%r is over %d bytes" % (path, limit))
    return data


def valid_value(key, value):
    """Whether `value` is a good value of the key `key` of PROOF-PIN (a full match)."""
    if not _VALUES[key].fullmatch(value):
        return False
    return key != "repo" or not any(part in (".", "..") for part in value.split("/"))


def read_pin(root):
    """({key: value}, []) for a good `root`/PROOF-PIN, else (None, [Refusal, ...])."""
    try:
        data = _read_regular(root, ("PROOF-PIN",), PIN_LIMIT)
    except _Unreadable as e:
        return None, [Refusal({"missing": "MISSING", "type": "NOT-REGULAR", "size": "TOO-LARGE"}[e.kind], e.why)]
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as e:
        return None, [Refusal("NOT-UTF8", "PROOF-PIN is not UTF-8 (byte %d)" % e.start)]

    def form(why):
        return None, [Refusal("FORMAT", "PROOF-PIN " + why)]

    if "\r" in text:
        return form("holds a CR: lines end with LF only")
    if not text.endswith("\n"):
        return form("does not end with a newline")
    lines = text[:-1].split("\n")
    if len(lines) != len(KEYS):
        return form("has %d lines, not the %d lines %s" % (len(lines), len(KEYS), ", ".join(KEYS)))
    pin = {}
    for n, (key, line) in enumerate(zip(KEYS, lines), 1):
        head = key + ": "
        value = line[len(head):]
        if not line.startswith(head) or not value or value[0].isspace():
            return form("line %d is not `%s: value` with one space: %s" % (n, key, _shown(line)))
        pin[key] = value
    bad = [Refusal("VALUE", "PROOF-PIN %s: bad value %s" % (k, _shown(pin[k]))) for k in KEYS if not valid_value(k, pin[k])]
    return (None, bad) if bad else (pin, [])


def check_notation_source(root, pin):
    """The refusals of readings/en/notation.json under `root` against the pin."""
    name = "readings/en/notation.json"
    try:
        data = _read_regular(root, ("readings", "en", "notation.json"), NOTATION_LIMIT)
        table = json.loads(data.decode("utf-8"), object_pairs_hook=_unique_keys)
    except _Unreadable as e:
        return [Refusal("NOTATION", e.why)]
    except _Repeated as e:
        return [Refusal("NOTATION", "%s cannot be read: repeated key %s" % (name, _shown(e.key)))]
    except (ValueError, RecursionError) as e:        # not UTF-8, not JSON, a number too long, nested too deeply
        return [Refusal("NOTATION", "%s cannot be parsed: %s" % (name, type(e).__name__))]
    source = table.get("source") if isinstance(table, dict) else None
    if not isinstance(source, dict):
        return [Refusal("NOTATION", "%s has no object `source`" % name)]
    out = []
    for key, want in (("commit", pin["commit"]), ("repo", pin["repo"].split("/")[1])):
        got = source.get(key)
        if got != want:
            out.append(Refusal("NOTATION", "%s source.%s is %s, the pin says %r" % (name, key, _shown(got), want)))
    return out


def _rev_parse(folder, *args):
    """The output of `git -C folder rev-parse args` without its final newline; _Unreadable if git cannot answer."""
    env = {k: v for k, v in os.environ.items() if k not in _GIT_LOCATION}
    try:
        r = subprocess.run(["git", "-C", folder, "rev-parse"] + list(args), env=env, capture_output=True, timeout=60)
    except OSError as e:
        raise _Unreadable("missing", "git cannot be run: %s" % e.strerror)
    except subprocess.TimeoutExpired:
        raise _Unreadable("missing", "git did not answer in 60 seconds")
    if r.returncode != 0:
        said = r.stderr.decode("utf-8", "replace").strip().split("\n")[0]
        raise _Unreadable("missing", "git exited %d: %r" % (r.returncode, said[:300]))
    return os.fsdecode(r.stdout).removesuffix("\n")


def check_proof_head(proof, pin):
    """The refusals of the git state of the checkout `proof`."""
    try:
        top = _rev_parse(proof, "--show-toplevel")
    except _Unreadable as e:
        return [Refusal("PROOF-TOP", "%r is not the top of a git work tree: %s" % (proof, e.why))]
    if os.path.realpath(top) != os.path.realpath(proof):
        return [Refusal("PROOF-TOP", "%r is not the top of a git work tree: it lies inside %r" % (proof, top))]
    try:
        head = _rev_parse(proof, "--verify", "HEAD^{commit}")
    except _Unreadable as e:
        return [Refusal("PROOF-HEAD", "%r has no readable HEAD: %s" % (proof, e.why))]
    if head != pin["commit"]:
        return [Refusal("PROOF-HEAD", "HEAD of %r is %r, the pin says %r" % (proof, head, pin["commit"]))]
    return []


def check_toolchain(proof, pin):
    """The refusals of `proof`/grh/lean-toolchain against the pin."""
    try:
        text = _read_regular(proof, ("grh", "lean-toolchain"), TOOLCHAIN_LIMIT).decode("utf-8").strip()
    except _Unreadable as e:
        return [Refusal("TOOLCHAIN", e.why)]
    except UnicodeDecodeError:
        return [Refusal("TOOLCHAIN", "grh/lean-toolchain is not UTF-8")]
    if text != pin["toolchain"]:
        return [Refusal("TOOLCHAIN", "grh/lean-toolchain says %s, the pin says %r" % (_shown(text), pin["toolchain"]))]
    return []


def _parse_args(argv):
    """(command, key or None, {option: value}), or None for a usage error."""
    if not argv or argv[0] not in ("check", "get"):
        return None
    command, allowed = argv[0], ("--root", "--proof") if argv[0] == "check" else ("--root",)
    options, words, rest = {}, [], list(argv[1:])
    while rest:
        a = rest.pop(0)
        if a in allowed:
            if a in options or not rest or not rest[0] or rest[0].startswith("--"):
                return None
            options[a] = rest.pop(0)
        elif a.startswith("-"):
            return None
        else:
            words.append(a)
    if command == "check":
        return (command, None, options) if not words else None
    return (command, words[0], options) if len(words) == 1 and words[0] in KEYS else None


def main(argv):
    if argv == ["--help"]:
        print(USAGE)
        return 0
    parsed = _parse_args(argv)
    if parsed is None:
        print(USAGE, file=sys.stderr)
        return 2
    command, key, options = parsed
    root = options.get("--root", os.path.dirname(HERE))
    pin, refusals = read_pin(root)
    if pin is not None and command == "check":
        refusals = check_notation_source(root, pin)
        if "--proof" in options:
            refusals += check_proof_head(options["--proof"], pin) + check_toolchain(options["--proof"], pin)
    if refusals:
        for r in refusals:
            print(r.line(), file=sys.stderr)
        return 1
    print(pin[key] if command == "get" else "proof pin: ok")
    return 0


# ---------------------------------------------------------------- the self-test

_SHA = "0123456789abcdef0123456789abcdef01234567"
_OTHER = "f" * 40
_TOOLCHAIN = "leanprover/lean4:v4.35.0"
_CASES = []


def _case(cid):
    def deco(fn):
        _CASES.append((cid, fn))
        return fn
    return deco


def _eq(got, want, what):
    if got != want:
        raise AssertionError("%s: got %r, want %r" % (what, got, want))


def _true(cond, what):
    if not cond:
        raise AssertionError(what)


def _put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data if isinstance(data, bytes) else data.encode("utf-8"))


def _pin_text(repo="someone/the-proof", commit=_SHA, toolchain=_TOOLCHAIN):
    return "repo: %s\ncommit: %s\ntoolchain: %s\n" % (repo, commit, toolchain)


def _root(tmp, name="root", pin=None, notation=None, commit=_SHA):
    """A repository root with a good PROOF-PIN and notation.json; `pin` / `notation` replace a file's content."""
    d = os.path.join(tmp, name)
    _put(os.path.join(d, "PROOF-PIN"), _pin_text(commit=commit) if pin is None else pin)
    if notation is None:
        notation = json.dumps({"source": {"repo": "the-proof", "commit": commit}})
    _put(os.path.join(d, "readings", "en", "notation.json"), notation)
    return d


def _run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(argv)
    return code, out.getvalue(), err.getvalue()


def _refused(argv, codes, what):
    """Exit 1, nothing on stdout, and stderr is exactly one line per code of `codes`, in that order."""
    code, out, err = _run(argv)
    _eq(code, 1, "%s: exit (stderr %r)" % (what, err))
    _eq(out, "", "%s: stdout" % what)
    _true(err.endswith("\n"), "%s: stderr ends with a newline (%r)" % (what, err))
    lines = err[:-1].split("\n")
    _eq([l.split(" ", 1)[0] for l in lines], codes, "%s: the codes (stderr %r)" % (what, err))
    _true(all(len(l.split(" ", 1)) == 2 and l.split(" ", 1)[1] for l in lines), "%s: every line says why" % what)
    _true(err.splitlines() == lines and all(c.isprintable() for l in lines for c in l),
          "%s: one printable line each (%r)" % (what, err))
    return err


def _git(cwd, *args):
    env = {k: v for k, v in os.environ.items() if k not in _GIT_LOCATION}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    r = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"] + list(args),
                       cwd=cwd, env=env, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise AssertionError("git %s failed: %s" % (" ".join(args), r.stderr.strip()))
    return r.stdout.strip()


def _proof(tmp, name="proof", sub="", toolchain=_TOOLCHAIN + "\n"):
    """A git repository with one commit holding `<sub>/grh/lean-toolchain`; returns (the folder holding grh, HEAD)."""
    top = os.path.join(tmp, name)
    d = os.path.join(top, sub) if sub else top
    _put(os.path.join(d, "grh", "lean-toolchain"), toolchain)
    _git(top, "init", "-q")
    _git(top, "add", "-A")
    _git(top, "commit", "-q", "-m", "x")
    return d, _git(top, "rev-parse", "HEAD")


@contextlib.contextmanager
def _env(**kw):
    old = {k: os.environ.get(k) for k in kw}
    os.environ.update(kw)
    try:
        yield
    finally:
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


@_case("PP-OK")
def _t_ok(tmp):
    _eq(_run(["check", "--root", _root(tmp)]), (0, "proof pin: ok\n", ""), "a good pin and table")
    r = _root(tmp, "rc", pin=_pin_text(repo="A.b_c-1/the-proof", toolchain=_TOOLCHAIN + "-rc2"))
    _eq(_run(["check", "--root", r])[0], 0, "a release candidate toolchain and every allowed repo character")


@_case("PP-GET")
def _t_get(tmp):
    r = _root(tmp)
    for key, want in (("repo", "someone/the-proof"), ("commit", _SHA), ("toolchain", _TOOLCHAIN)):
        _eq(_run(["get", key, "--root", r]), (0, want + "\n", ""), "get %s" % key)
        _eq(_run(["get", "--root", r, key]), (0, want + "\n", ""), "get %s, option first" % key)
    bare = os.path.join(tmp, "bare")
    _put(os.path.join(bare, "PROOF-PIN"), _pin_text())
    _eq(_run(["get", "commit", "--root", bare])[:2], (0, _SHA + "\n"), "get needs PROOF-PIN only")


@_case("PP-GET-REFUSE")
def _t_get_refuse(tmp):
    # one bad value refuses every key, the good ones included
    r = _root(tmp, pin=_pin_text(commit="abc"))
    for key in KEYS:
        _refused(["get", key, "--root", r], ["PIN-VALUE"], "get %s of a pin with a bad commit" % key)
    _refused(["get", "repo", "--root", _root(tmp, "f", pin=_pin_text() + "\n")], ["PIN-FORMAT"], "get of a badly formed pin")
    _refused(["get", "repo", "--root", os.path.join(tmp, "none")], ["PIN-MISSING"], "get with no pin")


@_case("PP-FILE-MISSING")
def _t_missing(tmp):
    r = _root(tmp)
    os.remove(os.path.join(r, "PROOF-PIN"))
    _refused(["check", "--root", r], ["PIN-MISSING"], "no PROOF-PIN")
    _refused(["check", "--root", os.path.join(tmp, "nowhere")], ["PIN-MISSING"], "no root")
    f = os.path.join(tmp, "afile")
    _put(f, "x")
    _refused(["check", "--root", f], ["PIN-MISSING"], "a root that is a file")
    _refused(["check", "--root", os.path.join(tmp, "a\nb")], ["PIN-MISSING"], "a root with a newline in its name stays on one line")


@_case("PP-FILE-TYPE")
def _t_type(tmp):
    good = os.path.join(tmp, "good")
    _put(good, _pin_text())
    for name, make in (("link", lambda p: os.symlink(good, p)), ("dangling", lambda p: os.symlink(good + ".no", p)),
                       ("dir", os.mkdir), ("fifo", os.mkfifo)):
        r = _root(tmp, name)
        p = os.path.join(r, "PROOF-PIN")
        os.remove(p)
        make(p)
        _refused(["check", "--root", r], ["PIN-NOT-REGULAR"], name)
        _refused(["get", "repo", "--root", r], ["PIN-NOT-REGULAR"], "get, " + name)


@_case("PP-FILE-SIZE")
def _t_size(tmp):
    fill = 4096 - len(_pin_text(repo="o/"))
    at = _pin_text(repo="o/" + "n" * fill)
    _eq(len(at), 4096, "the fixture is exactly at the limit")
    _eq(_run(["get", "commit", "--root", _root(tmp, "at", pin=at)])[0], 0, "4096 bytes are read")
    _refused(["check", "--root", _root(tmp, "over", pin=_pin_text(repo="o/" + "n" * (fill + 1)))], ["PIN-TOO-LARGE"], "4097 bytes")


@_case("PP-FILE-UTF8")
def _t_utf8(tmp):
    _refused(["check", "--root", _root(tmp, pin=_pin_text().encode() + b"\xff")], ["PIN-NOT-UTF8"], "a byte that is not UTF-8")


@_case("PP-FORMAT")
def _t_format(tmp):
    good = _pin_text()
    a, b, c = good.rstrip("\n").split("\n")
    bad = {"empty": "", "newline only": "\n", "no final newline": good[:-1], "two final newlines": good + "\n",
           "blank first": "\n" + good, "blank between": "\n".join((a, "", b, c)) + "\n", "extra line": good + "x: y\n",
           "duplicate": "\n".join((a, b, b, c)) + "\n", "duplicate instead": "\n".join((a, a, c)) + "\n",
           "comment": "# pin\n" + good, "comment instead": "\n".join((a, "# x", c)) + "\n", "CRLF": good.replace("\n", "\r\n"),
           "CR at one end": "\n".join((a, b + "\r", c)) + "\n", "CR only": good.replace("\n", "\r"), "order": "\n".join((b, a, c)) + "\n",
           "missing": "\n".join((a, b)) + "\n", "two spaces": good.replace("repo: ", "repo:  "), "no space": good.replace("repo: ", "repo:"),
           "tab": good.replace("repo: ", "repo:\t"), "tab after space": good.replace("repo: ", "repo: \t"),
           "empty value": good.replace(a, "repo: "), "space before colon": good.replace("repo:", "repo :"),
           "indented": "  " + good, "BOM": "\ufeff" + good, "unknown key": good.replace("toolchain:", "chain:"),
           "key case": good.replace("repo:", "Repo:"), "trailing text line": good + "x"}
    for i, (name, text) in enumerate(sorted(bad.items())):
        _refused(["check", "--root", _root(tmp, "f%d" % i, pin=text)], ["PIN-FORMAT"], name)


@_case("PP-VALUE")
def _t_value(tmp):
    bad = [("repo", v) for v in ("name", "a/b/c", "/b", "a/", "./b", "../b", "a/.", "a/..", "a b/c", "a/b ", "a/b#", "é/b",
                                 "https://x/a/b")]
    bad += [("commit", v) for v in (_SHA[:-1], _SHA + "0", _SHA.upper(), "g" * 40, _SHA + " ", "HEAD")]
    bad += [("toolchain", v) for v in ("leanprover/lean4:v4.35", "leanprover/lean4:4.35.0", "leanprover/lean4:v4.35.0-rc",
                                       "leanprover/lean4:v4.35.0-rc1x", "leanprover/lean4:v4.35.0 ", "lean4:v4.35.0",
                                       "leanprover/lean4:v4.35.0.1", "leanprover/lean4:v٤.35.0", "leanprover/lean4:stable")]
    for i, (key, v) in enumerate(bad):
        r = _root(tmp, "v%d" % i, pin=_pin_text(**{key: v}))
        err = _refused(["check", "--root", r], ["PIN-VALUE"], "%s = %r" % (key, v))
        _true(key in err and repr(v) in err, "the line names the key and the escaped value (%r)" % err)
    _refused(["check", "--root", _root(tmp, "all", pin=_pin_text("x", "y", "z"))], ["PIN-VALUE"] * 3, "three bad values, three lines")


@_case("PP-FULLMATCH")
def _t_fullmatch(tmp):
    for key, v in (("repo", "a/b"), ("commit", _SHA), ("toolchain", _TOOLCHAIN), ("toolchain", _TOOLCHAIN + "-rc10")):
        _eq(valid_value(key, v), True, "%s %r" % (key, v))
        _eq(valid_value(key, v + "\n"), False, "%s with a trailing newline" % key)
        _eq(valid_value(key, "\n" + v), False, "%s with a leading newline" % key)


@_case("PP-ESCAPE")
def _t_escape(tmp):
    for i, ch in enumerate(("\x1b", "\u2028", "\x0b", "\x00", "\x85")):
        v = "a/b" + ch + "PIN-FORGED x"
        err = _refused(["check", "--root", _root(tmp, "e%d" % i, pin=_pin_text(repo=v))], ["PIN-VALUE"], "a control character %r" % ch)
        _true(repr(v) in err and ch not in err[:-1], "escaped (%r)" % err)


@_case("PP-NOTATION-MISMATCH")
def _t_notation(tmp):
    def table(**source):
        return json.dumps({"source": source})
    for name, text, n in (("commit", table(repo="the-proof", commit=_OTHER), 1), ("repo", table(repo="other", commit=_SHA), 1),
                          ("full repo", table(repo="someone/the-proof", commit=_SHA), 1), ("both", table(repo="x", commit=_OTHER), 2),
                          ("no commit", table(repo="the-proof"), 1), ("no repo", table(commit=_SHA), 1),
                          ("commit not a string", table(repo="the-proof", commit=7), 1),
                          ("commit with newline", table(repo="the-proof", commit=_SHA + "\n"), 1)):
        _refused(["check", "--root", _root(tmp, "n-" + name, notation=text)], ["PIN-NOTATION"] * n, name)
    forged = "x\nPIN-FORGED y\ud800"
    err = _refused(["check", "--root", _root(tmp, "forge", notation=table(repo=forged, commit=_SHA))], ["PIN-NOTATION"], "forged line")
    _true(repr(forged) in err, "escaped (%r)" % err)


@_case("PP-NOTATION-UNREADABLE")
def _t_notation_bad(tmp):
    bad = {"bad JSON": "{", "empty": "", "list": "[1]", "string": '"x"', "no source": "{}", "source a string": '{"source": "x"}',
           "source a list": '{"source": []}', "source null": '{"source": null}', "not UTF-8": b'{"source": "\xff"}',
           "deep": "[" * 100000 + "]" * 100000, "huge number": '{"source": %s}' % ("9" * 10000),
           "too large": '{"source": {"repo": "the-proof", "commit": "%s"}}' % _SHA + " " * (8 * 1024 * 1024)}
    for i, (name, text) in enumerate(sorted(bad.items())):
        _refused(["check", "--root", _root(tmp, "u%d" % i, notation=text)], ["PIN-NOTATION"], name)
    good = os.path.join(_root(tmp, "g"), "readings", "en", "notation.json")
    for name, make in (("absent", lambda p: None), ("link", lambda p: os.symlink(good, p)), ("dir", os.mkdir), ("fifo", os.mkfifo)):
        r = _root(tmp, "t-" + name)
        p = os.path.join(r, "readings", "en", "notation.json")
        os.remove(p)
        make(p)
        _refused(["check", "--root", r], ["PIN-NOTATION"], name)
    r = _root(tmp, "linkdir")
    shutil.rmtree(os.path.join(r, "readings"))
    os.symlink(os.path.join(tmp, "g", "readings"), os.path.join(r, "readings"))
    _refused(["check", "--root", r], ["PIN-NOTATION"], "a symlinked folder on the path")


@_case("PP-NOTATION-REPEATED")
def _t_notation_repeated(tmp):
    # every table here would pass if the last of the repeated keys silently won
    good = '"source": {"repo": "the-proof", "commit": "%s"}' % _SHA
    bad = {"source twice": '{"source": {}, %s}' % good,
           "commit twice": '{"source": {"repo": "the-proof", "commit": "%s", "commit": "%s"}}' % (_OTHER, _SHA),
           "deep": '{%s, "concepts": [{"a": {"id": 1, "id": 1}}]}' % good,
           "another key": '{"rules": [], "rules": [], %s}' % good}
    for i, (name, text) in enumerate(sorted(bad.items())):
        err = _refused(["check", "--root", _root(tmp, "d%d" % i, notation=text)], ["PIN-NOTATION"], name)
        _true("repeated key" in err, "%s: the line says why (%r)" % (name, err))
    forged = "k\nPIN-FORGED y"
    text = '{%s, %s: 1, %s: 2}' % (good, json.dumps(forged), json.dumps(forged))
    err = _refused(["check", "--root", _root(tmp, "forge", notation=text)], ["PIN-NOTATION"], "a forged line in a key")
    _true(repr(forged) in err, "escaped (%r)" % err)


@_case("PP-ECHO-BOUND")
def _t_echo(tmp):
    def cut(argv, code, value, what):
        err = _refused(argv, [code], what)
        shown = repr(value)
        _true(shown[:200] + "...(cut)" in err, "%s: the first 200 characters of the repr, marked cut (%r)" % (what, err[:600]))
        _true(shown[:201] not in err and len(err) < 400, "%s: no more than that (%d characters)" % (what, len(err)))

    long = "x" * 3000
    cut(["get", "repo", "--root", _root(tmp, "v", pin=_pin_text(repo=long))], "PIN-VALUE", long, "a bad value")
    line = "repo:  " + long
    cut(["check", "--root", _root(tmp, "f", pin=_pin_text().replace("repo: someone/the-proof", line))], "PIN-FORMAT", line,
        "a badly formed line")
    table = json.dumps({"source": {"repo": long, "commit": _SHA}})
    cut(["check", "--root", _root(tmp, "n", notation=table)], "PIN-NOTATION", long, "a notation value")
    nest = [[long]]
    table = json.dumps({"source": {"repo": "the-proof", "commit": nest}})
    cut(["check", "--root", _root(tmp, "l", notation=table)], "PIN-NOTATION", nest, "a notation value that is not a string")
    table = '{"%s": 1, "%s": 2}' % (long, long)
    cut(["check", "--root", _root(tmp, "k", notation=table)], "PIN-NOTATION", long, "a repeated key")
    d, head = _proof(tmp, toolchain=long)
    cut(["check", "--root", _root(tmp, "t", commit=head), "--proof", d], "PIN-TOOLCHAIN", long, "a toolchain file")
    # the boundary: a repr of exactly 200 characters is whole, one more is cut
    whole = "y" * 198
    err = _refused(["get", "repo", "--root", _root(tmp, "w", pin=_pin_text(repo=whole))], ["PIN-VALUE"], "200 characters")
    _true(repr(whole) in err and "(cut)" not in err, "a repr of 200 characters is not cut (%r)" % err)
    cut(["get", "repo", "--root", _root(tmp, "o", pin=_pin_text(repo=whole + "y"))], "PIN-VALUE", whole + "y", "201 characters")


@_case("PP-PROOF-OK")
def _t_proof_ok(tmp):
    d, head = _proof(tmp, toolchain="  \n" + _TOOLCHAIN + " \n\n")
    r = _root(tmp, commit=head)
    _eq(_run(["check", "--root", r, "--proof", d]), (0, "proof pin: ok\n", ""), "a checkout at the pin")
    _eq(_run(["check", "--proof", d + os.sep, "--root", r])[0], 0, "a trailing slash, options in either order")


@_case("PP-PROOF-HEAD")
def _t_proof_head(tmp):
    d, head = _proof(tmp)
    err = _refused(["check", "--root", _root(tmp), "--proof", d], ["PIN-PROOF-HEAD"], "another commit")
    _true(head in err and _SHA in err, "both commits are named (%r)" % err)
    near = head[:-1] + ("1" if head[-1] == "0" else "0")
    _refused(["check", "--root", _root(tmp, "near", commit=near), "--proof", d], ["PIN-PROOF-HEAD"],
             "a pin that differs from HEAD in its last digit only")
    empty = os.path.join(tmp, "unborn")
    _put(os.path.join(empty, "grh", "lean-toolchain"), _TOOLCHAIN)
    _git(empty, "init", "-q")
    _refused(["check", "--root", _root(tmp, "r2"), "--proof", empty], ["PIN-PROOF-HEAD"], "a repository with no commit")


@_case("PP-PROOF-TOP")
def _t_proof_top(tmp):
    inner, head = _proof(tmp, "outer", sub="sub")
    r = _root(tmp, commit=head)
    _refused(["check", "--root", r, "--proof", inner], ["PIN-PROOF-TOP"], "a plain folder inside a repository at the pin")
    plain = os.path.join(tmp, "plain")
    _put(os.path.join(plain, "grh", "lean-toolchain"), _TOOLCHAIN)
    with _env(GIT_CEILING_DIRECTORIES=tmp):
        _refused(["check", "--root", r, "--proof", plain], ["PIN-PROOF-TOP"], "a folder in no repository")
    _refused(["check", "--root", r, "--proof", os.path.join(inner, "..", ".git")], ["PIN-PROOF-TOP", "PIN-TOOLCHAIN"], "the .git folder")
    _refused(["check", "--root", r, "--proof", os.path.join(tmp, "nowhere")], ["PIN-PROOF-TOP", "PIN-TOOLCHAIN"], "no folder")


@_case("PP-PROOF-GITENV")
def _t_gitenv(tmp):
    d, head = _proof(tmp)
    r = _root(tmp, commit=head)
    plain = os.path.join(tmp, "plain")
    _put(os.path.join(plain, "grh", "lean-toolchain"), _TOOLCHAIN)
    with _env(GIT_DIR=os.path.join(d, ".git"), GIT_CEILING_DIRECTORIES=tmp):
        _refused(["check", "--root", r, "--proof", plain], ["PIN-PROOF-TOP"], "GIT_DIR does not lend a plain folder a repository")
    with _env(GIT_DIR=os.path.join(tmp, "nowhere"), GIT_WORK_TREE=plain):
        _eq(_run(["check", "--root", r, "--proof", d])[0], 0, "stray git variables do not refuse a good checkout")


@_case("PP-PROOF-NOGIT")
def _t_nogit(tmp):
    d, head = _proof(tmp)
    r = _root(tmp, commit=head)
    nothing = os.path.join(tmp, "nothing")
    os.mkdir(nothing)
    with _env(PATH=nothing):
        err = _refused(["check", "--root", r, "--proof", d], ["PIN-PROOF-TOP"], "git absent")
    _true("git" in err, "the line names git")


@_case("PP-TOOLCHAIN")
def _t_toolchain(tmp):
    d, head = _proof(tmp)
    r = _root(tmp, commit=head)
    f = os.path.join(d, "grh", "lean-toolchain")
    for name, data in (("another version", "leanprover/lean4:v4.34.0\n"), ("empty", ""), ("two lines", _TOOLCHAIN + "\nx\n"),
                       ("not UTF-8", b"\xff"), ("too large", _TOOLCHAIN + " " * 4096), ("forged", "x\nPIN-FORGED y")):
        _put(f, data)
        _refused(["check", "--root", r, "--proof", d], ["PIN-TOOLCHAIN"], name)
    good = os.path.join(tmp, "good-toolchain")
    _put(good, _TOOLCHAIN)
    for name, make in (("absent", lambda p: None), ("link", lambda p: os.symlink(good, p)), ("dir", os.mkdir), ("fifo", os.mkfifo)):
        os.remove(f)
        make(f)
        _refused(["check", "--root", r, "--proof", d], ["PIN-TOOLCHAIN"], name)
        if os.path.isdir(f) and not os.path.islink(f):
            os.rmdir(f)
        elif os.path.lexists(f):
            os.remove(f)
        _put(f, _TOOLCHAIN)
    os.rename(os.path.join(d, "grh"), os.path.join(tmp, "moved"))
    os.symlink(os.path.join(tmp, "moved"), os.path.join(d, "grh"))
    _refused(["check", "--root", r, "--proof", d], ["PIN-TOOLCHAIN"], "grh is a symlink")


@_case("PP-ALL-LISTED")
def _t_all(tmp):
    d, _head = _proof(tmp, toolchain="leanprover/lean4:v4.34.0\n")
    r = _root(tmp, notation=json.dumps({"source": {"repo": "x", "commit": _SHA}}))
    _refused(["check", "--root", r, "--proof", d], ["PIN-NOTATION", "PIN-PROOF-HEAD", "PIN-TOOLCHAIN"], "every fault is listed")


@_case("PP-USAGE")
def _t_usage(tmp):
    r = _root(tmp)
    for argv in ([], ["bogus"], ["get"], ["get", "bogus"], ["get", "repo", "commit"], ["check", "x"], ["check", "--root"],
                 ["check", "--root", ""], ["check", "--proof", ""], ["check", "--proof"], ["check", "--root", r, "--root", r],
                 ["check", "--proo", r], ["get", "repo", "--proof", r], ["--selftest", "x"], ["--help", "x"], ["check", "--root=" + r]):
        code, out, err = _run(argv)
        _eq((code, out), (2, ""), "%r (stderr %r)" % (argv, err))
        _true(err.startswith("usage: ") and err.count("\n") == 1, "%r: one usage line (%r)" % (argv, err))


@_case("PP-HELP")
def _t_help(tmp):
    code, out, err = _run(["--help"])
    _eq((code, err), (0, ""), "--help")
    _true(out.startswith("usage: ") and out.count("\n") == 1, "one usage line (%r)" % out)


@_case("PP-COMMAND")
def _t_command(tmp):
    r = _root(tmp)
    tool = os.path.join(r, "tools", "proof_pin.py")
    with open(os.path.abspath(__file__), "rb") as f:
        source = f.read()
    _put(tool, source)
    for argv, want in ((["get", "commit"], (0, _SHA + "\n", "")), (["check"], (0, "proof pin: ok\n", ""))):
        p = subprocess.run([sys.executable, "-I", "-B", tool] + argv, cwd=tmp, capture_output=True, text=True, timeout=60)
        _eq((p.returncode, p.stdout, p.stderr), want, "the default root is the folder above tools/ (%r)" % argv)
    os.remove(os.path.join(r, "PROOF-PIN"))
    p = subprocess.run([sys.executable, "-I", "-B", tool, "check"], cwd=tmp, capture_output=True, text=True, timeout=60)
    _true(p.returncode == 1 and p.stderr.startswith("PIN-MISSING ") and p.stderr.count("\n") == 1, "exit status 1 (%r)" % p.stderr)
    body = source.decode("utf-8").split('"""', 2)[2].lstrip("\n")
    _true(body.startswith('import sys\nif sys.version_info[:2] < (3, 12):\n    raise SystemExit("proof_pin.py: needs Python 3.12'),
          "the guard is the first statement after the docstring")


def selftest():
    failed = 0
    for cid, fn in _CASES:
        with tempfile.TemporaryDirectory(prefix="proof-pin-selftest-") as tmp:
            try:
                fn(tmp)
            except Exception as e:      # an AssertionError, or any error of the code under test: the case fails, the run goes on
                failed += 1
                print("CASE %s FAIL %s: %s" % (cid, type(e).__name__, ascii(str(e))[:600]))
    print("SELFTEST FAIL" if failed else "SELFTEST PASS (%d cases)" % len(_CASES))
    return 4 if failed else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    sys.exit(main(sys.argv[1:]))
