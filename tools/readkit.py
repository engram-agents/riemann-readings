#!/usr/bin/env python3
"""readkit: everything a reader needs to write a layered reading of one Lean declaration of the `grh-lean` release, and a skeleton in the exact reading format.

For one declaration (a "star" of the atlas sky) the reader needs its doc-string and statement, its proof with line numbers, the
declarations its proof uses DIRECTLY with their doc-strings and full names, and a file in the layered-reading format
(`tools/check_layered_readings.py`). Assembling this by hand took about six rounds of grep per declaration. Pure Python standard
library and the repository's own `tools/`: no Node, no network. Read-only on the atlas folder and on the Lean source.

Data. PUB is the atlas `pub` folder: `stars.json` (`names`: Lean full names, index = star; `display`: display names, same length;
a name may carry a Lean private prefix `_private.<Module path>.0.`, which a lookup by the public name strips), `lean/NNN.json`
(300 records per block, star i in block i // 300 at position i % 300; a record is `[file, first_line, statement_last_line, text, int]`,
`text` = doc-string + statement; the proof window starts at `statement_last_line + 1`; that line is computed by the atlas builder, `build_lean.py`, with its depth-0 rule, and readkit does not recompute it) and the edge store `edges/` (format `EDG1`:
`edges/header.json` and `edges/edges-NNN.bin.b64.txt`; per star a `rests` list and a `usedBy` list of `[star, flag]`, flag a BIT
FIELD: 1 = used in the statement, 2 = used in the proof, 3 = both). SRC is the Lean source (`grh/src`): the files the records name.

usage: readkit.py kit NAME --pub DIR --src DIR [--out DIR] [--repo DIR]
                                                             print the star, its proof window (numbered), the proof steps the
                                                             skeleton will use, the declarations the proof uses with their
                                                             doc-strings, the notation (definitions), who uses it; and write
                                                             DIR/NAME.md (default DIR: drafts) as a skeleton: every free text is TODO
       readkit.py check FILE.md --pub DIR [--repo DIR]       the repository checker on one reading, then refuse any TODO left
       readkit.py doc NAME [NAME ...] --pub DIR              display name, file:first-last and the whole doc-string of each star
       readkit.py cite FILE PATTERN [--src DIR] [--regex]    print `FILE:LINE: TEXT` for every line of FILE holding PATTERN (a literal
                                                             substring; a Python regex with --regex), then `N matches`; exit 1 on none
       readkit.py check-cites DRAFT --src DIR                check every cite of a draft (`path.lean:N`, `path.lean:N-M`, `Stem N`): the line
                                                             exists and holds the words in the marker after the cite (see RK-CHECKCITES)
       readkit.py --selftest
       readkit.py --help
NAME is a Lean full name, the public name of a `_private` declaration, or a star index (digits). Exit 0 done; 1 a refusal (an
unknown name, a refused or unfinished reading, an existing skeleton); 2 usage error, data that cannot be read, or a repository checker
that is not found or cannot be loaded; 3 `check-cites` found no cite in the draft (`0 cites`; no other command exits 3); 4 the self-test failed.
--repo DIR (or the environment variable READKIT_REPO; the option wins) names the repository root whose `tools/check_layered_readings.py`
is loaded by `kit` and `check`; the default is the file beside this one.

CONTRACT (cases, prefix RK-; the cases were written before the code and are run by --selftest)
 RK-REPO      `--repo DIR` / `READKIT_REPO` name the repository root whose `tools/check_layered_readings.py` `kit` and `check` load (default: the
              file beside this one). A checker that is missing is refused BEFORE anything is read or printed: one line on stderr naming the path
              tried, exit 2, never a traceback; a checker that cannot be loaded, crashes, or returns anything but a 2-tuple `(refusals, report)` of two
              iterables is the same one line (exit 2, no skeleton written). An empty `--repo`, or one naming a file, is one line, exit 2.
 RK-EDGE      The decoder returns, for a star, exactly the `rests` and `usedBy` lists that the atlas decoder `rests.js` returns, flags
              included; an error is one of `range` (the index is not an integer in [0, star_file_nodes)), `load` (a file is missing or
              unreadable) and `format` (the header or a block does not match the format), never a partial list, never an exception.
              The self-test writes a SMALL edge store by hand from known lists and checks the round trip, each error kind, and a block
              whose decoded length disagrees with the header.
 RK-NAME      Lookup by full name, by the public name of a `_private` declaration, and by star index. An unknown name is reported,
              never guessed (no fuzzy match, no suffix match); a public name shared by two stars is reported as ambiguous.
 RK-USES      `kit` lists as USES only the entries with the proof bit (flag & 2). Among them a DEFINITION (the first keyword after the
              doc-string in the record's text is def, abbrev, structure, class, instance, inductive or opaque, after attributes and
              modifiers) goes to a separate NOTATION list, not to USES. A display name such as `Definition 1.2.3` also marks a definition.
 RK-STEPS     The skeleton's steps cover the proof window [a, b] with contiguous, non-overlapping line ranges. With two or more comment
              lines starting a top-level block at the proof's base indent, a step starts only at such a comment (a first uncommented tactic
              line before the first comment starts step 1); otherwise a step starts at each top-level tactic line, with comment lines
              attached to the line they precede. At most 12 steps: the neighbouring pair with the smallest combined span is merged until 12 remain.
 RK-SKELETON  The written skeleton has the four headings in order, one Uses line `- TODO <label>: TODO {lean <full name>}` per USES entry
              (label = the bold title of the doc-string if any, else the last name component), one step per range with `{lean lines a-b}`,
              TODO in About and Not opened; it passes `check_layered_readings.check_reading` with NO refusal. It is never written over an
              existing file (refuse, exit 1, file untouched).
 RK-CHECK     `check` reads the reading first (missing or not UTF-8: `readkit: cannot read: ...`, exit 2, the checker not called), runs
              `check_layered_readings.check_reading` on the one file (its refusals keep exit 1), then refuses (exit 1, one line)
              if any line contains TODO. Name resolution is ADVISORY, never a refusal, because the authority is the host build
              (`build_layered_readings.py`, rule N: every `{lean Name}` a full qualified name of the compiled index, which includes names
              outside this development such as Mathlib's): one line per `{lean NAME}` (not `{lean lines ...}`) that is not a star of PUB, in two
              groups, `not a star of the sky` for names starting `New.` and `outside the development (Mathlib or other)` for the rest, each
              with up to 3 `did you mean` star names whose full name ends with `.` + the written name (sorted), and a final line saying the host
              build decides. The statement id (the file stem) not being a star IS a refusal.
 RK-LETTER    `kit` prints one FREE LETTER line, the fixed text FREE_LETTER, as its last block after USED BY: a letter new to a reading is
              checked against the notation table, the reading's own code spans and the Lean source (a letter can pass the first two and
              still be a field of the data, such as `D.r`).
 RK-DOC       `doc` prints, per name, the display name, `file:first-last` and the whole doc-string; a name that is not a star prints
              `NOT A STAR` and the exit status is 1.
 RK-READONLY  Nothing is ever written under --pub or --src (an --out folder inside either is refused); the self-test hashes a fixture
              folder before and after.
 RK-FLOOR     The Python 3.12 version guard is the first statement of this file after the docstring, and `--help` prints the usage and
              writes nothing.
 RK-TERM      A star whose whole proof is a term on the statement's own last line (`theorem t : P := foo x`, no indented lines after it)
              gets a kit: when no proof lines follow `statement_last_line` and that line holds a top-level `:=` with non-empty text after it,
              the proof window is that one line. PROOF prints the WHOLE line with its number (not only the text after `:=`), the single
              skeleton step cites `{lean lines N-N}` with that line, USES is computed from the edges as for any star, and the kit exits 0.
              A statement with no proof lines and no such `:=` (a `:=` at the end of the line, only a comment after it, an axiom) is still
              refused in one line, exit 1, no skeleton. The `:=` is the FIRST one at bracket depth 0 ( ) [ ] { } ⟨ ⟩, outside a `--` comment
              and a string, whose text before it (since the previous `:=`) holds no `let`. LIMIT: this is a one-line reimplementation, not
              the atlas builder's rule (`build_lean.py` is not read), so `have`/`fun`/`match` forms and a `:=` inside a multi-line bracket
              opened on an earlier line are not modelled; a bare `by`/`do` after `:=` with no indented lines counts as a one-line term.
              A `:=` followed only by a block comment `/- ... -/` (or `--` comment) is empty; a `:=` or `--` inside a string is not one (the
              escape `\\"` is honoured); a block comment that starts before the `:=`, or spans lines, is not modelled.
 RK-CITE      `cite FILE PATTERN [--src DIR] [--regex]` makes a cite copy-pasteable. (C1) FILE is read (a relative FILE is taken under --src when
              given); PATTERN is a LITERAL substring, a Python regex searched per line only with --regex. (C2) Per matching line it prints exactly
              `FILE:LINE: TEXT` (FILE as typed, LINE 1-based, TEXT with trailing whitespace removed and the indent kept), then `N matches`
              (`1 match`); exit 0. (C3) No match: `0 matches`, exit 1, never silent, never 0. (C4) A missing, unreadable, non-UTF-8 or directory
              FILE, a bad --regex, a missing PATTERN: one stderr line starting `readkit: `, exit 2, no traceback, nothing on stdout. (C5) Read-only.
              Cases: RK-CITE-MATCH (C1 C2), RK-CITE-LITERAL (C1), RK-CITE-ZERO (C3), RK-CITE-ERR (C4), RK-CITE-READONLY (C5).
 RK-CHECKCITES `check-cites DRAFT --src DIR` checks the cites of a draft against the source. MARKER: the module constants MARK_OPEN and
              MARK_CLOSE, by default `«` and `»`; a draft marks the words of a cite with them, and nothing else is a word.
              (C6') A cite is FORM A, the regex `(?<![\\w/.-])([\\w][\\w./-]*\\.lean):(\\d+)(?:-(\\d+))?`, or FORM B, `Stem N` or `Stem N-M`: a token
              of `[\\w.]+` not preceded by a word, `/`, `.` or `-` character, one space, then digits (optionally `-digits`) not followed by a word
              character, nor by `.` or `-` and a digit (FORM B is stricter than FORM A at the digits boundary: `FooBar 2024-05-01`, `FooBar 12abc`,
              `FooBar 1.5` and `FooBar 12_3` are prose; `FooBar 12.`, `FooBar 12,`, `FooBar 12)` and `FooBar 12-14.` are cites), where Stem is the name of a
              file `Stem.lean` found by walking --src at any depth (files only; a symlinked directory is not followed and a directory whose name
              starts with `.`, such as `.lake` or `.git`, is not entered; the stem is matched
              whole and case-sensitive, so `Algebra.IsUnramifiedAt 80` needs `Algebra.IsUnramifiedAt.lean`, and a namespace word that is no file
              stem is no cite). FORM B is a cite ONLY when exactly one `Stem.lean` exists under --src; with two or more it is a cite that FAILs
              `ambiguous stem (K files)` (K the count; the block header is the cite as written); with none it is NOT a cite, so `Lemma 5`, `at 80`,
              `line 12`, `Theorem 3` are prose. FORM B applies only to a stem that is not a single plain word, PLAIN being `[A-Z]?[a-z]*` (an optional
              initial capital, then lowercase letters only: `Sum`, `Theorem`, `Main`, `a`; `PELDataExistence`, `Foo2`, `My_File`, `NT` and a dotted
              stem are not plain); a plain stem is never a FORM B cite, not even an ambiguous one (plainness is decided before the files are
              counted), so `Main 2` is prose whatever files exist. A file with a plain stem is cited by its path form: `Sum.lean:577 «x»`. A FORM B match that overlaps a FORM A cite is no cite of its own (FORM A wins, one cite is counted: `X1 5.lean:7` is the one cite `5.lean:7` even when `X1.lean` exists). The block header of a FORM B cite is the file's path relative to --src: `sub/FooBar.lean:12`. A bare
              `line N` is never a cite; cites are taken per draft line, in order.
              (C7') WORDS of a cite are ONLY the text inside a marker pair that follows the cite directly, with at most one space between:
              `Stem 684 «chart_over»` or `a/B.lean:12 «x»`. Several markers in a row after one cite (each with at most one space before it) all
              belong to it. Backtick spans and double-quoted spans are not words, anywhere. A marker that does not directly follow a cite belongs to
              no cite; the marker after a later cite on the same line belongs only to that later cite. Both sides whitespace-collapsed,
              case-sensitive substring; for N-M the words may be on any line N..M. An empty or whitespace-only marker is not a word: a cite whose
              only markers are such is `unchecked`. A marker opened and never closed on the draft line makes that cite `FAIL unclosed marker`
              (after the file and line checks, before the words).
              (C8') Per cite a block `DRAFTLINE: PATH:N` (or `PATH:N-M`), `  source: <line N collapsed>` (a range: lines joined by ` | `), one
              `  words: <text>` per marker, then `  ok`, `  FAIL <reason>` or `  unchecked (no marker)`.
              (C9) FAIL reasons, first words exact:
              `no such file`; `line N beyond end (file has L lines)` (line 0 is `line 0 beyond end`; a line number of more than 18 digits is
              beyond the end of any file and is printed as written); `bad range N-M` (M < N); `path outside --src` (the path resolved through
              symlinks escapes --src, a symlink that stays inside is read; checked BEFORE reading); `unreadable` (non-UTF-8, a directory);
              `words not on line N; found on line X` (X the nearest line in the whole file holding the words, ties to the lower, both numbers
              named; for a range N-M the distance is 0 inside it, else to the nearer edge); `words not on line N; not found in file`; with
              several markers any one off the cited line(s) fails the cite and the reason names it. A cite inside a fenced code block counts like
              any other.
              (C10') Last line `K cites, F failed, U unchecked` (`1 cites` for one, not pluralised), or exactly `0 cites` for K = 0, with exit 3
              (never a pass, and 3 is used for nothing else in readkit); exit 0 when K >= 1 and F = 0, 1 when F >= 1,
              2 for an unreadable or missing DRAFT, a missing or non-directory --src or a missing argument (one `readkit: ` stderr line, nothing on
              stdout). (C11) Read-only.
              Cases: RK-CC-PARSE (C6'), RK-CC-WORDS (C7'), RK-CC-BLOCK (C8'), RK-CC-FAIL (C9), RK-CC-NEAREST (C9), RK-CC-SPANS (C9), RK-CC-LINES (C7' C9),
              RK-CC-FINAL (C10'), RK-CC-ERR (C10'), RK-CC-READONLY (C11),
              RK-CC-BIGNUM (C9, a long line number), RK-CC-SYMLINK (C9, path outside --src), RK-CC-EMPTYSPAN (C7'), RK-CC-NEARRANGE (C9),
              RK-CC-STEM (C6', FORM B), RK-CC-OVERLAP (C6', FORM A wins on overlap), RK-CC-PLAIN (C6', plain-word stems), RK-CC-BOUNDARY (C6', the digits boundary of FORM B), RK-CC-DOTDIR (C6', dot-directories), RK-CC-AMBIG (C6', two files with one stem), RK-CC-MARK (C7', C8'), RK-CC-ZERO (C10'),
              RK-CC-UNCLOSED (C7'), RK-CC-DOCFACTS (C6' C9 C10', the facts stated above).
LIMIT (check-cites). Text inside a marker is not masked from cite detection: words that look like a cite are read as one.
LIMIT. A reading of the skeleton is the reader's: every line of it must be rewritten. The tool does not know whether a Lean name or a line
range of a reading is right beyond the checks above; the host build decides names, and a human reads the mathematics.
"""

import sys
if sys.version_info[:2] < (3, 12):
    raise SystemExit("readkit.py: needs Python 3.12 or newer (tested with 3.12); this is %d.%d.%d at %s" % (sys.version_info[0], sys.version_info[1], sys.version_info[2], sys.executable))

import base64
import contextlib
import hashlib
import importlib.util
import io
import json
import math
import os
import re
import shutil
import struct
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_STEPS = 12
BLOCK_STARS = 300          # records per lean/NNN.json
USAGE = ("usage: readkit.py kit NAME --pub DIR --src DIR [--out DIR] [--repo DIR]\n"
         "       readkit.py check FILE.md --pub DIR [--repo DIR]\n"
         "       readkit.py doc NAME [NAME ...] --pub DIR\n"
         "       readkit.py cite FILE PATTERN [--src DIR] [--regex]\n"
         "       readkit.py check-cites DRAFT --src DIR\n"
         "       readkit.py --selftest")


# ---------------------------------------------------------------- the edge store (EDG1), a port of the atlas decoder rests.js

def _is_int(v):
    """rests.js isInt: a finite number with an integral value (a bool is not a number here)."""
    if isinstance(v, bool):
        return False
    if isinstance(v, int):
        return True
    return isinstance(v, float) and math.isfinite(v) and v == int(v)


class _Bad(Exception):
    """A block or header that does not match the format."""


def _parse_header(h):
    """The header's facts, or None when it does not match the format."""
    if not isinstance(h, dict):
        return None
    block, n, files = h.get("block"), h.get("star_file_nodes"), h.get("files")
    if not _is_int(block) or block < 1 or not _is_int(n) or n < 1 or not isinstance(files, list):
        return None
    sizes = {}                  # 'NNN' -> expected decoded bytes, or None when the entry carries none
    for e in files:
        m = re.fullmatch(r"edges-(\d{3})\.bin", e["file"]) if isinstance(e, dict) and isinstance(e.get("file"), str) else None
        if m:
            sizes[m.group(1)] = int(e["bytes"]) if _is_int(e.get("bytes")) else None
    return {"block": int(block), "n": int(n), "sizes": sizes}


def _read_list(raw, pos, count, n):
    off_end = pos + 4 * (count + 1)
    if off_end > len(raw):
        raise _Bad()
    off = list(struct.unpack_from("<%dI" % (count + 1), raw, pos))
    if off[0] != 0 or any(off[k] < off[k - 1] for k in range(1, count + 1)):
        raise _Bad()
    m = off[count]
    t_end = off_end + 4 * m
    f_end = t_end + m
    end = f_end + ((4 - (f_end % 4)) % 4)          # flags are padded to a multiple of 4
    if end > len(raw):
        raise _Bad()
    tg = struct.unpack_from("<%dI" % m, raw, off_end)
    fl = raw[t_end:f_end]
    if any(t >= n for t in tg) or any(g < 1 or g > 3 for g in fl):
        raise _Bad()
    return {"off": off, "tg": tg, "fl": fl, "end": end}


def _decode_block(text, hdr, bn):
    """The decoded block of the file text `text` (bytes), or _Bad."""
    cleaned = b"".join(text.split())
    if len(cleaned) % 4 == 1:
        raise _Bad()
    pad = b"" if b"=" in cleaned else b"=" * (-len(cleaned) % 4)    # as atob: a text that holds an `=` is never padded further
    try:
        raw = base64.b64decode(cleaned + pad, validate=True)
    except ValueError:
        raise _Bad()
    want = hdr["sizes"].get("%03d" % bn)
    if want is not None and len(raw) != want:
        raise _Bad()
    if len(raw) < 12 or raw[:4] != b"EDG1":
        raise _Bad()
    first, count = struct.unpack_from("<II", raw, 4)
    if first != bn * hdr["block"] or count != min(hdr["block"], hdr["n"] - first):
        raise _Bad()
    out = _read_list(raw, 12, count, hdr["n"])
    inn = _read_list(raw, out["end"], count, hdr["n"])
    if inn["end"] != len(raw):
        raise _Bad()             # trailing bytes beyond the padded length: refused
    return {"first": first, "out": out, "inn": inn}


def _slice(lst, k):
    return [[lst["tg"][p], lst["fl"][p]] for p in range(lst["off"][k], lst["off"][k + 1])]


class EdgeStore:
    """The edge store of one atlas pub folder. `get(i)` returns `{"ok": True, "rests": [[star, flag], ...], "usedBy": [...]}` or
    `{"ok": False, "why": "range" | "load" | "format"}`; it never raises and never returns a partial list. A format failure is
    reported, never a partial list (rests.js keeps a format failure in its cache, this class keeps no failure at all); a load
    failure is never kept, so a retry can work (the file may be back)."""

    def __init__(self, pub):
        self.pub = pub
        self._hdr = None
        self._blocks = {}

    def _fetch(self, rel):
        try:
            with open(os.path.join(self.pub, rel), "rb") as f:
                return f.read()
        except OSError:
            return None

    def get(self, i):
        try:
            return self._get(i)
        except Exception:                  # nothing escapes: the decoder's answer is a value, as rests.js's
            return {"ok": False, "why": "load"}

    def _get(self, i):
        if not _is_int(i) or i < 0 or i > 9007199254740991:
            return {"ok": False, "why": "range"}
        i = int(i)
        if self._hdr is None:
            raw = self._fetch("edges/header.json")
            if raw is None:
                return {"ok": False, "why": "load"}
            try:
                parsed = json.loads(raw.decode("utf-8"))
            except ValueError:
                return {"ok": False, "why": "load"}      # a header that cannot be parsed did not load
            self._hdr = _parse_header(parsed)
            if self._hdr is None:
                return {"ok": False, "why": "format"}
        hdr = self._hdr
        if i >= hdr["n"]:
            return {"ok": False, "why": "range"}
        bn = i // hdr["block"]
        if bn > 999 or ("%03d" % bn) not in hdr["sizes"]:
            return {"ok": False, "why": "format"}
        if bn not in self._blocks:
            raw = self._fetch("edges/edges-%03d.bin.b64.txt" % bn)
            if raw is None:
                return {"ok": False, "why": "load"}
            try:
                self._blocks[bn] = _decode_block(raw, hdr, bn)
            except (_Bad, struct.error):
                return {"ok": False, "why": "format"}
        b = self._blocks[bn]
        k = i - b["first"]
        return {"ok": True, "rests": _slice(b["out"], k), "usedBy": _slice(b["inn"], k)}


# ---------------------------------------------------------------- the sky: stars, names, records

class SkyError(Exception):
    """Data that cannot be read or does not match its format."""


_PRIVATE = re.compile(r"^_private\.[\w.]*?\.0\.")


def _public(name):
    return _PRIVATE.sub("", name)


class Sky:
    def __init__(self, pub):
        self.pub = pub
        try:
            with open(os.path.join(pub, "stars.json"), encoding="utf-8") as f:
                s = json.load(f)
        except (OSError, ValueError) as e:
            raise SkyError("cannot read %s: %s" % (os.path.join(pub, "stars.json"), e))
        names, disp = (s.get("names"), s.get("display")) if isinstance(s, dict) else (None, None)
        if not (isinstance(names, list) and isinstance(disp, list) and len(names) == len(disp)
                and all(isinstance(x, str) for x in names + disp)):
            raise SkyError("stars.json: `names` and `display` must be two lists of strings of one length")
        self.names, self.display_names = names, disp
        self._full, self._pub = {}, {}
        for i, n in enumerate(names):
            self._full.setdefault(n, []).append(i)
            self._pub.setdefault(_public(n), []).append(i)
        self._blocks = {}

    def __len__(self):
        return len(self.names)

    def public(self, i):
        return _public(self.names[i])

    def display(self, i):
        return self.display_names[i]

    def has_name(self, name):
        """Is `name` a full name or the public name of a star (no index form)."""
        return name in self._full or name in self._pub

    def find(self, name):
        """(star index, None), or (None, why). By full name, by public name, or by star index (digits); an unknown name is
        reported, never guessed; a public name shared by several stars is ambiguous."""
        if not isinstance(name, str) or not name:
            return None, "no name given"
        if re.fullmatch(r"[0-9]+", name):
            i = int(name)
            return (i, None) if i < len(self.names) else (None, "star index %s is out of range (0-%d)" % (name, len(self.names) - 1))
        if name in self._full:
            return self._full[name][0], None
        hits = self._pub.get(name, [])
        if len(hits) == 1:
            return hits[0], None
        if len(hits) > 1:
            return None, "%s is ambiguous: the public name of %d stars (%s); use a full name" % (name, len(hits), ", ".join(self.names[h] for h in hits[:4]))
        return None, "%s is not a star" % name

    def record(self, i):
        """[file, first_line, statement_last_line, text, int] of star i, or None when the record is null (no source record).
        A record of any other wrong shape is a SkyError."""
        b = i // BLOCK_STARS
        if b not in self._blocks:
            p = os.path.join(self.pub, "lean", "%03d.json" % b)
            try:
                with open(p, encoding="utf-8") as f:
                    self._blocks[b] = json.load(f)
            except (OSError, ValueError) as e:
                raise SkyError("cannot read %s: %s" % (p, e))
        try:
            rec = self._blocks[b][i % BLOCK_STARS]
        except (IndexError, TypeError, KeyError):
            raise SkyError("lean/%03d.json has no record for star %d" % (b, i))
        if rec is None:
            return None
        if not (isinstance(rec, list) and len(rec) >= 4 and isinstance(rec[0], str) and _is_int(rec[1]) and _is_int(rec[2]) and isinstance(rec[3], str)):
            raise SkyError("lean/%03d.json: the record of star %d is not [file, first_line, statement_last_line, text, ...]" % (b, i))
        return rec


# ---------------------------------------------------------------- doc-strings, definitions, the proof window, the steps

def doc_of(text):
    """The doc-string of a record's text, whitespace collapsed ('' when there is none)."""
    m = re.search(r"/--(.*?)-/", text, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def first_sentences(d, k=2, cap=330):
    parts = re.split(r"(?<=[.?])\s+(?=[A-Z`*(])", d)
    s = " ".join(parts[:k])
    return s if len(s) <= cap else s[:cap].rsplit(" ", 1)[0] + " ..."


_DEF_KEYWORDS = ("def", "abbrev", "structure", "class", "instance", "inductive", "opaque")
_MODIFIERS = ("private", "protected", "noncomputable", "partial", "unsafe", "nonrec", "scoped", "local")
_DEF_DISPLAY = ("Definition", "Structure", "Abbreviation", "Class", "Instance", "Inductive")


def _first_keyword(text):
    """The first keyword after the doc-string, attributes, comments and modifiers (None when there is none)."""
    s = text.lstrip()
    if s.startswith("/--"):
        k = s.find("-/")
        s = s[k + 2:] if k >= 0 else ""
    i = 0
    while True:
        while i < len(s) and s[i].isspace():
            i += 1
        if s.startswith("--", i):
            j = s.find("\n", i)
            i = len(s) if j < 0 else j
        elif s.startswith("/-", i):
            j = s.find("-/", i + 2)
            i = len(s) if j < 0 else j + 2
        elif s.startswith("@[", i):
            depth, i = 0, i + 1
            while i < len(s):
                depth += {"[": 1, "]": -1}.get(s[i], 0)
                i += 1
                if depth == 0:
                    break
        else:
            m = re.match(r"[A-Za-z_][\w.']*", s[i:])
            if not m:
                return None
            if m.group(0) in _MODIFIERS:
                i += len(m.group(0))
            else:
                return m.group(0)


def is_definition(text, display):
    """A definition: the display name's first word says so, or the first keyword after the doc-string is a definition keyword."""
    if display.split(" ")[0] in _DEF_DISPLAY:
        return True
    return _first_keyword(text) in _DEF_KEYWORDS


def proof_window(lines, stmt_end):
    """(a, b), 1-based and inclusive: a = statement_last_line + 1; b = the last indented line of the unbroken run of indented and
    blank lines that follows (blank lines at its end are not part of it). b < a when no indented line follows."""
    a = stmt_end + 1
    b = a - 1
    for k in range(a, len(lines) + 1):
        ln = lines[k - 1]
        if not ln.strip():
            continue
        if ln[0] in " \t":
            b = k
        else:
            break
    return a, b


def _cut_line_comment(text):
    """`text` up to a `--` that is outside a string (the same string rule as `term_proof`'s scan)."""
    i, n = 0, len(text)
    while i < n:
        if text.startswith("--", i):
            return text[:i]
        if text[i] == '"':
            i += 1
            while i < n and text[i] != '"':
                i += 2 if text[i] == "\\" else 1
        i += 1
    return text


def term_proof(line):
    """The text after the top-level `:=` of one source line, or None when there is none or nothing but a comment follows (RK-TERM).
    Top level = bracket depth 0, outside a `--` comment and a string, and no `let` since the previous `:=` (the `:=` of a `let` is not
    the proof's). The first such `:=` decides; a one-line approximation of the atlas's rule, not a port of it."""
    depth, seg, i, n = 0, 0, 0, len(line)
    while i < n:
        c = line[i]
        if line.startswith("--", i):
            return None
        if c == '"':
            i += 1
            while i < n and line[i] != '"':
                i += 2 if line[i] == "\\" else 1
        elif c in "([{\u27e8":
            depth += 1
        elif c in ")]}\u27e9":
            depth = max(0, depth - 1)
        elif line.startswith(":=", i):
            if depth == 0 and not re.search(r"\blet\b", line[seg:i]):
                text = _cut_line_comment(line[i + 2:]).strip()
                return text if re.sub(r"/-.*?(-/|$)", "", text).strip() else None      # only block comments after := is empty
            seg = i + 2
            i += 1
        i += 1
    return None


def _indent(line):
    return len(line) - len(line.lstrip())


def step_ranges(lines, a, b):
    """The skeleton's steps over the proof window [a, b] as contiguous, non-overlapping (first, last) line ranges."""
    body = [n for n in range(a, b + 1) if lines[n - 1].strip()]
    if not body:
        return [(a, b)]
    base = min(_indent(lines[n - 1]) for n in body)
    top = [n for n in body if _indent(lines[n - 1]) == base]
    is_comment = lambda n: lines[n - 1].strip().startswith("--")
    runs, prev = [], False                     # first line of each block of top-level comment lines
    for n in top:
        if is_comment(n) and not prev:
            runs.append(n)
        prev = is_comment(n)
    if len(runs) >= 2:
        starts = list(runs)                    # the author's own outline: a step starts only at a comment
        if starts[0] != body[0]:
            starts.insert(0, body[0])          # the first uncommented tactic line before the first comment starts step 1
    else:
        starts, pending = [], None
        for n in top:
            if is_comment(n):
                pending = pending or n
            else:
                starts.append(pending or n)
                pending = None
    if not starts:
        starts = [a]
    starts[0] = a
    ranges = [(s, (starts[k + 1] - 1) if k + 1 < len(starts) else b) for k, s in enumerate(starts)]
    while len(ranges) > MAX_STEPS:
        k = min(range(len(ranges) - 1), key=lambda k: ranges[k + 1][1] - ranges[k][0])
        ranges[k:k + 2] = [(ranges[k][0], ranges[k + 1][1])]
    return ranges


# ---------------------------------------------------------------- the commands

class CheckerError(Exception):
    """The repository checker cannot be found or loaded."""


def _checker_path(repo=None):
    """The checker file: `REPO/tools/check_layered_readings.py` for a repository root, else the one beside this file."""
    return os.path.join(repo, "tools", "check_layered_readings.py") if repo else os.path.join(HERE, "check_layered_readings.py")


def _load_checker(repo=None):
    if repo and os.path.exists(repo) and not os.path.isdir(repo):
        raise CheckerError("readkit: --repo (or READKIT_REPO) must name a directory, the repository root: %s is not one" % repo)
    path = _checker_path(repo)
    if not os.path.isfile(path):
        raise CheckerError("readkit: the repository checker is not there: %s (name the repository root with --repo DIR or READKIT_REPO)" % path)
    try:
        spec = importlib.util.spec_from_file_location("readkit_check_layered_readings", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except (Exception, SystemExit) as e:      # a checker that cannot be loaded (or that exits at import) is one line, never a traceback
        raise CheckerError("readkit: the repository checker %s cannot be loaded: %s: %s" % (path, type(e).__name__, str(e).replace("\n", " ")[:200]))
    if not callable(getattr(mod, "check_reading", None)):
        raise CheckerError("readkit: the repository checker %s has no check_reading" % path)
    return mod


def _check(ck, path, sid, what):
    """`ck.check_reading` on `path`: (refusals, report), two lists. A crash of the checker, or a return that is not a 2-tuple of two
    iterables, is a CheckerError (exit 2), never exit 1, which means the checker REFUSED the reading."""
    shaped = False
    try:
        res = ck.check_reading(path, statement_id=sid)
        if isinstance(res, tuple) and len(res) == 2 and not any(isinstance(x, (str, bytes)) for x in res):
            try:
                refusals, report = list(res[0]), list(res[1])
                shaped = True
            except TypeError:             # a part that cannot be iterated
                pass
    except (Exception, SystemExit) as e:
        raise CheckerError("readkit: the repository checker crashed on %s: %s: %s" % (what, type(e).__name__, str(e).replace("\n", " ")[:200]))
    if not shaped:
        raise CheckerError("readkit: the repository checker returned the wrong shape on %s: expected (refusals, report), got %s" % (what, type(res).__name__))
    return refusals, report


def _inside(path, root):
    p, r = os.path.realpath(path), os.path.realpath(root)
    try:
        return os.path.commonpath([p, r]) == r
    except ValueError:
        return False


def _parse(argv, valued):
    """(positionals, options) or an error string. Every option in `valued` takes the next argument."""
    pos, opts, k = [], {}, 0
    while k < len(argv):
        x = argv[k]
        if x in valued:
            if k + 1 >= len(argv):
                return "option %s needs a value" % x
            opts[x] = argv[k + 1]
            k += 2
        elif x.startswith("--"):
            return "unknown option %s" % x
        else:
            pos.append(x)
            k += 1
    return pos, opts


def _err(msg):
    print(msg, file=sys.stderr)


def _gather_kit(sky, pub, src, name):
    """Step 1 of `kit`: everything the kit shows, as a dict, or an exit status (int) after one message. Nothing is printed or written.
    A null record (no source record) is handled here: for the star itself it is a refusal, for a star its proof uses it is a use
    whose record is None."""
    i, why = sky.find(name)
    if i is None:
        _err("NOT A STAR: " + why)
        return 1
    sid = sky.public(i)
    rec = sky.record(i)
    if rec is None:
        _err("no source record for %s" % sid)
        return 1
    file, first, stmt_end, text = rec[:4]
    if os.path.isabs(file) or ".." in file.replace("\\", "/").split("/"):
        raise SkyError("the record of star %d names a source file outside the source folder: %s" % (i, file))
    try:
        with open(os.path.join(src, file), encoding="utf-8") as f:
            lines = f.read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        _err("readkit: cannot read the source file %s: %s" % (os.path.join(src, file), e))
        return 2
    a, b = proof_window(lines, stmt_end)
    if b < a and 1 <= stmt_end <= len(lines) and term_proof(lines[stmt_end - 1]):
        a = b = stmt_end                  # term-mode (RK-TERM): the proof is the term on the statement's last line
    if b < a:
        _err("readkit: no proof lines follow line %d of %s (a statement with no indented proof): no kit for %s" % (stmt_end, file, sid))
        return 1
    edges = EdgeStore(pub).get(i)
    if not edges["ok"]:
        _err("readkit: the edge store cannot be read for star %d (%s)" % (i, edges["why"]))
        return 2
    rests, used_by = edges["rests"], edges["usedBy"]
    proof_uses = [(s, f, sky.record(s)) for s, f in rests if f & 2]
    # a definition is decided from the record's text and the display name; with no record, from the display name alone
    defs = [(s, f, r) for s, f, r in proof_uses if is_definition(r[3] if r else "", sky.display(s))]
    return {"i": i, "sid": sid, "file": file, "first": first, "stmt_end": stmt_end, "text": text, "lines": lines, "a": a, "b": b,
            "rests": rests, "used_by": used_by, "defs": defs, "uses": [u for u in proof_uses if u not in defs],
            "steps": step_ranges(lines, a, b)}


FREE_LETTER = ("FREE LETTER: before a letter takes a new meaning in this reading, check it is free in all three: "
               "the notation table (readings/en/notation.json), this reading's own code spans, and the Lean source "
               "(the lemma, its data and their fields, such as `D.r`).")


def _print_kit(sky, kit):
    """Step 2 of `kit`: print the kit."""
    lines, a, b, steps, uses, defs = kit["lines"], kit["a"], kit["b"], kit["steps"], kit["uses"], kit["defs"]
    print("STAR %d %s [%s]" % (kit["i"], kit["sid"], sky.display(kit["i"])))
    print("FILE %s  statement %d-%d  proof %d-%d\n" % (kit["file"], kit["first"], kit["stmt_end"], a, b))
    print(kit["text"].strip() + "\n\nPROOF")
    for n in range(a, b + 1):
        print("%5d  %s" % (n, lines[n - 1]))
    print("\nSTEPS (%d; each range starts at a top-level comment or tactic line)" % len(steps))
    for k, (x, y) in enumerate(steps, 1):
        hint = next((lines[n - 1].strip() for n in range(x, y + 1) if lines[n - 1].strip()), "")
        print("%3d. lines %d-%d  %s" % (k, x, y, hint[:90]))
    print("\nUSES (proof bit; %d of %d rests-on; S+P = also in the statement)" % (len(uses), len(kit["rests"])))
    for s, f, rec in uses:
        mark = "S+P" if f == 3 else "P"
        if rec is None:
            print("- %s %s [%s] (no source record)" % (mark, sky.public(s), sky.display(s)))
        else:
            print("- %s %s [%s] (%s:%s)\n    %s" % (mark, sky.public(s), sky.display(s), rec[0], rec[1], first_sentences(doc_of(rec[3])) or "(no doc-string)"))
    print("\nNOTATION (definitions the proof unfolds or names): " + ", ".join("%s [%s]" % (sky.public(s), sky.display(s)) for s, _f, _r in defs))
    print("\nUSED BY: " + ", ".join("%s [%s]" % (sky.public(s), sky.display(s)) for s, _f in kit["used_by"][:12]))
    print("\n" + FREE_LETTER)


def _build_skeleton(sky, kit, ck):
    """Step 3 of `kit`: (skeleton text, refusals of the repository checker on it). Nothing is written to the output folder."""
    uses_lines = []
    for s, _f, rec in kit["uses"]:
        d = doc_of(rec[3]) if rec else ""
        title = re.match(r"\*\*(.+?)\*\*", d)
        label = title.group(1).rstrip(".").strip() if title else sky.public(s).split(".")[-1]
        uses_lines.append("- TODO %s: TODO {lean %s}" % (label, sky.public(s)))
    md = ["## What this proof uses"] + uses_lines + ["", "## Proof"]
    md += ["%d. TODO {lean lines %d-%d}" % (k, x, y) for k, (x, y) in enumerate(kit["steps"], 1)]
    md += ["", "## About this proof", "TODO", "", "## Not opened", "- TODO", ""]
    skeleton = "\n".join(md)
    with tempfile.TemporaryDirectory(prefix="readkit-") as tmp:      # the skeleton must pass the repository checker before it is written
        probe = os.path.join(tmp, "skeleton.md")
        with open(probe, "w", encoding="utf-8") as f:
            f.write(skeleton)
        refusals, _report = _check(ck, probe, kit["sid"], "the skeleton of " + kit["sid"])
    return skeleton, refusals


def cmd_kit(name, pub, src, out, ck):
    for root, rn in ((pub, "--pub"), (src, "--src")):
        if _inside(out, root):
            _err("readkit: --out must not be inside %s (nothing is ever written there)" % rn)
            return 2
    try:
        sky = Sky(pub)
        kit = _gather_kit(sky, pub, src, name)
        if isinstance(kit, int):
            return kit
        _print_kit(sky, kit)
        skeleton, refusals = _build_skeleton(sky, kit, ck)
    except SkyError as e:
        _err("readkit: " + str(e))
        return 2
    except CheckerError as e:
        _err(str(e))
        return 2
    except IndexError:
        _err("readkit: the edge store names a star that stars.json does not have: the two do not belong together")
        return 2
    if refusals:
        _err("\nREFUSED: the skeleton does not pass the repository checker, so it is not written:")
        for r in refusals:
            _err("  " + r)
        return 1
    path = os.path.join(out, kit["sid"] + ".md")
    try:
        os.makedirs(out, exist_ok=True)
        with open(path, "x", encoding="utf-8") as f:       # exclusive: never over an existing file
            f.write(skeleton)
    except FileExistsError:
        _err("\nREFUSED: %s exists; not overwritten" % path)
        return 1
    except OSError as e:
        _err("\nreadkit: cannot write %s: %s" % (path, e))
        return 2
    print("\nSKELETON written: %s" % path)
    return 0


def cmd_check(path, pub, ck):
    base = os.path.basename(path)
    stem = base[:-3] if base.endswith(".md") else base
    try:                                  # the user's inputs first: an unreadable reading is never "the checker crashed"
        with open(path, encoding="utf-8") as f:
            text = f.read()
        sky = Sky(pub)
    except (OSError, UnicodeDecodeError, SkyError) as e:
        _err("readkit: cannot read: %s" % e)
        return 2
    refusals, report = _check(ck, path, stem, path)
    if refusals:
        for r in refusals:
            print(r)
        _err("REFUSED by the repository checker")
        return 1
    for ln in report:
        print(ln)
    if not sky.has_name(stem):
        print("REFUSED by readkit: the statement %s is not a star of the sky, so a reading of it cannot be placed" % stem)
        return 1
    # names are ADVISORY: the host build (rule N, the compiled index) decides, and that index includes names outside this development
    names = sorted(set(re.findall(r"\{lean (?!lines )([^\s}]+)(?: in [^}]*)?\}", text)))
    outside = [n for n in names if not sky.has_name(n)]
    for group, test in (("not a star of the sky", lambda n: n.startswith("New.")), ("outside the development (Mathlib or other)", lambda n: not n.startswith("New."))):
        for n in (x for x in outside if test(x)):
            hints = sorted({sky.public(k) for k in range(len(sky)) if sky.public(k).endswith("." + n)})[:3]
            print("  advisory, %s: %s" % (group, n) + ("; did you mean %s" % ", ".join(hints) if hints else ""))
    print("  names: %d of %d are stars" % (len(names) - len(outside), len(names)) + ("; the host build decides the rest" if outside else ""))
    todo = [k + 1 for k, ln in enumerate(text.split("\n")) if "TODO" in ln]
    if todo:
        print("REFUSED by readkit: TODO left on line%s %s" % ("s" if len(todo) > 1 else "", ", ".join(map(str, todo))))
        return 1
    return 0


def cmd_doc(names, pub):
    sky = Sky(pub)
    status = 0
    for name in names:
        i, why = sky.find(name)
        if i is None:
            print("== %s: NOT A STAR (%s)" % (name, why))
            status = 1
            continue
        rec = sky.record(i)
        if rec is None:
            print("== %s: no source record" % sky.public(i))
            status = 1
            continue
        file, first, stmt_end, text = rec[:4]
        print("== %s [%s] %s:%s-%s\n%s\n" % (sky.public(i), sky.display(i), file, first, stmt_end, doc_of(text) or "(no doc-string)"))
    return status


# ---------------------------------------------------------------- cite and check-cites

MARK_OPEN, MARK_CLOSE = "«", "»"     # the marker pair that holds the words of a cite (RK-CHECKCITES C7')
CITE_RE = re.compile(r"(?<![\w/.-])([\w][\w./-]*\.lean):(\d+)(?:-(\d+))?")
CITE_B_RE = re.compile(r"(?<![\w/.-])([\w.]+) (\d+)(?:-(\d+))?(?![\w]|[.-]\d)")        # FORM B: `Stem N[-M]`, a cite only when Stem.lean is one file under --src


def _cite_parse(argv, valued, flags):
    """(positionals, options) or an error string. `--` ends the options; a token `--` + a letter that is no known option is refused,
    any other token starting with dashes (a Lean comment such as `-- Alpha`) is a positional."""
    pos, opts, k = [], {}, 0
    while k < len(argv):
        x = argv[k]
        if x == "--":
            pos += argv[k + 1:]
            break
        if x in valued:
            if k + 1 >= len(argv):
                return "option %s needs a value" % x
            opts[x] = argv[k + 1]
            k += 2
        elif x in flags:
            opts[x] = True
            k += 1
        elif re.match(r"--[A-Za-z]", x):
            return "unknown option %s" % x
        else:
            pos.append(x)
            k += 1
    return pos, opts


def _file_lines(path):
    """The lines of a UTF-8 file (no line ends); raises OSError or UnicodeDecodeError."""
    with open(path, "rb") as f:
        text = f.read().decode("utf-8")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return [ln[:-1] if ln.endswith("\r") else ln for ln in lines]


def _collapse(s):
    return " ".join(s.split())


def _cite_refuse(msg):
    _err("readkit: " + msg.replace("\n", " "))
    return 2


def cmd_cite(file, pattern, src, regex):
    path = os.path.join(src, file) if src is not None and not os.path.isabs(file) else file
    rx = None
    if regex:
        try:
            rx = re.compile(pattern)
        except re.error as e:
            return _cite_refuse("bad regular expression %r: %s" % (pattern, e))
    try:
        lines = _file_lines(path)
    except (OSError, UnicodeDecodeError) as e:
        return _cite_refuse("cannot read %s: %s" % (file, e.strerror if isinstance(e, OSError) and e.strerror else type(e).__name__))
    hits = [(k, ln) for k, ln in enumerate(lines, 1) if (rx.search(ln) if rx else pattern in ln)]
    for k, ln in hits:
        print("%s:%d: %s" % (file, k, ln.rstrip()))
    print("%d match%s" % (len(hits), "" if len(hits) == 1 else "es"))
    return 0 if hits else 1


_PLAIN_STEM = re.compile(r"[A-Z]?[a-z]*")      # a stem that is a single plain word is never a FORM B cite (RK-CHECKCITES C6')


def _stem_index(src):
    """{stem: [path relative to src, ...]} of every `Stem.lean` file under src, at any depth, sorted; files only, a symlinked directory is
    not entered, nor is a directory whose name starts with `.`. Names only: no file is opened."""
    index = {}
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.endswith(".lean") and len(f) > len(".lean"):
                index.setdefault(f[:-len(".lean")], []).append(os.path.relpath(os.path.join(root, f), src).replace(os.sep, "/"))
    for paths in index.values():
        paths.sort()
    return index


def _line_cites(line, stems):
    """[(start, end, header, path or None, N digits, M digits or None, ambiguous count or 0)] of one draft line, in order. `stems` is a
    callable returning the stem index (built once per run, only when a FORM B candidate shows up)."""
    found = [(m.start(), m.end(), m.group(0), m.group(1), m.group(2), m.group(3), 0) for m in CITE_RE.finditer(line)]
    taken = [(c[0], c[1]) for c in found]
    for m in CITE_B_RE.finditer(line):
        if any(m.start() < e and s < m.end() for s, e in taken):
            continue
        if _PLAIN_STEM.fullmatch(m.group(1)):       # a single plain word is prose, decided before any file is counted
            continue
        paths = stems().get(m.group(1), [])
        if not paths:
            continue
        if len(paths) > 1:
            found.append((m.start(), m.end(), m.group(0), None, m.group(2), m.group(3), len(paths)))
        else:
            found.append((m.start(), m.end(), "%s:%s%s" % (paths[0], m.group(2), "" if m.group(3) is None else "-" + m.group(3)),
                          paths[0], m.group(2), m.group(3), 0))
    return sorted(found)


def _markers_after(line, pos):
    """([words of each non-empty marker directly after `pos`], unclosed): markers in a row, each with at most one space before it."""
    words, k = [], pos
    while True:
        j = k + 1 if line[k:k + 1] == " " else k
        if not line.startswith(MARK_OPEN, j):
            return words, False
        close = line.find(MARK_CLOSE, j + len(MARK_OPEN))
        if close < 0:
            return words, True
        if _collapse(line[j + len(MARK_OPEN):close]):
            words.append(line[j + len(MARK_OPEN):close])
        k = close + len(MARK_CLOSE)


def _line_no(digits):
    """The int of a cite's digit string, or None when it has more than 18 digits (beyond any file; `int` of thousands of digits raises)."""
    return int(digits) if len(digits) <= 18 else None


def _check_cite(src, path, n_text, m_text, spans, unclosed, cache):
    """(source text or None, status line) for one cite; the line numbers come as the digit strings written in the draft."""
    full = os.path.join(src, path)
    if not _inside(full, src):
        return None, "FAIL path outside --src"
    if not os.path.exists(full):
        return None, "FAIL no such file"
    if full not in cache:
        try:
            cache[full] = [_collapse(ln) for ln in _file_lines(full)]
        except (OSError, UnicodeDecodeError):
            cache[full] = None
    lines = cache[full]
    if lines is None:
        return None, "FAIL unreadable"
    total = len(lines)
    n, m = _line_no(n_text), (None if m_text is None else _line_no(m_text))
    if n is None:
        return None, "FAIL line %s beyond end (file has %d lines)" % (n_text, total)
    if m_text is not None and m is None:
        if n < 1 or n > total:
            return None, "FAIL line %d beyond end (file has %d lines)" % (n, total)
        return None, "FAIL line %s beyond end (file has %d lines)" % (m_text, total)
    hi = n if m is None else m
    if hi < n:
        return None, "FAIL bad range %d-%d" % (n, hi)
    for end in (n, hi):
        if end < 1 or end > total:
            return None, "FAIL line %d beyond end (file has %d lines)" % (end, total)
    source = " | ".join(lines[n - 1:hi])
    if unclosed:
        return source, "FAIL unclosed marker"
    if not spans:
        return source, "unchecked (no marker)"
    label = str(n) if m is None else "%d-%d" % (n, m)
    for sp in spans:
        w = _collapse(sp)
        if any(w in lines[k - 1] for k in range(n, hi + 1)):
            continue
        near = sorted((0 if n <= k <= hi else min(abs(k - n), abs(k - hi)), k) for k in range(1, total + 1) if w in lines[k - 1])
        if near:
            return source, "FAIL words not on line %s; found on line %d (words: %s)" % (label, near[0][1], sp)
        return source, "FAIL words not on line %s; not found in file (words: %s)" % (label, sp)
    return source, "ok"


def cmd_check_cites(draft, src):
    try:
        dlines = _file_lines(draft)
    except (OSError, UnicodeDecodeError) as e:
        return _cite_refuse("cannot read %s: %s" % (draft, e.strerror if isinstance(e, OSError) and e.strerror else type(e).__name__))
    cache, out, k_cites, failed, unchecked, index = {}, [], 0, 0, 0, []

    def stems():
        if not index:
            index.append(_stem_index(src))
        return index[0]
    for dl, line in enumerate(dlines, 1):
        for start, end, header, path, n, m, ambiguous in _line_cites(line, stems):
            k_cites += 1
            spans, unclosed = _markers_after(line, end)
            if ambiguous:
                source, status = None, "FAIL ambiguous stem (%d files)" % ambiguous
            else:
                source, status = _check_cite(src, path, n, m, spans, unclosed, cache)
            out.append("%d: %s" % (dl, header))
            if source is not None:
                out.append("  source: " + source)
            out += ["  words: " + sp for sp in spans]
            out.append("  " + status)
            failed += status.startswith("FAIL")
            unchecked += status.startswith("unchecked")
    if not k_cites:
        print("0 cites")
        return 3
    out.append("%d cites, %d failed, %d unchecked" % (k_cites, failed, unchecked))
    print("\n".join(out))
    return 1 if failed else 0


def _main_cite(argv):
    cmd = argv[0]
    parsed = _cite_parse(argv[1:], ("--src",), ("--regex",) if cmd == "cite" else ())
    if isinstance(parsed, str):
        return _cite_refuse(parsed)
    pos, opts = parsed
    if cmd == "cite":
        if len(pos) != 2 or not pos[1]:
            return _cite_refuse("usage: readkit.py cite FILE PATTERN [--src DIR] [--regex] (FILE and a non-empty PATTERN)")
        return cmd_cite(pos[0], pos[1], opts.get("--src"), "--regex" in opts)
    if len(pos) != 1 or "--src" not in opts:
        return _cite_refuse("usage: readkit.py check-cites DRAFT --src DIR")
    if not os.path.isdir(opts["--src"]):
        return _cite_refuse("--src is not a directory: %s" % opts["--src"])
    return cmd_check_cites(pos[0], opts["--src"])


def main(argv):
    if argv in (["--help"], ["-h"]):
        print(USAGE)
        return 0
    if argv and argv[0] in ("cite", "check-cites"):
        return _main_cite(argv)
    if not argv or argv[0] not in ("kit", "check", "doc"):
        _err(USAGE)
        return 2
    cmd = argv[0]
    parsed = _parse(argv[1:], ("--pub", "--src", "--out", "--repo"))
    if isinstance(parsed, str):
        _err("readkit: " + parsed + "\n" + USAGE)
        return 2
    pos, opts = parsed
    try:
        if cmd == "kit":
            if len(pos) != 1 or "--pub" not in opts or "--src" not in opts:
                _err(USAGE)
                return 2
        elif "--pub" not in opts or "--src" in opts or "--out" in opts or (cmd == "check" and len(pos) != 1) \
                or (cmd == "doc" and (not pos or "--repo" in opts)):
            _err(USAGE)
            return 2
        if opts.get("--repo") == "":
            _err("readkit: --repo needs a directory, the repository root, not an empty string")
            return 2
        ck = None
        if cmd in ("kit", "check"):         # the checker is found, or refused in one line, before anything is read or printed
            try:
                ck = _load_checker(opts.get("--repo") or os.environ.get("READKIT_REPO") or None)
            except CheckerError as e:
                _err(str(e))
                return 2
        if cmd == "kit":
            return cmd_kit(pos[0], opts["--pub"], opts["--src"], opts.get("--out", "drafts"), ck)
        return cmd_check(pos[0], opts["--pub"], ck) if cmd == "check" else cmd_doc(pos, opts["--pub"])
    except SkyError as e:
        _err("readkit: " + str(e))
        return 2
    except CheckerError as e:
        _err(str(e))
        return 2


# ---------------------------------------------------------------- self-test
# Fixtures are written by the cases from known lists, never by the code under test; the edge blocks are encoded HERE.

_CASES = []


def _case(cid):
    def deco(fn):
        _CASES.append((cid, fn))
        return fn
    return deco


def _eq(actual, expected, what=""):
    if actual != expected:
        raise AssertionError("%s: got %r, expected %r" % (what, actual, expected))


def _true(cond, what):
    if not cond:
        raise AssertionError(what)


def _run(argv):
    """(exit status, stdout, stderr) of main(argv), never raising."""
    out, err = io.StringIO(), io.StringIO()
    code = 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = main(argv)
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    return code, out.getvalue(), err.getvalue()


def _write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb" if isinstance(data, bytes) else "w", **({} if isinstance(data, bytes) else {"encoding": "utf-8"})) as f:
        f.write(data)


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _tree_hash(root):
    h = hashlib.sha256()
    for d, dirs, files in os.walk(root):
        dirs.sort()
        for n in sorted(files):
            p = os.path.join(d, n)
            h.update(os.path.relpath(p, root).encode() + b"\0")
            with open(p, "rb") as f:
                h.update(f.read())
        for n in dirs:
            h.update(os.path.relpath(os.path.join(d, n), root).encode() + b"/\0")
    return h.hexdigest()


def _enc_list(rows):
    off, tg, fl = [0], [], []
    for r in rows:
        tg += [t for t, _f in r]
        fl += [f for _t, f in r]
        off.append(len(tg))
    b = struct.pack("<%dI" % len(off), *off) + struct.pack("<%dI" % len(tg), *tg) + bytes(fl)
    return b + b"\0" * ((-len(fl)) % 4)


def _enc_block(first, out_rows, in_rows):
    return b"EDG1" + struct.pack("<II", first, len(out_rows)) + _enc_list(out_rows) + _enc_list(in_rows)


def _b64(raw, wrap=76):
    t = base64.b64encode(raw).decode("ascii")
    return "\n".join(t[k:k + wrap] for k in range(0, len(t), wrap)) + "\n"


def _make_edges(pub, block, out_rows, in_rows, overrides=None, header_edit=None):
    """Write pub/edges/ from known per-star lists. `overrides`: block number -> raw bytes replacing that block's encoding.
    Returns the list of raw blocks."""
    n = len(out_rows)
    raws = []
    files = [{"file": "routes.bin", "bytes": 7}]
    for bn in range((n + block - 1) // block):
        first = bn * block
        cnt = min(block, n - first)
        raw = _enc_block(first, out_rows[first:first + cnt], in_rows[first:first + cnt])
        if overrides and bn in overrides:
            raw = overrides[bn]
        raws.append(raw)
        files.append({"file": "edges-%03d.bin" % bn, "bytes": len(raw)})
        _write(os.path.join(pub, "edges", "edges-%03d.bin.b64.txt" % bn), _b64(raw))
    hdr = {"block": block, "edition": "readable", "files": files, "star_file_nodes": n}
    if header_edit:
        header_edit(hdr)
    _write(os.path.join(pub, "edges", "header.json"), json.dumps(hdr))
    return raws


def _small_lists():
    """12 stars, block 5: known lists with flags 1, 2, 3 and empty rows."""
    out_rows = [[(1, 2), (2, 2), (3, 1), (4, 3), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2)], [(9, 2)], [], [], [(9, 1)],
                [(9, 2), (2, 3)], [], [], [], [], [(11, 2)], [(10, 3)]]
    in_rows = [[] for _ in out_rows]
    for s, row in enumerate(out_rows):
        for t, f in row:
            in_rows[t].append((s, f))
    return out_rows, in_rows


_TEXT = {
    0: "/-- **Main result.** The main statement. -/\ntheorem main_thm (x : Nat) : x = x := by",
    1: "/-- **Helper bound.** The helper holds. A second sentence. -/\nlemma helper : True := by",
    2: "/-- **Box.** A box. -/\ndef Box : Type := Nat",
    3: "/-- **Only statement.** Used in the statement. -/\nlemma stmt_only : True := by",
    4: "/-- **Both uses.** Used in both. -/\nlemma both : True := by",
    5: "/-- Wrapper. -/\n@[simp] protected noncomputable def Wrap : Nat := 0",
    6: "lemma hidden : True := by",
    7: "/-- **Shown as a definition.** -/\nlemma shown_def : True := by",
    8: "/-- This lemma talks about a def and a structure. -/\nlemma def_word : True := by",
    9: "lemma lastlemma : True := by",
    10: "/-- First private duplicate. -/\nlemma dup : True := by",
    11: "/-- Second private duplicate. -/\nlemma dup : True := by",
}
_NAMES = ["New.Top.main_thm", "New.L.helper", "New.D.Box", "New.L.stmt_only", "New.L.both", "New.D.Wrap",
          "_private.New.Mod.0.New.L.hidden", "New.L.shown_def", "New.L.def_word", "New.L.lastlemma",
          "_private.New.A.0.New.L.dup", "_private.New.B.0.New.L.dup"]
_DISPLAY = ["Theorem 9.9", "Lemma 1.1", "Definition 2.1", "Lemma 1.2", "Lemma 1.3", "Lemma 2.2", "Lemma 1.4", "Definition 1.2.3",
            "Lemma 1.5", "Lemma 1.6", "Lemma 3.1", "Lemma 3.2"]
_MAIN = ["/-- **Main result.** The main statement. -/",
         "theorem main_thm (x : Nat) : x = x := by",
         "  have h : True := trivial",
         "  -- Step A",
         "  simp",
         "  exact foo",
         "",
         "  -- Step B",
         "  rfl",
         "",
         "theorem next : True := trivial",
         "",
         "theorem term_ok : True := trivial",
         "theorem dangling : True :=",
         "theorem dflt (x : Nat := 3) : True :=",
         "axiom ax : True"]


def _make_world(root):
    """(pub, src, out_rows) of a fixture sky of 12 stars; star 0's USES are stars 1, 4, 6, 8, 9; notation 2, 5, 7."""
    pub, src = os.path.join(root, "pub"), os.path.join(root, "src")
    out_rows, in_rows = _small_lists()
    _write(os.path.join(pub, "stars.json"), json.dumps({"names": _NAMES, "display": _DISPLAY}))
    recs = [["Main.lean", 1, 2, _TEXT[i], 0] for i in range(12)]
    recs[3][0] = "Missing.lean"            # star 3: its source file does not exist
    recs[5][2] = 13                        # star 5: the whole proof is a term on the statement's last line (term-mode)
    recs[9][1:3] = [14, 14]                # star 9: the statement ends on a line ending in `:=`, nothing follows: refused
    recs[8][2] = 15                        # star 8: the only `:=` on the last line is a default argument inside brackets: refused
    recs[4][2] = 16                        # star 4: no `:=` on the last line at all (an axiom): refused
    _write(os.path.join(pub, "lean", "000.json"), json.dumps(recs))
    _make_edges(pub, 5, out_rows, in_rows)
    _write(os.path.join(src, "Main.lean"), "\n".join(_MAIN))
    return pub, src, out_rows


@_case("RK-EDGE-ROUND")
def _t_edge_round(tmp):
    pub, _src, out_rows = _make_world(os.path.join(tmp, "w"))
    _o, in_rows = _small_lists()
    store = EdgeStore(pub)
    for i in range(12):
        r = store.get(i)
        _eq(r.get("ok"), True, "star %d ok" % i)
        _eq([list(x) for x in r["rests"]], [list(x) for x in out_rows[i]], "rests of %d" % i)
        _eq([list(x) for x in r["usedBy"]], [list(x) for x in in_rows[i]], "usedBy of %d" % i)
    _true({f for row in out_rows for _t, f in row} == {1, 2, 3}, "fixture has all three flags")
    _eq(EdgeStore(pub).get(0)["ok"], True, "a fresh store reads the same files")


@_case("RK-EDGE-RANGE")
def _t_edge_range(tmp):
    pub, _src, _o = _make_world(os.path.join(tmp, "w"))
    store = EdgeStore(pub)
    for bad in (-1, 12, 13, 10 ** 20, 1.5, "3", None, True, [1], float("nan")):
        r = store.get(bad)
        _eq(r, {"ok": False, "why": "range"}, "index %r" % (bad,))
    _true(store.get(11)["ok"] and store.get(0)["ok"], "the first and the last star are in range")


@_case("RK-EDGE-LOAD")
def _t_edge_load(tmp):
    pub, _src, _o = _make_world(os.path.join(tmp, "w"))
    store = EdgeStore(pub)
    blk1 = os.path.join(pub, "edges", "edges-001.bin.b64.txt")
    saved = _read(blk1)
    os.remove(blk1)
    _eq(store.get(7), {"ok": False, "why": "load"}, "a missing block")
    _true(store.get(0)["ok"], "a star in another block still reads")
    _write(blk1, saved)
    _true(store.get(7)["ok"], "a load failure is not remembered: once the file is back the star reads")
    os.remove(blk1)
    os.makedirs(blk1)
    _eq(EdgeStore(pub).get(7), {"ok": False, "why": "load"}, "an unreadable block (a folder in its place)")
    shutil.rmtree(blk1)
    hdr = os.path.join(pub, "edges", "header.json")
    saved_h = _read(hdr)
    os.remove(hdr)
    _eq(EdgeStore(pub).get(0), {"ok": False, "why": "load"}, "a missing header")
    _write(hdr, "{not json")
    _eq(EdgeStore(pub).get(0), {"ok": False, "why": "load"}, "a header that is not JSON")
    _write(hdr, saved_h)
    _eq(EdgeStore(os.path.join(tmp, "nowhere")).get(0), {"ok": False, "why": "load"}, "no pub folder")
    _eq(EdgeStore(os.path.join(tmp, "nowhere")).get(-1), {"ok": False, "why": "range"}, "range is decided before any file is read")


@_case("RK-EDGE-FORMAT")
def _t_edge_format(tmp):
    out_rows, in_rows = _small_lists()
    good = _enc_block(0, out_rows[0:5], in_rows[0:5])

    def store_with(name, raw=None, header_edit=None, text=None):
        pub = os.path.join(tmp, name)
        _make_edges(pub, 5, out_rows, in_rows, overrides={0: raw} if raw is not None else None, header_edit=header_edit)
        if text is not None:
            _write(os.path.join(pub, "edges", "edges-000.bin.b64.txt"), text)
        return EdgeStore(pub)

    def fmt(store, what, i=0):
        _eq(store.get(i), {"ok": False, "why": "format"}, what)

    _true(store_with("g", good).get(0)["ok"], "the hand-built block itself reads")
    # a block whose decoded length disagrees with the header (header says one length, the file holds another)
    pub = os.path.join(tmp, "len")
    _make_edges(pub, 5, out_rows, in_rows)
    _write(os.path.join(pub, "edges", "edges-000.bin.b64.txt"), _b64(good + b"\0\0\0\0"))
    fmt(EdgeStore(pub), "decoded length disagrees with the header (4 bytes more)")
    pub = os.path.join(tmp, "len2")
    _make_edges(pub, 5, out_rows, in_rows)
    _write(os.path.join(pub, "edges", "edges-000.bin.b64.txt"), _b64(good[:-4]))
    fmt(EdgeStore(pub), "decoded length disagrees with the header (4 bytes fewer)")
    # the same disagreement with a block that is VALID in itself: only the header's length can refuse it
    def wrong_size(h):
        for e in h["files"]:
            if e["file"] == "edges-000.bin":
                e["bytes"] += 4
    fmt(store_with("len3", good, header_edit=wrong_size), "a valid block whose length is not the header's `bytes`")
    # a header entry with no `bytes` carries no expectation: trailing bytes are then caught by the format itself
    def nobytes(h):
        for e in h["files"]:
            e.pop("bytes", None)
    _true(store_with("nb", good, header_edit=nobytes).get(0)["ok"], "no `bytes` in the header: no length expectation")
    fmt(store_with("nb2", good + b"\0\0\0\0", header_edit=nobytes), "trailing bytes beyond the padded length")
    # base64 padding is as strict as rests.js's atob: a text that already holds an `=` is never padded further
    # (`QQ=` is 3 mod 4 with one `=`, which atob refuses); a block of raw length 1 mod 3 encodes to `XX==`, and `XX=` is not that block
    for extra in range(0, 12):
        rows = [list(r) for r in out_rows[0:5]]
        rows[0] = rows[0] + [(t, 2) for t in range(extra % 5 + 1)] * (extra // 5 + 1)
        cand = _enc_block(0, rows, in_rows[0:5])
        if len(cand) % 3 == 1:
            break
    _eq(len(cand) % 3, 1, "the padding fixture: a block of raw length 1 mod 3")
    full = base64.b64encode(cand).decode("ascii")
    _true(full.endswith("==") and not full.endswith("==="), "its text ends in two `=`")
    _true(store_with("pad_ok", cand, text=full + "\n").get(0)["ok"], "the well-padded text reads")
    _true(store_with("pad_none", cand, text=full.rstrip("=") + "\n").get(0)["ok"], "a text with no `=` at all is still padded (as atob does)")
    fmt(store_with("pad_one", cand, text=full[:-1] + "\n"), "one `=` where two are needed: format, as rests.js (atob throws)")
    fmt(store_with("pad_qq", None, text="QQ=\n"), "QQ= is a format error")
    # block-level format errors
    fmt(store_with("magic", b"XDG1" + good[4:]), "bad magic")
    fmt(store_with("first", good[:4] + struct.pack("<I", 5) + good[8:]), "first star does not match the block number")
    fmt(store_with("count", good[:8] + struct.pack("<I", 4) + good[12:]), "count does not match the block")
    fmt(store_with("short", good[:11]), "shorter than 12 bytes")
    fmt(store_with("trunc", good[:-8]), "truncated block")
    fmt(store_with("b64", None, text="@@@ not base64 @@@\n"), "not base64")
    fmt(store_with("empty", None, text=""), "empty block file")
    # offsets: first offset must be 0, offsets must not decrease
    fmt(store_with("off0", good[:12] + struct.pack("<I", 1) + good[16:]), "first offset not 0")
    off = list(struct.unpack("<6I", good[12:36]))
    off[2], off[3] = off[3] + 1, off[2]
    fmt(store_with("offdec", good[:12] + struct.pack("<6I", *off) + good[36:]), "offsets decrease")
    # a target out of range and a flag out of range
    tpos = 12 + 4 * 6
    fmt(store_with("tgt", good[:tpos] + struct.pack("<I", 12) + good[tpos + 4:]), "target >= star_file_nodes")
    m = struct.unpack("<I", good[12 + 4 * 5:12 + 4 * 6])[0]
    fpos = tpos + 4 * m
    for bad_flag in (0, 4):
        fmt(store_with("flag%d" % bad_flag, good[:fpos] + bytes([bad_flag]) + good[fpos + 1:]), "flag %d" % bad_flag)
    # header-level format errors
    def hdr_set(**kw):
        def edit(h):
            h.update(kw)
        return edit
    fmt(store_with("h1", header_edit=hdr_set(block=0)), "block < 1")
    fmt(store_with("h2", header_edit=hdr_set(block="5")), "block not an integer")
    fmt(store_with("h3", header_edit=hdr_set(star_file_nodes=0)), "star_file_nodes < 1")
    fmt(store_with("h4", header_edit=hdr_set(files={"x": 1})), "files not a list")
    fmt(store_with("h5", header_edit=lambda h: h.pop("block")), "block missing")
    def drop_block1(h):
        h["files"] = [e for e in h["files"] if e["file"] != "edges-001.bin"]
    fmt(store_with("h6", header_edit=drop_block1), "block 1 not listed in the header", i=7)
    pub = os.path.join(tmp, "h7")
    _make_edges(pub, 5, out_rows, in_rows)
    _write(os.path.join(pub, "edges", "header.json"), json.dumps([1, 2]))
    fmt(EdgeStore(pub), "header is a JSON list")
    # a different star count in the header than the blocks hold
    fmt(store_with("h8", header_edit=hdr_set(star_file_nodes=11)), "star_file_nodes disagrees with the last block's count", i=10)


@_case("RK-NAME")
def _t_name(tmp):
    pub, _src, _o = _make_world(os.path.join(tmp, "w"))
    sky = Sky(pub)
    _eq(sky.find("New.L.helper"), (1, None), "full name")
    _eq(sky.find("_private.New.Mod.0.New.L.hidden"), (6, None), "full private name")
    _eq(sky.find("New.L.hidden"), (6, None), "public name of a private declaration")
    _eq(sky.find("3"), (3, None), "star index")
    _eq(sky.find("0"), (0, None), "star index 0")
    for bad in ("New.L.hel", "helper", "L.helper", "New.L.helperx", "new.l.helper", "99", "12", "", "New.L"):
        i, why = sky.find(bad)
        _true(i is None and why, "unknown name %r is reported, not guessed (got %r, %r)" % (bad, i, why))
    i, why = sky.find("New.L.dup")
    _true(i is None and "ambiguous" in why, "a public name shared by two stars is ambiguous (got %r, %r)" % (i, why))
    _eq(sky.find("_private.New.A.0.New.L.dup"), (10, None), "the full name of one of two duplicates")
    _eq(sky.find("_private.New.B.0.New.L.dup"), (11, None), "the full name of the other")
    _eq(sky.public(6), "New.L.hidden", "public name")


@_case("RK-USES-DEF")
def _t_uses_def(tmp):
    for kw in ("def", "abbrev", "structure", "class", "instance", "inductive", "opaque"):
        _true(is_definition("/-- A doc. -/\n%s Foo : Type := Nat" % kw, "Lemma 1"), "%s is a definition" % kw)
    _true(is_definition("/-- Doc. -/\n@[simp, inline]\nprivate noncomputable def f := 1", "Lemma 1"), "attributes and modifiers")
    _true(is_definition("/-- Doc. -/\n@[reducible] protected abbrev A := Nat", "Lemma 1"), "attribute then modifier then abbrev")
    _true(is_definition("/-- Doc. -/\nscoped instance : Foo := x", "Lemma 1"), "scoped instance")
    _true(is_definition("def f := 1", "Lemma 1"), "no doc-string")
    _true(is_definition("/-- Doc. -/\n  -- a comment\ndef f := 1", "Lemma 1"), "a comment before the keyword")
    for kw in ("theorem", "lemma", "example"):
        _true(not is_definition("/-- A doc. -/\n%s foo : True := by" % kw, "Lemma 1"), "%s is not a definition" % kw)
    _true(not is_definition("/-- This is about a def and a structure. -/\nlemma class_foo : True := by", "Lemma 1"),
          "the word def inside the doc-string, and class inside the name, do not count")
    _true(not is_definition("/-- Doc. -/\n@[simp, def_like] theorem t : True := by", "Lemma 1"), "a keyword inside an attribute does not count")
    _true(not is_definition("/-- Doc. -/\nlemma l : True := by", "Lemma 1.1"), "an ordinary lemma")
    _true(is_definition("/-- Doc. -/\nlemma l : True := by", "Definition 1.2.3"), "a display name `Definition 1.2.3`")
    for w in ("Definition", "Structure", "Abbreviation", "Class", "Instance", "Inductive"):
        _true(is_definition("lemma l : True := by", "%s 4.5" % w), "display name %s" % w)
    _true(not is_definition("lemma l : True := by", "Lemma Definition"), "only the first word of the display name counts")


def _kit_uses(out):
    """(uses, notation) star names read off the `kit` output."""
    uses, notation, mode = [], None, None
    for ln in out.split("\n"):
        if ln.startswith("USES"):
            mode = "u"
        elif ln.startswith("NOTATION"):
            mode = "n"
            notation = [x.strip().split(" ")[0] for x in ln.split(":", 1)[1].split(", ")] if ":" in ln and ln.split(":", 1)[1].strip() else []
        elif ln.startswith("USED BY"):
            mode = None
        elif mode == "u":
            m = re.match(r"- (P|S\+P) (\S+) ", ln)
            if m:
                uses.append(m.group(2))
    return uses, notation


@_case("RK-USES")
def _t_uses(tmp):
    pub, src, _o = _make_world(os.path.join(tmp, "w"))
    code, out, err = _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "o")])
    _eq(code, 0, "kit exits 0 (stderr %r)" % err)
    uses, notation = _kit_uses(out)
    _eq(sorted(uses), sorted(["New.L.helper", "New.L.both", "New.L.hidden", "New.L.def_word", "New.L.lastlemma"]), "USES: proof bit, no definition")
    _eq(sorted(notation), sorted(["New.D.Box", "New.D.Wrap", "New.L.shown_def"]), "NOTATION: the definitions")
    _true("New.L.stmt_only" not in uses and "New.L.stmt_only" not in notation, "a statement-only use (flag 1) is in neither list")
    _true("- S+P New.L.both" in out and "- P New.L.helper" in out, "S+P marks a use in both the statement and the proof")


def _null_world(root, nulls):
    """The fixture sky with the records of the stars `nulls` replaced by null (as star 1323 of the real sky)."""
    pub, src, _o = _make_world(root)
    p = os.path.join(pub, "lean", "000.json")
    recs = json.loads(_read(p))
    for i in nulls:
        recs[i] = None
    _write(p, json.dumps(recs))
    return pub, src


@_case("RK-LETTER")
def _t_letter(tmp):
    pub, src, _o = _make_world(os.path.join(tmp, "w"))
    code, out, err = _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "o")])
    _eq(code, 0, "kit exits 0 (stderr %r)" % err)
    _eq(out.count(FREE_LETTER), 1, "the FREE LETTER line is printed once")
    _true(out.rindex("\nUSED BY:") < out.index(FREE_LETTER), "it comes after USED BY")
    tail = out[out.index(FREE_LETTER) + len(FREE_LETTER):].split("\n")
    _true(all(not ln.strip() or ln.startswith("SKELETON written") for ln in tail), "it is the last block of the kit (only the SKELETON line follows)")
    for w in ("notation table", "code spans", "Lean source"):
        _true(w in FREE_LETTER, "the line names the %s" % w)


@_case("RK-NULLREC")
def _t_nullrec(tmp):
    # a null record is "no record", not an error; a record of the wrong shape that is not null stays a format error (exit 2)
    pub, src = _null_world(os.path.join(tmp, "n6"), [6])
    _eq(Sky(pub).record(6), None, "a null record reads as no record")
    _true(Sky(pub).record(1) is not None, "the other records read")
    out = os.path.join(tmp, "o6")
    code, so, err = _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", out])
    _eq(code, 0, "kit on a star whose proof uses a no-record star exits 0 (stderr %r)" % err)
    uses, notation = _kit_uses(so)
    _eq(sorted(uses), sorted(["New.L.helper", "New.L.both", "New.L.hidden", "New.L.def_word", "New.L.lastlemma"]), "the no-record use is still a use")
    _true("- P New.L.hidden [Lemma 1.4] (no source record)" in so, "listed with (no source record) in place of file:line (%r)" % so)
    _eq(sorted(notation), sorted(["New.D.Box", "New.D.Wrap", "New.L.shown_def"]), "a no-record lemma is not a definition")
    t = _read(os.path.join(out, "New.Top.main_thm.md"))
    _true("- TODO hidden: TODO {lean New.L.hidden}" in t.split("\n"), "its Uses line is written as for any other use")
    # decided from the display name alone: a no-record star shown as a Definition is notation
    pub7, src7 = _null_world(os.path.join(tmp, "n7"), [7])
    code, so, err = _run(["kit", "New.Top.main_thm", "--pub", pub7, "--src", src7, "--out", os.path.join(tmp, "o7")])
    _eq(code, 0, "kit with a no-record definition exits 0 (stderr %r)" % err)
    uses, notation = _kit_uses(so)
    _eq(sorted(notation), sorted(["New.D.Box", "New.D.Wrap", "New.L.shown_def"]), "the no-record star with display `Definition ...` is in NOTATION")
    _true("New.L.shown_def" not in uses, "and not in USES")
    # kit on the no-record star itself: exit 1, one line, nothing written
    o2 = os.path.join(tmp, "o2")
    code, so, err = _run(["kit", "New.L.hidden", "--pub", pub, "--src", src, "--out", o2])
    _eq((code, so, err.strip()), (1, "", "no source record for New.L.hidden"), "kit on a no-record star")
    _true(not os.path.exists(o2), "nothing written")
    # doc: A, the no-record line, B; exit 1
    code, so, err = _run(["doc", "New.L.helper", "New.L.hidden", "New.L.both", "--pub", pub])
    _eq(code, 1, "doc with a no-record name exits 1")
    _true("New.L.hidden: no source record" in so, "the no-record line is printed (%r)" % so)
    a, mid, b = so.find("New.L.helper"), so.find("New.L.hidden: no source record"), so.find("New.L.both")
    _true(0 <= a < mid < b, "A, then the no-record line, then B (%r)" % so)
    # a record of the wrong SHAPE that is not null stays a format error: exit 2
    p = os.path.join(pub, "lean", "000.json")
    recs = json.loads(_read(p))
    recs[6] = ["Main.lean", 1]
    _write(p, json.dumps(recs))
    code, so, err = _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "o3")])
    _eq(code, 2, "a record of the wrong shape: exit 2")
    code, so, err = _run(["doc", "New.L.hidden", "--pub", pub])
    _eq(code, 2, "doc on a record of the wrong shape: exit 2")


@_case("RK-STEPS-WINDOW")
def _t_window(tmp):
    L = ["thm : x := by", "  a", "", "  b", "", "", "next", "  stray"]
    _eq(proof_window(L, 1), (2, 4), "interior blank kept, trailing blanks trimmed, stops at an unindented line")
    L = ["thm := by", "  a", "  b"]       # no trailing newline: the last line is part of the proof
    _eq(proof_window(L, 1), (2, 3), "last line of a file with no final newline")
    L = ["thm := by", "", "  a", "x"]
    _eq(proof_window(L, 1), (2, 3), "the window starts at statement_last_line + 1 even when that line is blank")
    a, b = proof_window(["thm := foo", "next"], 1)
    _true(b < a, "no proof lines: an empty window")


@_case("RK-TERM")
def _t_term(tmp):
    T = "New.zeta_zeros_on_line New.grh"
    _eq(term_proof("theorem riemannHypothesis : RiemannHypothesis := " + T), T, "the text after the top-level :=")
    _eq(term_proof("theorem t (x : Nat := 3) : P := foo x"), "foo x", "a := inside brackets is not the proof's")
    _eq(term_proof("theorem t (x : Nat := 3) : P :="), None, "only a default argument, nothing after the real :=")
    _eq(term_proof("theorem t : let n := 1; P n := foo"), "foo", "a := of a let is not the proof's")
    _eq(term_proof("theorem t : P := foo -- why := not"), "foo", "a trailing comment is not the proof")
    _eq(term_proof("theorem t : P :=   -- the proof follows"), None, "a comment after := is no proof")
    _eq(term_proof("axiom ax : True"), None, "no := at all")
    _eq(term_proof("theorem t : P :="), None, "nothing after :=")
    _eq(term_proof('theorem t : "a:=b" = s := foo'), "foo", "a := inside a string before the real one is skipped")
    _eq(term_proof('theorem t : "a\\"b:=c" = s := foo'), "foo", "an escaped quote does not end the string before the real :=")
    _eq(term_proof("axiom a : P -- x := y"), None, "a -- comment before any := hides the := after it")
    _eq(term_proof("theorem t : P := /- c -/"), None, "a := followed only by a block comment is empty")
    _eq(term_proof('theorem t : P := f "a--b"'), 'f "a--b"', "a -- inside a string after := is not a comment")
    _eq(term_proof('theorem t : P := f "a--b" -- why'), 'f "a--b"', "the trailing comment is cut after the string")
    pub, src, _o = _make_world(os.path.join(tmp, "w"))
    out = os.path.join(tmp, "drafts")
    code, so, err = _run(["kit", "New.D.Wrap", "--pub", pub, "--src", src, "--out", out])
    _eq(code, 0, "term-mode kit exits 0 (stderr %r)" % err)
    _true("proof 13-13" in so, "FILE line: proof 13-13 (got %r)" % so)
    proof = so.split("\nPROOF\n")[1].split("\n\nSTEPS")[0]
    _eq(proof, "   13  theorem term_ok : True := trivial", "PROOF prints the statement line with its number")
    t = _read(os.path.join(out, "New.D.Wrap.md"))
    _eq([ln for ln in t.split("\n") if re.match(r"\d+\. ", ln)], ["1. TODO {lean lines 13-13}"], "the single step cites the statement line")
    _eq([ln for ln in t.split("\n") if ln.startswith("- TODO") and "{lean " in ln], ["- TODO lastlemma: TODO {lean New.L.lastlemma}"],
        "USES computed from the edges as for any star")
    refusals, _rep = _load_checker().check_reading(os.path.join(out, "New.D.Wrap.md"), statement_id="New.D.Wrap")
    _eq(refusals, [], "the checker refuses nothing")
    for name in ("New.L.lastlemma", "New.L.def_word", "New.L.both"):
        o2 = os.path.join(tmp, "d2")
        code, _so, e = _run(["kit", name, "--pub", pub, "--src", src, "--out", o2])
        _true(code == 1 and len(e.strip().split("\n")) == 1 and "no proof lines follow line" in e, "%s: refused in one line (got %r)" % (name, e))
        _true(not os.path.exists(o2), "%s: no skeleton written" % name)


@_case("RK-REPO")
def _t_repo(tmp):
    pub, src, _o = _make_world(os.path.join(tmp, "w"))
    f = os.path.join(tmp, "r", "New.Top.main_thm.md")
    _write(f, _GOOD_READING)
    nowhere = os.path.join(tmp, "norepo")
    want = os.path.join(nowhere, "tools", "check_layered_readings.py")
    for argv in (["check", f, "--pub", pub, "--repo", nowhere], ["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "o"), "--repo", nowhere]):
        code, so, err = _run(argv)
        _eq(code, 2, "a repository with no checker is refused with exit 2 (%s)" % argv[0])
        _eq(so, "", "nothing on stdout (%s)" % argv[0])
        _true(len(err.strip().split("\n")) == 1 and want in err and "Traceback" not in err, "one line naming the path tried (%s, got %r)" % (argv[0], err))
    _true(not os.path.exists(os.path.join(tmp, "o")), "a refused kit wrote nothing")
    # the environment variable names the same thing; --repo wins over it
    old = os.environ.get("READKIT_REPO")
    try:
        os.environ["READKIT_REPO"] = nowhere
        code, so, err = _run(["check", f, "--pub", pub])
        _true(code == 2 and want in err and "Traceback" not in err, "READKIT_REPO is honoured (got %r, %r)" % (code, err))
        good = os.path.join(tmp, "repo")
        _write(os.path.join(good, "tools", "check_layered_readings.py"), _read(os.path.join(HERE, "check_layered_readings.py")))
        code, so, err = _run(["check", f, "--pub", pub, "--repo", good])
        _eq(code, 0, "--repo wins over READKIT_REPO and a copy of the checker there works (stderr %r)" % err)
    finally:
        if old is None:
            os.environ.pop("READKIT_REPO", None)
        else:
            os.environ["READKIT_REPO"] = old
    code, so, err = _run(["check", f, "--pub", pub])
    _eq(code, 0, "the default (the folder of this file) is unchanged (stderr %r)" % err)
    # a checker that cannot be loaded is one line too, never a traceback
    bad = os.path.join(tmp, "bad")
    _write(os.path.join(bad, "tools", "check_layered_readings.py"), "raise RuntimeError('boom')\n")
    code, so, err = _run(["check", f, "--pub", pub, "--repo", bad])
    _true(code == 2 and "Traceback" not in err and len(err.strip().split("\n")) == 1, "an unloadable checker: exit 2, one line (got %r, %r)" % (code, err))
    # an empty --repo is a usage error, never a fall-through to the default; a --repo that is a file names that path once
    for argv in (["check", f, "--pub", pub, "--repo", ""], ["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "oe"), "--repo", ""]):
        code, so, err = _run(argv)
        _true(code == 2 and so == "" and len(err.strip().split("\n")) == 1 and "Traceback" not in err and "--repo" in err,
              "an empty --repo is one line, exit 2 (%s, got %r, %r)" % (argv[0], code, err))
    for argv in (["check", f, "--pub", pub, "--repo", f], ["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "oe"), "--repo", f]):
        code, so, err = _run(argv)
        _true(code == 2 and so == "" and len(err.strip().split("\n")) == 1 and err.count(f) == 1 and "Traceback" not in err,
              "a --repo that is a file: one line naming it once, exit 2 (%s, got %r, %r)" % (argv[0], code, err))
    _true(not os.path.exists(os.path.join(tmp, "oe")), "a refused kit wrote nothing")
    # every way a checker can fail is one line and exit 2, never a traceback and never exit 1 (1 means the checker REFUSED the reading)
    variants = {"no_check_reading": ("x = 1\n", "has no check_reading"),
                "exits_at_import": ("import sys\nsys.exit(0)\n", "cannot be loaded"),
                "raises_at_import": ("raise RuntimeError('boom')\n", "RuntimeError"),
                "not_callable": ("check_reading = 5\n", "has no check_reading"),
                "raises_when_called": ("def check_reading(path, statement_id=None):\n    raise RuntimeError('boom')\n", "crashed on"),
                "exits_when_called": ("import sys\ndef check_reading(path, statement_id=None):\n    sys.exit(0)\n", "crashed on"),
                "returns_garbage": ("def check_reading(path, statement_id=None):\n    return 5\n", "wrong shape"),
                "returns_triple": ("def check_reading(path, statement_id=None):\n    return ([], [], [])\n", "wrong shape"),
                "part_not_iterable": ("def check_reading(path, statement_id=None):\n    return ([], 7)\n", "wrong shape"),
                "returns_none": ("def check_reading(path, statement_id=None):\n    return None\n", "wrong shape"),
                "returns_list": ("def check_reading(path, statement_id=None):\n    return [[], []]\n", "wrong shape"),
                "part_is_str": ("def check_reading(path, statement_id=None):\n    return (\"a refusal\", [])\n", "wrong shape")}
    for name, (body, said) in variants.items():
        repo = os.path.join(tmp, "v_" + name)
        _write(os.path.join(repo, "tools", "check_layered_readings.py"), body)
        for argv in (["check", f, "--pub", pub, "--repo", repo],
                     ["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "ov_" + name), "--repo", repo]):
            code, so, err = _run(argv)
            _true(code == 2 and "Traceback" not in err and len(err.strip().split("\n")) == 1 and said in err,
                  "%s, %s: exit 2, one line saying %r (got %r, %r)" % (name, argv[0], said, code, err))
            _true(not os.path.exists(os.path.join(tmp, "ov_" + name)), "%s: a crashed checker leaves no skeleton" % name)


@_case("RK-STEPS")
def _t_steps(tmp):
    # two or more comment blocks: steps start only at comments; the uncommented first tactic is step 1
    L = ["  intro x", "  -- first", "  simp", "  exact foo", "  -- second", "  -- more", "  rfl"]
    _eq(step_ranges(L, 1, 7), [(1, 1), (2, 4), (5, 7)], "two comment blocks")
    # the first tactic is itself commented: no step 1 apart
    L = ["  -- one", "  simp", "  exact g", "  -- two", "  rfl"]
    _eq(step_ranges(L, 1, 5), [(1, 3), (4, 5)], "two comment blocks, the first at the start")
    # exactly one comment block: a step at each top-level tactic line, the comment attached to the line it precedes
    L = ["  intro x", "  -- c", "  simp", "    nested", "  exact foo"]
    _eq(step_ranges(L, 1, 5), [(1, 1), (2, 4), (5, 5)], "one comment block: per tactic line")
    # no comment at all; blank lines belong to the step before them (contiguity)
    L = ["  a", "", "  b", "    c", "  d"]
    _eq(step_ranges(L, 1, 5), [(1, 2), (3, 4), (5, 5)], "no comments")
    # deeper-indented comments are not top-level
    L = ["  a", "    -- deep one", "    -- deep two", "  b"]
    _eq(step_ranges(L, 1, 4), [(1, 3), (4, 4)], "deeper comments do not start steps")
    # a window that starts at a blank line: the first step starts at a
    L = ["", "  a", "  b"]
    _eq(step_ranges(L, 1, 3), [(1, 2), (3, 3)], "the window start is the first step's start")
    # one single line
    _eq(step_ranges(["  rfl"], 1, 1), [(1, 1)], "one line")
    # more than 12 steps: smallest combined neighbouring span merged until 12 remain
    L = []
    for k in range(14):
        L.append("  t%d" % k)
        if k >= 2:
            L += ["    n%d" % k, "    m%d" % k]     # steps of span 1, 1, 3, 3, ...
    got = step_ranges(L, 1, len(L))
    _eq(len(got), 12, "twelve steps")
    _eq(got[0], (1, 5), "the first pair (1 + 1 = 2) then the new first and the next (2 + 3 = 5) are the smallest")
    _eq(got[1], (6, 8), "and the rest are untouched")
    # a different shape: the smallest pair is in the middle, not at the front
    L = []
    for k in range(13):
        L.append("  t%d" % k)
        if k != 6 and k != 7:
            L += ["    n%d" % k, "    m%d" % k]
    got = step_ranges(L, 1, len(L))
    _eq(len(got), 12, "twelve steps (13 given)")
    spans = [e - s + 1 for s, e in got]
    _eq((spans.count(3), spans.count(2), spans[6]), (11, 1, 2), "the two one-line steps t6, t7 merged into one of span 2, in the middle (spans %r)" % spans)
    # generic: contiguous, covering [a, b], at most 12, for a range of shapes
    for n in range(1, 40):
        L = []
        for k in range(n):
            L.append("  t%d" % k)
            L += ["    x"] * (k % 3)
        got = step_ranges(L, 1, len(L))
        _true(len(got) <= MAX_STEPS and got[0][0] == 1 and got[-1][1] == len(L), "bounds for n=%d" % n)
        _true(all(got[k][1] + 1 == got[k + 1][0] and got[k][0] <= got[k][1] for k in range(len(got) - 1)), "contiguous for n=%d" % n)


_GOOD_READING = """## What this proof uses
- Helper bound: the helper holds. {lean New.L.helper}
- Hidden lemma: it is available. {lean New.L.hidden}
- A Mathlib fact: it is cited from outside. {lean Mathlib.Algebra.Foo.bar}
- A missing New name: it is not a star. {lean New.Missing.thing}
- A short name: it has a suffix match. {lean helper}

## Proof
1. The goal is reflexive. {lean lines 3-5}
2. It closes by reflexivity. {lean lines 8-9}

## About this proof
The proof is short and closes by reflexivity.

## Not opened
- The proof of the helper.
"""


@_case("RK-SKELETON")
def _t_skeleton(tmp):
    pub, src, _o = _make_world(os.path.join(tmp, "w"))
    out = os.path.join(tmp, "drafts")
    code, so, err = _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", out])
    _eq(code, 0, "kit exits 0 (stderr %r)" % err)
    p = os.path.join(out, "New.Top.main_thm.md")
    t = _read(p)
    heads = [ln for ln in t.split("\n") if ln.startswith("## ")]
    _eq(heads, ["## What this proof uses", "## Proof", "## About this proof", "## Not opened"], "the four headings in order")
    uses = [ln for ln in t.split("\n") if ln.startswith("- TODO") and "{lean " in ln]
    _eq(uses, ["- TODO Helper bound: TODO {lean New.L.helper}", "- TODO Both uses: TODO {lean New.L.both}",
               "- TODO hidden: TODO {lean New.L.hidden}", "- TODO def_word: TODO {lean New.L.def_word}",
               "- TODO lastlemma: TODO {lean New.L.lastlemma}"], "one Uses line per USES entry, in edge order")
    steps = [ln for ln in t.split("\n") if re.match(r"\d+\. ", ln)]
    _eq(steps, ["1. TODO {lean lines 3-3}", "2. TODO {lean lines 4-7}", "3. TODO {lean lines 8-9}"], "one step per range")
    body = t.split("## About this proof")[1]
    _eq(body.split("## Not opened")[0].strip(), "TODO", "TODO in About")
    _eq(body.split("## Not opened")[1].strip(), "- TODO", "TODO in Not opened")
    ck = _load_checker()
    refusals, _rep = ck.check_reading(p, statement_id="New.Top.main_thm")
    _eq(refusals, [], "the checker refuses nothing")
    # never over an existing file
    before = _read(p)
    _write(p, before + "reader edits\n")
    edited = _read(p)
    code, so, err = _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", out])
    _eq(code, 1, "kit refuses to overwrite")
    _eq(_read(p), edited, "the existing file is untouched")
    # lookup by index writes the same public name
    out2 = os.path.join(tmp, "drafts2")
    code, _so, _e = _run(["kit", "0", "--pub", pub, "--src", src, "--out", out2])
    _eq((code, os.path.exists(os.path.join(out2, "New.Top.main_thm.md"))), (0, True), "by index")
    code, _so, e = _run(["kit", "New.L.nope", "--pub", pub, "--src", src, "--out", out2])
    _true(code == 1 and "NOT A STAR" in e and not os.path.exists(os.path.join(out2, "New.L.nope.md")), "an unknown name: one refusal, no file")
    code, _so, e = _run(["kit", "New.L.lastlemma", "--pub", pub, "--src", src, "--out", out2])
    _true(code == 1 and e.strip() and not os.path.exists(os.path.join(out2, "New.L.lastlemma.md")), "an empty proof window: refused, no file (got %r)" % e)
    code, _so, e = _run(["kit", "New.L.stmt_only", "--pub", pub, "--src", src, "--out", out2])
    _true(code == 2 and e.strip() and not os.path.exists(os.path.join(out2, "New.L.stmt_only.md")), "a source file that cannot be read: exit 2, no file (got %r)" % e)


@_case("RK-CHECK")
def _t_check(tmp):
    pub, _src, _o = _make_world(os.path.join(tmp, "w"))
    d = os.path.join(tmp, "r")
    f = os.path.join(d, "New.Top.main_thm.md")
    _write(f, _GOOD_READING)
    code, out, err = _run(["check", f, "--pub", pub])
    _eq(code, 0, "advisory names never refuse (stdout %r stderr %r)" % (out, err))
    lines = [ln for ln in out.split("\n") if "advisory" in ln]
    _eq(len(lines), 3, "one advisory line per name that is not a star (%r)" % lines)
    _true(any("not a star of the sky" in ln and "New.Missing.thing" in ln and "did you mean" not in ln for ln in lines), "a New. name: group, no suggestion")
    _true(any("outside the development" in ln and "Mathlib.Algebra.Foo.bar" in ln for ln in lines), "an outside name: group")
    _true(any("outside the development" in ln and ": helper" in ln and "did you mean New.L.helper" in ln for ln in lines),
          "a short name: did you mean the star that ends with it")
    _true(out.strip().split("\n")[-1].count("host build") == 1, "the final line says the host build decides")
    _true(not any("lines 3-5" in ln for ln in lines), "{lean lines ...} is not a name")
    # the checker's own refusals keep exit 1
    _write(f, _GOOD_READING.replace("## Not opened\n- The proof of the helper.\n", ""))
    code, out, err = _run(["check", f, "--pub", pub])
    _eq(code, 1, "a reading the repository checker refuses")
    _true("LREAD" in out, "the checker's refusal lines are printed (%r)" % out)
    # TODO: one line, exit 1
    _write(f, _GOOD_READING.replace("The goal is reflexive.", "TODO The goal."))
    code, out, err = _run(["check", f, "--pub", pub])
    _eq(code, 1, "a TODO left")
    todo = [ln for ln in (out + err).split("\n") if "TODO" in ln]
    _eq(len(todo), 1, "one line about it (%r)" % (out + err))
    # the statement id must be a star
    g = os.path.join(d, "New.Not.a_star.md")
    _write(g, _GOOD_READING)
    code, out, err = _run(["check", g, "--pub", pub])
    _eq(code, 1, "a reading of a non-star cannot be placed")
    _true("not a star" in (out + err), "and says why")
    # an unreadable reading is the user's input, not a checker crash: exit 2, the 'cannot read' line, never the word crashed
    bad = os.path.join(d, "New.Top.bad.md")
    with open(bad, "wb") as fh:
        fh.write(b"\xff\xfe not utf-8\n")
    for p, what in ((os.path.join(d, "missing.md"), "a missing reading"), (bad, "a reading that is not UTF-8")):
        code, out, err = _run(["check", p, "--pub", pub])
        _eq(code, 2, what + ": exit 2")
        _true(err.startswith("readkit: cannot read") and "crashed" not in err and "Traceback" not in err and len(err.strip().split("\n")) == 1,
              "%s: one 'cannot read' line, not 'crashed' (got %r)" % (what, err))
        _eq(out, "", what + ": nothing on stdout")
    # did-you-mean: at most three, sorted
    pub2 = os.path.join(tmp, "w2")
    names = ["New.Z.dupx", "New.A.dupx", "New.M.dupx", "New.B.dupx", "New.Top.main_thm"]
    _write(os.path.join(pub2, "stars.json"), json.dumps({"names": names, "display": ["Lemma %d" % k for k in range(5)]}))
    _write(os.path.join(pub2, "lean", "000.json"), json.dumps([["Main.lean", 1, 2, "x", 0]] * 5))
    h = os.path.join(d, "New.Top.main_thm.md")
    _write(h, _GOOD_READING.replace("{lean helper}", "{lean dupx}").replace("{lean New.L.helper}", "{lean New.A.dupx}")
           .replace("{lean New.L.hidden}", "{lean New.B.dupx}"))
    code, out, err = _run(["check", h, "--pub", pub2])
    _eq(code, 0, "advisory only")
    _true(any("did you mean New.A.dupx, New.B.dupx, New.M.dupx" in ln and "New.Z.dupx" not in ln for ln in out.split("\n")),
          "three suggestions, sorted, the fourth left out (%r)" % out)


@_case("RK-DOC")
def _t_doc(tmp):
    pub, _src, _o = _make_world(os.path.join(tmp, "w"))
    code, out, err = _run(["doc", "New.L.helper", "--pub", pub])
    _eq(code, 0, "a star")
    _true("[Lemma 1.1]" in out and "Main.lean:1-2" in out, "display name and file:first-last (%r)" % out)
    _true("**Helper bound.** The helper holds. A second sentence." in out, "the whole doc-string")
    code, out, err = _run(["doc", "New.L.helper", "New.Nope.x", "New.L.hidden", "--pub", pub])
    _eq(code, 1, "one name that is not a star: exit 1")
    _true("NOT A STAR" in out and "New.Nope.x" in out, "NOT A STAR names it")
    _true(out.count("Main.lean:1-2") == 2, "the other names are still printed")
    code, out, _e = _run(["doc", "7", "--pub", pub])
    _true(code == 0 and "[Definition 1.2.3]" in out, "by index")
    code, out, _e = _run(["doc", "New.L.dup", "--pub", pub])
    _true(code == 1 and "NOT A STAR" in out and "ambiguous" in out, "an ambiguous public name is not guessed")


@_case("RK-READONLY")
def _t_readonly(tmp):
    pub, src, _o = _make_world(os.path.join(tmp, "w"))
    before = (_tree_hash(pub), _tree_hash(src))
    store = EdgeStore(pub)
    for i in list(range(12)) + [-1, 99]:
        store.get(i)
    _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", os.path.join(tmp, "o")])
    _run(["doc", "0", "1", "--pub", pub])
    f = os.path.join(tmp, "r", "New.Top.main_thm.md")
    _write(f, _GOOD_READING)
    _run(["check", f, "--pub", pub])
    _eq((_tree_hash(pub), _tree_hash(src)), before, "pub and src hash the same after every command")
    for inside in (os.path.join(pub, "drafts"), os.path.join(src, "drafts"), pub, os.path.join(pub, "..", "pub", "x")):
        code, _o2, _e2 = _run(["kit", "New.Top.main_thm", "--pub", pub, "--src", src, "--out", inside])
        _true(code != 0, "an --out folder inside pub or src is refused: %s" % inside)
    _eq((_tree_hash(pub), _tree_hash(src)), before, "and nothing was written there")


@_case("RK-FLOOR")
def _t_floor(tmp):
    here = os.path.abspath(__file__)
    r = subprocess.run([sys.executable, here, "--help"], capture_output=True, text=True, timeout=60, cwd=tmp)
    _true(r.returncode == 0 and "usage" in r.stdout and r.stderr == "", "--help is harmless")
    _eq(os.listdir(tmp), [], "--help wrote nothing")
    src = _read(here)
    body = src.split('"""', 2)[2].lstrip("\n")
    _true(body.startswith('import sys\nif sys.version_info[:2] < (3, 12):\n    raise SystemExit("readkit.py: needs Python 3.12'),
          "the guard is the first statement after the docstring")


_A_LEAN = ["theorem foo (x : Nat) : x = x := by",       # 1
           "  intro h   ",                               # 2 (trailing spaces)
           "  exact a.b  x",                             # 3
           "  exact axb x",                              # 4
           "  rfl",                                      # 5
           "-- Alpha   Beta",                            # 6
           "lemma foo2 : True := trivial",               # 7
           "  simp",                                     # 8
           "  exact foo",                                # 9
           "end"]                                        # 10


def _cite_world(tmp):
    """A tiny --src folder written by the case: A.lean (10 lines above), sub/B.lean (3), C.lean (8, `needle` on lines 2 and 6), bad.lean
    (not UTF-8), dir.lean (a directory); and tmp/out.lean outside the folder."""
    src = os.path.join(tmp, "src")
    _write(os.path.join(src, "A.lean"), "\n".join(_A_LEAN) + "\n")
    _write(os.path.join(src, "sub", "B.lean"), "def one := 1\ndef two := 2\ndef three := 3\n")
    _write(os.path.join(src, "C.lean"), "\n".join(["c1", "needle", "c3", "c4", "c5", "needle here", "c7", "c8"]) + "\n")
    _write(os.path.join(src, "bad.lean"), b"\xff\xfe bad\n")
    os.makedirs(os.path.join(src, "dir.lean"), exist_ok=True)
    _write(os.path.join(tmp, "out.lean"), "x\n")
    return src


def _one_err(res, what):
    code, out, err = res
    _eq(code, 2, what + ": exit 2")
    _eq(out, "", what + ": nothing on stdout")
    _true(err.startswith("readkit: ") and err.count("\n") == 1 and err.endswith("\n"), what + ": one `readkit: ` stderr line (%r)" % err)
    _true("Traceback" not in err, what + ": no traceback")


@_case("RK-CITE-MATCH")
def _t_cite_match(tmp):
    src = _cite_world(tmp)
    code, out, err = _run(["cite", "A.lean", "exact", "--src", src])
    _eq(out, "A.lean:3:   exact a.b  x\nA.lean:4:   exact axb x\nA.lean:9:   exact foo\n3 matches\n", "FILE:LINE: TEXT, indent kept, then N matches")
    _eq((code, err), (0, ""), "exit 0, nothing on stderr")
    code, out, _e = _run(["cite", "A.lean", "intro", "--src", src])
    _eq(out, "A.lean:2:   intro h\n1 match\n", "trailing whitespace removed; `1 match`")
    _eq(code, 0, "exit 0")
    code, out, _e = _run(["cite", "sub/B.lean", "two", "--src", src])
    _eq((code, out), (0, "sub/B.lean:2: def two := 2\n1 match\n"), "FILE as typed, relative to --src")
    absf = os.path.join(src, "sub", "B.lean")
    code, out, _e = _run(["cite", absf, "three"])
    _eq((code, out), (0, "%s:3: def three := 3\n1 match\n" % absf), "an absolute FILE without --src, as typed")
    code, out, _e = _run(["cite", absf, "three", "--src", os.path.join(src, "sub")])
    _eq((code, out), (0, "%s:3: def three := 3\n1 match\n" % absf), "an absolute FILE is not put under --src")
    here = os.getcwd()
    os.chdir(os.path.join(src, "sub"))
    try:
        code, out, _e = _run(["cite", "B.lean", "one"])
    finally:
        os.chdir(here)
    _eq((code, out), (0, "B.lean:1: def one := 1\n1 match\n"), "a relative FILE without --src is relative to the cwd")
    code, out, _e = _run(["--src", src, "cite", "A.lean", "end"])
    _true(code == 2, "the command comes first")


@_case("RK-CITE-LITERAL")
def _t_cite_literal(tmp):
    src = _cite_world(tmp)
    code, out, _e = _run(["cite", "A.lean", "a.b", "--src", src])
    _eq((code, out), (0, "A.lean:3:   exact a.b  x\n1 match\n"), "a literal `a.b` does not match `axb`")
    code, out, _e = _run(["cite", "A.lean", "a.b", "--src", src, "--regex"])
    _eq((code, out), (0, "A.lean:3:   exact a.b  x\nA.lean:4:   exact axb x\n2 matches\n"), "--regex: `a.b` matches both")
    code, out, _e = _run(["cite", "A.lean", "^ +rfl$", "--regex", "--src", src])
    _eq((code, out), (0, "A.lean:5:   rfl\n1 match\n"), "--regex is a search per line, anchors apply to the line")
    code, out, _e = _run(["cite", "A.lean", "^ +rfl$", "--src", src])
    _eq((code, out), (1, "0 matches\n"), "the same text without --regex is literal and matches nothing")
    code, out, _e = _run(["cite", "A.lean", "(x : Nat)", "--src", src])
    _eq((code, out), (0, "A.lean:1: theorem foo (x : Nat) : x = x := by\n1 match\n"), "regex metacharacters are literal")
    code, out, _e = _run(["cite", "A.lean", "alpha", "--src", src])
    _eq((code, out), (1, "0 matches\n"), "a literal match is case-sensitive")
    code, out, _e = _run(["cite", "A.lean", "-- Alpha", "--src", src])
    _eq((code, out), (0, "A.lean:6: -- Alpha   Beta\n1 match\n"), "a pattern may start with dashes (a Lean comment)")


@_case("RK-CITE-ZERO")
def _t_cite_zero(tmp):
    src = _cite_world(tmp)
    for argv in (["cite", "A.lean", "nonexistent", "--src", src], ["cite", "A.lean", "zz+", "--src", src, "--regex"]):
        code, out, err = _run(argv)
        _eq((code, out, err), (1, "0 matches\n", ""), "zero matches: `0 matches`, exit 1, never silent (%s)" % argv[2])


@_case("RK-CITE-ERR")
def _t_cite_err(tmp):
    src = _cite_world(tmp)
    _one_err(_run(["cite", "nofile.lean", "x", "--src", src]), "a missing file")
    _one_err(_run(["cite", "nofile.lean", "x"]), "a missing file, no --src")
    _one_err(_run(["cite", "dir.lean", "x", "--src", src]), "a directory")
    _one_err(_run(["cite", "bad.lean", "bad", "--src", src]), "a non-UTF-8 file")
    _one_err(_run(["cite", "A.lean", "(", "--src", src, "--regex"]), "a bad regex")
    _one_err(_run(["cite", "A.lean", "--src", src]), "a missing PATTERN")
    _one_err(_run(["cite", "--src", src]), "a missing FILE")
    _one_err(_run(["cite"]), "no argument")
    _one_err(_run(["cite", "A.lean", "x", "--src"]), "--src without a value")


@_case("RK-CITE-READONLY")
def _t_cite_readonly(tmp):
    src = _cite_world(tmp)
    before = _tree_hash(tmp)
    codes = [_run(argv)[0] for argv in (["cite", "A.lean", "exact", "--src", src], ["cite", "A.lean", "a.b", "--src", src, "--regex"],
                                        ["cite", "A.lean", "nothing", "--src", src], ["cite", "nofile.lean", "x", "--src", src],
                                        ["cite", "bad.lean", "x", "--src", src])]
    _eq(codes, [0, 0, 1, 2, 2], "the commands ran (so the hash below says something)")
    _eq(_tree_hash(tmp), before, "the tree is byte-identical after every cite run")


def _blocks(out):
    """[[draft line, 'PATH:N' (or the cite as written), [indented lines]]] from check-cites stdout, in order."""
    blocks, cur = [], None
    for ln in out.split("\n"):
        m = re.match(r"^(\d+): (.+)$", ln)
        if m:
            cur = [int(m.group(1)), m.group(2), []]
            blocks.append(cur)
        elif ln.startswith("  ") and cur is not None:
            cur[2].append(ln)
        else:
            cur = None
    return blocks


def _cc(tmp, draft_lines, src=None):
    """Write a draft (a list of lines) and run check-cites on it against the cite world: (code, out, err, blocks)."""
    src = src or _cite_world(tmp)
    d = os.path.join(tmp, "draft.md")
    _write(d, "\n".join(draft_lines) + "\n")
    code, out, err = _run(["check-cites", d, "--src", src])
    return code, out, err, _blocks(out)


def _mk(text):
    """`text` inside the marker pair; every case builds its drafts from the constants, never from a literal."""
    return MARK_OPEN + text + MARK_CLOSE


def _numbered(n, special):
    """n lines `l1`..`ln`, the lines named in `special` replaced."""
    return [special.get(k, "l%d" % k) for k in range(1, n + 1)]


def _stem_world(tmp):
    """The cite world plus deep/er/FooBar.lean (14 lines: `text` on line 12, `more` on 13, `end FooBar` on 14)."""
    src = _cite_world(tmp)
    _write(os.path.join(src, "deep", "er", "FooBar.lean"), "\n".join(_numbered(14, {12: "  text here", 13: "  more", 14: "end FooBar"})) + "\n")
    return src


@_case("RK-CC-PARSE")
def _t_cc_parse(tmp):
    code, out, err, bl = _cc(tmp, ["x A.lean:3 and sub/B.lean:1-2 end",
                                   "bare line 4 and \"A.lean\" and A.lean: 5 and A.leanx:3 and /A.lean:3 and ../A.lean:3 and .A.lean:3",
                                   "tail A.lean:3, then A.lean:5.",
                                   "",
                                   "xA.lean:3"])
    _eq([(b[0], b[1]) for b in bl], [(1, "A.lean:3"), (1, "sub/B.lean:1-2"), (3, "A.lean:3"), (3, "A.lean:5"), (5, "xA.lean:3")],
        "cites in order, per draft line; bare `line N`, a space after the colon, an absolute or `..` start are not cites")
    _true(out.rstrip("\n").endswith("5 cites, 1 failed, 4 unchecked"), "five cites, xA.lean does not exist (%r)" % out)
    code, out, err, bl = _cc(tmp, ["Only prose, line 3 of the file, and \"exact\" at line 4."])
    _eq(out, "0 cites\n", "no cite: exactly `0 cites`")


@_case("RK-CC-WORDS")
def _t_cc_words(tmp):
    code, out, err, bl = _cc(tmp, ["at A.lean:3 " + _mk("exact   a.b x"),                       # 1 whitespace collapsed both sides
                                   "at A.lean:2 " + _mk("  intro h "),                          # 2 trimmed
                                   "at A.lean:6 " + _mk("ALPHA BETA"),                          # 3 case-sensitive
                                   "at A.lean:6 " + _mk("Alpha Beta"),                          # 4 collapsed source
                                   "see A.lean:2 " + _mk("intro h"),                            # 5 listed as words
                                   "see A.lean:2 only",                                         # 6 no marker: unchecked
                                   "at A.lean:3-4 " + _mk("exact axb x"),                       # 7 range: any line N..M
                                   "at A.lean:3-4 " + _mk("rfl"),                               # 8 range: not on lines 3-4
                                   "A.lean:2 " + _mk("intro h") + " and A.lean:9 " + _mk("intro h")])  # 9 each cite owns its marker
    st = {b[0]: b[2][-1] for b in bl}
    _eq(st[1], "  ok", "whitespace runs collapse on both sides")
    _eq(st[2], "  ok", "a marker's words are trimmed")
    _true(st[3].startswith("  FAIL "), "comparison is case-sensitive (%s)" % st[3])
    _eq(st[4], "  ok", "the source's whitespace runs collapse")
    _eq(st[5], "  ok", "a marker after the cite is its words")
    _eq([ln for ln in bl[4][2] if "words:" in ln], ["  words: intro h"], "the words are listed without the marker")
    _eq(st[6], "  unchecked (no marker)", "no marker: unchecked")
    _eq(st[7], "  ok", "range: words on the second line of N-M")
    _true(st[8].startswith("  FAIL words not on line 3-4"), "range: words on neither line (%s)" % st[8])
    nine = [b for b in bl if b[0] == 9]
    _eq(len(nine), 2, "two cites on one draft line")
    _eq(nine[0][2][-1], "  ok", "the first cite is checked on its own marker")
    _true(nine[1][2][-1].startswith("  FAIL words not on line 9; found on line 2"), "the later cite is checked on its own marker (%s)" % nine[1][2][-1])


@_case("RK-CC-BLOCK")
def _t_cc_block(tmp):
    code, out, err, bl = _cc(tmp, ["The step is at A.lean:2 " + _mk("intro h") + ".",
                                   "Both at A.lean:3-4 " + _mk("exact a.b x") + " " + _mk("exact axb x") + ".",
                                   "Nothing marked at sub/B.lean:2."])
    _eq(out, "1: A.lean:2\n  source: intro h\n  words: intro h\n  ok\n"
             "2: A.lean:3-4\n  source: exact a.b x | exact axb x\n  words: exact a.b x\n  words: exact axb x\n  ok\n"
             "3: sub/B.lean:2\n  source: def two := 2\n  unchecked (no marker)\n"
             "3 cites, 0 failed, 1 unchecked\n", "the block format, cite by cite, then the summary")
    _eq((code, err), (0, ""), "exit 0 with an unchecked cite")


@_case("RK-CC-FAIL")
def _t_cc_fail(tmp):
    src = _cite_world(tmp)
    x = " " + _mk("x")
    code, out, err, bl = _cc(tmp, ["at nofile.lean:1" + x,                  # 1
                                   "at A.lean:11" + x,                      # 2
                                   "at A.lean:9-12" + x,                    # 3
                                   "at A.lean:11-12" + x,                   # 4
                                   "at sub/../../out.lean:1" + x,           # 5 outside, exists
                                   "at sub/../../nope.lean:1" + x,          # 6 outside, absent
                                   "at bad.lean:1" + x,                     # 7
                                   "at dir.lean:1" + x,                     # 8
                                   "at A.lean:5 " + _mk("Alpha Beta"),      # 9
                                   "at A.lean:5 " + _mk("zzz"),             # 10
                                   "at sub/../../out.lean:5" + x], src)     # 11 outside, line beyond end
    st = {b[0]: b[2][-1] for b in bl}
    _eq(len(bl), 11, "eleven cites")
    _eq(st[1], "  FAIL no such file", "no such file")
    _eq(st[2], "  FAIL line 11 beyond end (file has 10 lines)", "line beyond the end")
    _eq(st[3], "  FAIL line 12 beyond end (file has 10 lines)", "range: the end that is beyond")
    _eq(st[4], "  FAIL line 11 beyond end (file has 10 lines)", "range: the first end that is beyond")
    _eq(st[5], "  FAIL path outside --src", "an existing file outside --src is not read")
    _eq(st[6], "  FAIL path outside --src", "outside is decided before reading, not `no such file`")
    _eq(st[7], "  FAIL unreadable", "non-UTF-8")
    _eq(st[8], "  FAIL unreadable", "a directory")
    _true(st[9].startswith("  FAIL words not on line 5; found on line 6"), "found elsewhere (%s)" % st[9])
    _true(st[10].startswith("  FAIL words not on line 5; not found in file"), "not found in the file (%s)" % st[10])
    _eq(st[11], "  FAIL path outside --src", "outside is decided before the line count")
    _true(not [ln for b in bl if b[0] in (5, 6, 11) for ln in b[2] if ln.startswith("  source:")], "no source line for a file that was not read")
    _eq(out.rstrip("\n").split("\n")[-1], "11 cites, 11 failed, 0 unchecked", "every failure is counted, none is skipped")
    _eq(code, 1, "exit 1")


@_case("RK-CC-NEAREST")
def _t_cc_nearest(tmp):
    n = _mk("needle")
    code, out, err, bl = _cc(tmp, ["at C.lean:4 " + n,      # 2 and 6 are both 2 away: the lower
                                   "at C.lean:5 " + n,      # 6 is nearest
                                   "at C.lean:7 " + n,      # 6 is nearest (the first match in the file is 2)
                                   "at C.lean:8 " + n,
                                   "at C.lean:1 " + n,
                                   "at C.lean:2 " + _mk("c4"),
                                   "at C.lean:2 " + n])
    st = [b[2][-1] for b in bl]
    _true(st[0].startswith("  FAIL words not on line 4; found on line 2"), "a tie goes to the lower line, both numbers named (%s)" % st[0])
    _true(st[1].startswith("  FAIL words not on line 5; found on line 6"), "nearest, not first (%s)" % st[1])
    _true(st[2].startswith("  FAIL words not on line 7; found on line 6"), "nearest below the first match (%s)" % st[2])
    _true(st[3].startswith("  FAIL words not on line 8; found on line 6"), "nearest (%s)" % st[3])
    _true(st[4].startswith("  FAIL words not on line 1; found on line 2"), "nearest above (%s)" % st[4])
    _true(st[5].startswith("  FAIL words not on line 2; found on line 4"), "words found on one line only (%s)" % st[5])
    _eq(st[6], "  ok", "on the cited line")


@_case("RK-CC-SPANS")
def _t_cc_spans(tmp):
    code, out, err, bl = _cc(tmp, ["A.lean:2 " + _mk("intro h") + " " + _mk("zzz"),
                                   "A.lean:2 " + _mk("zzz") + " " + _mk("intro h"),
                                   "A.lean:2 " + _mk("intro h") + " " + _mk("zzz") + " " + _mk("qqq")])
    st = [b[2][-1] for b in bl]
    for k in (0, 1, 2):
        _true(st[k].startswith("  FAIL words not on line 2; not found in file") and "zzz" in st[k] and "intro h" not in st[k],
              "any marker off the line fails the cite and the reason names that marker's words (%s)" % st[k])
    _true("qqq" not in st[2], "the first failing marker is named")
    _eq([ln for ln in bl[0][2] if ln.startswith("  words:")], ["  words: intro h", "  words: zzz"], "every marker is listed, in order")
    _eq(code, 1, "exit 1")


@_case("RK-CC-LINES")
def _t_cc_lines(tmp):
    w = " " + _mk("exact a.b x")
    code, out, err, bl = _cc(tmp, ["at A.lean:3" + w,
                                   "at A.lean:2" + w,
                                   "at A.lean:4" + w,
                                   "at A.lean:1" + w,
                                   "at A.lean:5" + w,
                                   "at A.lean:2-3" + w,
                                   "at A.lean:3-3" + w,
                                   "at A.lean:10 " + _mk("end"),
                                   "at A.lean:1 " + _mk("theorem foo")])
    st = [b[2][-1] for b in bl]
    _eq(st[0], "  ok", "line 3 is line 3 (1-based)")
    for k, n in ((1, 2), (2, 4), (3, 1), (4, 5)):
        _true(st[k].startswith("  FAIL words not on line %d; found on line 3" % n), "line %d is not line 3, no tolerance (%s)" % (n, st[k]))
    _eq(st[5], "  ok", "range 2-3 holds line 3")
    _eq(st[6], "  ok", "range 3-3")
    _eq(st[7], "  ok", "the last line of the file exists")
    _eq(st[8], "  ok", "the first line of the file is line 1")
    _eq(bl[0][2][0], "  source: exact a.b x", "source is line 3, whitespace-collapsed")
    _eq(bl[8][2][0], "  source: theorem foo (x : Nat) : x = x := by", "source is line 1")


@_case("RK-CC-FINAL")
def _t_cc_final(tmp):
    code, out, err, bl = _cc(tmp, [])
    _eq(out, "0 cites\n", "an empty draft: `0 cites`, not a pass line")
    code, out, err, bl = _cc(tmp, ["no cites here"])
    _eq(out, "0 cites\n", "a draft with no cites")
    code, out, err, bl = _cc(tmp, ["a A.lean:2", "A.lean:2 " + _mk("intro h")])
    _eq((code, out.split("\n")[-2]), (0, "2 cites, 0 failed, 1 unchecked"), "unchecked cites are counted and do not fail")
    code, out, err, bl = _cc(tmp, ["A.lean:2 " + _mk("intro h"), "A.lean:3 " + _mk("intro h"), "a A.lean:2"])
    _eq((code, out.split("\n")[-2]), (1, "3 cites, 1 failed, 1 unchecked"), "one failure: exit 1, the three counts")
    code, out, err, bl = _cc(tmp, ["A.lean:2 " + _mk("intro h")])
    _eq((code, out.split("\n")[-2]), (0, "1 cites, 0 failed, 0 unchecked"), "all ok: exit 0")


@_case("RK-CC-ERR")
def _t_cc_err(tmp):
    src = _cite_world(tmp)
    d = os.path.join(tmp, "draft.md")
    _write(d, "A.lean:1\n")
    nonutf = os.path.join(tmp, "nonutf.md")
    _write(nonutf, b"\xff\xfe A.lean:1\n")
    _one_err(_run(["check-cites", os.path.join(tmp, "nodraft.md"), "--src", src]), "a missing draft")
    _one_err(_run(["check-cites", tmp, "--src", src]), "a draft that is a directory")
    _one_err(_run(["check-cites", nonutf, "--src", src]), "a non-UTF-8 draft")
    _one_err(_run(["check-cites", d]), "a missing --src")
    _one_err(_run(["check-cites", d, "--src", os.path.join(tmp, "nosrc")]), "a --src that does not exist")
    _one_err(_run(["check-cites", d, "--src", os.path.join(src, "A.lean")]), "a --src that is a file")
    _one_err(_run(["check-cites", "--src", src]), "a missing DRAFT")
    _one_err(_run(["check-cites"]), "no argument")
    _one_err(_run(["check-cites", d, "--src"]), "--src without a value")


@_case("RK-CC-READONLY")
def _t_cc_readonly(tmp):
    src = _cite_world(tmp)
    d = os.path.join(tmp, "draft.md")
    _write(d, "A.lean:2 %s\nsub/../../out.lean:1 %s\nnofile.lean:3 %s\n" % (_mk("intro h"), _mk("x"), _mk("x")))
    before = _tree_hash(tmp)
    _eq([_run(["check-cites", d, "--src", src])[0], _run(["check-cites", d, "--src", os.path.join(tmp, "nosrc")])[0]], [1, 2],
        "the commands ran (so the hash below says something)")
    _eq(_tree_hash(tmp), before, "the draft, --src and the tree are byte-identical after check-cites")


def _cc_cli(draft, src):
    """check-cites as a real process (the exit status and stderr a user sees): (code, stdout, stderr)."""
    import subprocess
    p = subprocess.run([sys.executable, os.path.abspath(__file__), "check-cites", draft, "--src", src], capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


@_case("RK-CC-BIGNUM")
def _t_cc_bignum(tmp):
    src = _cite_world(tmp)
    big5000, big19, big18 = "9" * 5000, "1" + "0" * 18, "9" * 18
    d = os.path.join(tmp, "draft.md")
    x = " " + _mk("x")
    _write(d, "\n".join(["at A.lean:" + big5000 + x,                          # 1
                         "at A.lean:" + big19 + x,                            # 2
                         "at A.lean:" + big18 + x,                            # 3 the old way
                         "at A.lean:3-" + big19 + x,                          # 4 a range whose M is long
                         "at A.lean:3-" + big5000 + x,                        # 5
                         "at A.lean:" + big19 + "-3" + x,                     # 6 a range whose N is long
                         "at A.lean:" + big19 + "-" + big5000 + x,            # 7
                         "at A.lean:3-4 " + _mk("zzz")]) + "\n")              # 8 an ordinary cite is still checked
    code, out, err = _cc_cli(d, src)
    _eq((code, err), (1, ""), "a long line number is a clean FAIL: exit 1, empty stderr, no traceback")
    bl = _blocks(out)
    st = {b[0]: b[2][-1] for b in bl}
    _eq(len(bl), 8, "every cite gets its block")
    _eq(st[1], "  FAIL line %s beyond end (file has 10 lines)" % big5000, "5000 digits: beyond end, the digits as written")
    _eq(st[2], "  FAIL line %s beyond end (file has 10 lines)" % big19, "19 digits: beyond end, the digits as written")
    _eq(st[3], "  FAIL line %s beyond end (file has 10 lines)" % big18, "18 digits: the old way, beyond end")
    _eq(st[4], "  FAIL line %s beyond end (file has 10 lines)" % big19, "a range whose M has 19 digits: the end that is beyond")
    _eq(st[5], "  FAIL line %s beyond end (file has 10 lines)" % big5000, "a range whose M has 5000 digits")
    _eq(st[6], "  FAIL line %s beyond end (file has 10 lines)" % big19, "a range whose N is long: N is beyond the end, not `bad range`")
    _eq(st[7], "  FAIL line %s beyond end (file has 10 lines)" % big19, "both ends long: the first end that is beyond")
    _eq(st[8], "  FAIL words not on line 3-4; not found in file (words: zzz)", "the cites after a long one are still checked")
    _true(out.rstrip("\n").endswith("8 cites, 8 failed, 0 unchecked"), "all eight counted (%r)" % out[-60:])
    for b in bl[:7]:
        _true(not [ln for ln in b[2] if ln.startswith("  source:")], "no source line for a cite beyond the end")


@_case("RK-CC-SYMLINK")
def _t_cc_symlink(tmp):
    src = _cite_world(tmp)
    _write(os.path.join(tmp, "outside", "x.lean"), "secret words\n")
    try:
        os.symlink(os.path.join(tmp, "outside", "x.lean"), os.path.join(src, "linkfile.lean"))
        os.symlink(os.path.join(tmp, "outside"), os.path.join(src, "linkdir"), target_is_directory=True)
        os.symlink("A.lean", os.path.join(src, "inlink.lean"))
        os.symlink(os.path.join(src, "sub"), os.path.join(src, "inlinkdir"), target_is_directory=True)
    except (OSError, NotImplementedError, AttributeError) as e:
        print("note: RK-CC-SYMLINK skipped, os.symlink is not supported here (%s)" % type(e).__name__)
        return
    code, out, err, bl = _cc(tmp, ["at linkfile.lean:1 " + _mk("secret words"),      # 1 a symlinked file pointing outside --src
                                   "at linkdir/x.lean:1 " + _mk("secret words"),     # 2 a symlinked directory pointing outside --src
                                   "at inlink.lean:2 " + _mk("intro h"),             # 3 a symlink to a file inside --src
                                   "at inlinkdir/B.lean:2 " + _mk("def two")], src)  # 4 a symlinked directory to a directory inside --src
    st = {b[0]: b[2][-1] for b in bl}
    _eq(st[1], "  FAIL path outside --src", "a symlinked file pointing outside --src is refused")
    _eq(st[2], "  FAIL path outside --src", "a path through a symlinked directory pointing outside --src is refused")
    _eq(st[3], "  ok", "a symlink to a file inside --src is read")
    _eq(st[4], "  ok", "a path through a symlinked directory inside --src is read")
    _true(not [ln for b in bl if b[0] in (1, 2) for ln in b[2] if ln.startswith("  source:")], "the outside file was not read")


@_case("RK-CC-EMPTYSPAN")
def _t_cc_emptyspan(tmp):
    code, out, err, bl = _cc(tmp, ["see A.lean:2 " + _mk("") + " " + _mk("  "),               # 1 only empty or blank markers
                                   "see A.lean:2" + _mk("") + _mk("   ") + _mk(""),           # 2 the same, no space between
                                   "see A.lean:2 " + _mk("") + " " + _mk("intro h"),           # 3 an empty marker and a real one
                                   "see A.lean:2 " + _mk("  ") + " " + _mk("zzz"),             # 4 a blank marker and a failing real one
                                   "see A.lean:2-3 " + _mk("")])                               # 5 a range
    st = [b[2][-1] for b in bl]
    _eq(st[0], "  unchecked (no marker)", "empty and blank markers are not words")
    _eq(st[1], "  unchecked (no marker)", "the same with no space between the markers")
    _eq(st[2], "  ok", "an empty marker plus a real marker: the real one is checked")
    _eq([ln for ln in bl[2][2] if ln.startswith("  words:")], ["  words: intro h"], "an empty marker is not listed")
    _true(st[3].startswith("  FAIL words not on line 2; not found in file") and "zzz" in st[3], "the real marker fails the cite (%s)" % st[3])
    _eq([ln for ln in bl[3][2] if ln.startswith("  words:")], ["  words: zzz"], "a blank marker is not listed")
    _eq(st[4], "  unchecked (no marker)", "a range with only an empty marker")
    _true(out.rstrip("\n").endswith("5 cites, 1 failed, 3 unchecked"), "the counts (%r)" % out[-60:])


@_case("RK-CC-NEARRANGE")
def _t_cc_nearrange(tmp):
    src = _cite_world(tmp)
    _write(os.path.join(src, "E.lean"), "\n".join(["zed bee", "tie", "p3", "p4", "p5", "bee", "zed tie", "p8", "p9"]) + "\n")
    code, out, err, bl = _cc(tmp, ["at E.lean:4-5 " + _mk("zed"),        # 1 line 1 is 3 away, line 7 is 2 away
                                   "at E.lean:4-5 " + _mk("tie"),        # 2 lines 2 and 7 are both 2 away: the lower
                                   "at E.lean:3-5 " + _mk("bee"),        # 3 line 1 is 2 away from N, line 6 is 1 away from M
                                   "at E.lean:6-7 " + _mk("zed"),        # 4 inside the range: distance 0
                                   "at E.lean:4-5 " + _mk("p3"),         # 5 one line away from the range
                                   "at E.lean:4 " + _mk("zed")], src)    # 6 a single line: lines 1 and 7 are both 3 away, the lower
    st = [b[2][-1] for b in bl]
    _true(st[0].startswith("  FAIL words not on line 4-5; found on line 7"), "the nearest to the RANGE, not to N (%s)" % st[0])
    _true(st[1].startswith("  FAIL words not on line 4-5; found on line 2"), "a tie goes to the lower line (%s)" % st[1])
    _true(st[2].startswith("  FAIL words not on line 3-5; found on line 6"), "the distance is to the nearer edge of the range (%s)" % st[2])
    _eq(st[3], "  ok", "words inside the range")
    _true(st[4].startswith("  FAIL words not on line 4-5; found on line 3"), "a line next to the range (%s)" % st[4])
    _true(st[5].startswith("  FAIL words not on line 4; found on line 1"), "a single line: a tie goes to the lower (%s)" % st[5])


@_case("RK-CC-STEM")
def _t_cc_stem(tmp):
    src = _stem_world(tmp)
    os.makedirs(os.path.join(src, "DirX.lean"))
    _write(os.path.join(src, "BadX.lean"), b"\xff\xfe bad\n")
    code, out, err, bl = _cc(tmp, ["at FooBar 12 " + _mk("text"),                           # 1 FORM B, one FooBar.lean under a subdirectory
                                   "FooBar 12-14 " + _mk("more"),                           # 2 a range
                                   "Lemma 5, at 80, line 7 and Theorem 3 are prose",     # 3 no such stem: not cites
                                   "FooBar 13"], src)                                       # 4 no marker
    _eq([(b[0], b[1]) for b in bl], [(1, "deep/er/FooBar.lean:12"), (2, "deep/er/FooBar.lean:12-14"), (4, "deep/er/FooBar.lean:13")],
        "a FORM B cite prints the file's path relative to --src; `Lemma 5`, `at 80`, `line 7`, `Theorem 3` make no block")
    _eq([b[2][-1] for b in bl], ["  ok", "  ok", "  unchecked (no marker)"], "FORM B cites are checked like any other")
    _eq((code, out.rstrip("\n").split("\n")[-1]), (0, "3 cites, 0 failed, 1 unchecked"), "K counts only the FooBar cites")
    code, out, err, bl = _cc(tmp, ["fooBar 12 " + _mk("text"),                              # 1 case-sensitive stem
                                   "FooBar12 " + _mk("text"),                               # 2 no space
                                   "FooBar-12 " + _mk("text"),                              # 3 a hyphen is not the space
                                   "FooBar 14 " + _mk("end FooBar"),                           # 4 a real cite
                                   "DirX 1 " + _mk("x"),                                 # 5 DirX.lean is a directory: no stem
                                   "BadX 1 " + _mk("x")], src)                           # 6 the stem is found without reading the file
    _eq([(b[0], b[1]) for b in bl], [(4, "deep/er/FooBar.lean:14"), (6, "BadX.lean:1")], "`fooBar 12`, `FooBar12`, `FooBar-12` and a directory `DirX.lean` are prose")
    _eq(bl[1][2][-1], "  FAIL unreadable", "a non-UTF-8 stem file is a cite that fails as unreadable, not a missing stem")
    _eq((code, out.rstrip("\n").split("\n")[-1]), (1, "2 cites, 1 failed, 0 unchecked"), "the counts")
    # the stem index does not follow a symlinked directory
    _write(os.path.join(tmp, "outside", "QuxX.lean"), "q\n")
    _write(os.path.join(src, "sub", "BX.lean"), "def one := 1\ndef two := 2\n")
    try:
        os.symlink(os.path.join(tmp, "outside"), os.path.join(src, "linkdir"), target_is_directory=True)
        os.symlink(os.path.join(src, "sub"), os.path.join(src, "inlinkdir"), target_is_directory=True)
    except (OSError, NotImplementedError, AttributeError) as e:
        print("note: RK-CC-STEM symlink part skipped, os.symlink is not supported here (%s)" % type(e).__name__)
        return
    code, out, err, bl = _cc(tmp, ["BX 2 " + _mk("def two"), "QuxX 1 " + _mk("q")], src)
    _eq([(b[0], b[1], b[2][-1]) for b in bl], [(1, "sub/BX.lean:2", "  ok")],
        "BX.lean is one file though a symlinked directory shows it twice; a file behind a symlinked directory is no stem")


@_case("RK-CC-OVERLAP")
def _t_cc_overlap(tmp):
    src = _cite_world(tmp)
    for stem in ("X1", "5", "7"):
        _write(os.path.join(src, stem + ".lean"), "\n".join(_numbered(7, {7: "  x here"})) + "\n")
    code, out, err, bl = _cc(tmp, ["X1 5.lean:7 " + _mk("x"),      # 1 FORM B would read `X1 5` (X1.lean exists), FORM A reads `5.lean:7`
                                   "5.lean:7 3 " + _mk("x")], src)   # 2 FORM B would read `7 3` (7.lean exists) over the end of the FORM A cite
    _eq([(b[0], b[1], b[2][-1]) for b in bl], [(1, "5.lean:7", "  ok"), (2, "5.lean:7", "  unchecked (no marker)")],
        "a FORM B match overlapping a FORM A cite is no cite: one block per line, the FORM A one")
    _eq((code, out.rstrip("\n").split("\n")[-1]), (0, "2 cites, 0 failed, 1 unchecked"), "one cite is counted per line")


@_case("RK-CC-BOUNDARY")
def _t_cc_boundary(tmp):
    src = _stem_world(tmp)
    code, out, err, bl = _cc(tmp, ["FooBar 123 " + _mk("text"),            # 1 N is 123, beyond the end
                                   "FooBar 12-14 " + _mk("text"),         # 2 a range
                                   "see FooBar 12-14.",                   # 3 a full stop after a range
                                   "see FooBar 12.",                      # 4 a full stop after the number
                                   "see FooBar 12,",                      # 5
                                   "(see FooBar 12)",                     # 6
                                   "FooBar 12 " + _mk("text"),            # 7
                                   "FooBar 2024-05-01 is a date",         # 8 prose
                                   "FooBar 12abc",                        # 9 prose
                                   "FooBar 1.5",                          # 10 prose
                                   "FooBar 12_3"], src)                   # 11 prose
    _eq([(b[0], b[1]) for b in bl], [(1, "deep/er/FooBar.lean:123"), (2, "deep/er/FooBar.lean:12-14"), (3, "deep/er/FooBar.lean:12-14"),
                                     (4, "deep/er/FooBar.lean:12"), (5, "deep/er/FooBar.lean:12"), (6, "deep/er/FooBar.lean:12"), (7, "deep/er/FooBar.lean:12")],
        "N and M are the whole digit runs; a date, `12abc`, `1.5` and `12_3` are prose")
    _eq([b[2][-1] for b in bl], ["  FAIL line 123 beyond end (file has 14 lines)", "  ok"] + ["  unchecked (no marker)"] * 4 + ["  ok"], "the verdicts")
    _eq((code, out.rstrip("\n").split("\n")[-1]), (1, "7 cites, 1 failed, 4 unchecked"), "K counts only the real cites")


@_case("RK-CC-DOTDIR")
def _t_cc_dotdir(tmp):
    src = _cite_world(tmp)
    body = "\n".join(_numbered(6, {2: "  zeta"})) + "\n"
    for rel in ("sub/FooBar.lean", ".lake/pk/FooBar.lean", ".hidden/FooBar.lean", "a/.lake/FooBar.lean", ".git/OnlyX.lean", ".lake/pk/BarX.lean"):
        _write(os.path.join(src, rel), body)
    code, out, err, bl = _cc(tmp, ["FooBar 2 " + _mk("zeta"),                    # 1 sub/FooBar.lean only: the dot-directories are not in the index
                                   "OnlyX 2 " + _mk("zeta"),                   # 2 a file only under a dot-directory: no stem
                                   "BarX 2 " + _mk("zeta"),                    # 3 the same, under .lake
                                   "a/.lake/FooBar.lean:2 " + _mk("zeta")], src) # 4 the path form into a dot-directory checks normally
    _eq([(b[0], b[1], b[2][-1]) for b in bl], [(1, "sub/FooBar.lean:2", "  ok"), (4, "a/.lake/FooBar.lean:2", "  ok")],
        "`FooBar 2` is one file, not ambiguous; `OnlyX 2` and `BarX 2` are prose; a path form still checks")
    _eq((code, out.rstrip("\n").split("\n")[-1]), (0, "2 cites, 0 failed, 0 unchecked"), "the counts")


@_case("RK-CC-PLAIN")
def _t_cc_plain(tmp):
    src = _cite_world(tmp)
    body = "\n".join(_numbered(340, {k: "  x here" for k in (2, 3, 4, 80, 330)})) + "\n"
    for rel in ("Theorem.lean", "Sum.lean", "Line.lean", "a/Main.lean", "b/Main.lean", "lemma.lean", "NT.lean", "PELDataExistence.lean",
                "Foo2.lean", "My_File.lean", "Algebra.IsUnramifiedAt.lean"):
        _write(os.path.join(src, rel), body)
    for draft in (["As Theorem 1 says, and by Theorem 3 of the paper."],          # 1 a plain stem with a file: prose
                  ["The Main 2 claim and Line 5 of the table."],                   # 2 two Main.lean: prose, not `ambiguous stem`
                  ["see lemma 7 and A 3 and Sum 2"]):                              # 3 a lowercase plain stem, a one-letter stem
        code, out, err, bl = _cc(tmp, draft, src)
        _eq((code, out, err), (3, "0 cites\n", ""), "a plain-word stem is no FORM B cite, whatever files exist: %r" % (draft,))
    code, out, err, bl = _cc(tmp, ["Sum.lean:2 " + _mk("x"),                       # 1 the path form of a plain-word file checks
                                   "Sum.lean:1 " + _mk("x"),                       # 2 and fails when the words are not on the line
                                   "a/Main.lean:2 " + _mk("x"),                    # 3 the path form is not affected by a shared plain stem
                                   "Theorem.lean:2 " + _mk("x")], src)             # 4
    _eq([(b[0], b[1]) for b in bl], [(1, "Sum.lean:2"), (2, "Sum.lean:1"), (3, "a/Main.lean:2"), (4, "Theorem.lean:2")], "the path forms are cites")
    st = [b[2][-1] for b in bl]
    _true(st[1].startswith("  FAIL words not on line 1; found on line 2") and [st[0], st[2], st[3]] == ["  ok"] * 3, "the path forms are checked (%s)" % st)
    _eq((code, out.rstrip("\n").split("\n")[-1]), (1, "4 cites, 1 failed, 0 unchecked"), "the counts")
    code, out, err, bl = _cc(tmp, ["(PELDataExistence 328-339 " + _mk("x") + ")",      # 1 an inner capital: a cite, with a range
                                   "Foo2 3 " + _mk("x"),                              # 2 a digit
                                   "My_File 2 " + _mk("x"),                           # 3 an underscore
                                   "Algebra.IsUnramifiedAt 80 " + _mk("x"),           # 4 a dot
                                   "NT 4 " + _mk("x")], src)                          # 5 all capitals
    _eq([(b[0], b[1], b[2][-1]) for b in bl], [(1, "PELDataExistence.lean:328-339", "  ok"), (2, "Foo2.lean:3", "  ok"), (3, "My_File.lean:2", "  ok"),
                                               (4, "Algebra.IsUnramifiedAt.lean:80", "  ok"), (5, "NT.lean:4", "  ok")], "a stem that is not plain is a cite")
    code, out, err, bl = _cc(tmp, ["Theorem 1 and PELDataExistence 330 " + _mk("x")], src)
    _eq(([(b[0], b[1]) for b in bl], code, out.rstrip("\n").split("\n")[-1]), ([(1, "PELDataExistence.lean:330")], 0, "1 cites, 0 failed, 0 unchecked"),
        "on a mixed line K counts only the cite whose stem is not plain")


@_case("RK-CC-AMBIG")
def _t_cc_ambig(tmp):
    src = _cite_world(tmp)
    body = "\n".join(_numbered(12, {12: "  x marks"})) + "\n"
    _write(os.path.join(src, "a", "FooBar.lean"), body)
    _write(os.path.join(src, "b", "FooBar.lean"), body)
    _write(os.path.join(src, "c", "BarX.lean"), body)
    draft = ["FooBar 12 " + _mk("x"),                    # 1 two files with this stem
             "a/FooBar.lean:12 " + _mk("x"),            # 2 the same file by a path: checks normally
             "b/FooBar.lean:12 " + _mk("x marks"),      # 3
             "FooBar 12-13 " + _mk("x"),                # 4 a range: ambiguous before anything is read
             "BarX 12 " + _mk("x")]                   # 5 one file: FORM B as usual
    code, out, err, bl = _cc(tmp, draft, src)
    _eq([(b[0], b[1]) for b in bl], [(1, "FooBar 12"), (2, "a/FooBar.lean:12"), (3, "b/FooBar.lean:12"), (4, "FooBar 12-13"), (5, "c/BarX.lean:12")],
        "an ambiguous FORM B cite is a block headed by the cite as written")
    _eq([b[2][-1] for b in bl], ["  FAIL ambiguous stem (2 files)", "  ok", "  ok", "  FAIL ambiguous stem (2 files)", "  ok"], "the verdicts")
    _true(not [ln for ln in bl[0][2] if ln.startswith("  source:")], "no source line for an ambiguous cite")
    _eq((code, out.rstrip("\n").split("\n")[-1]), (1, "5 cites, 2 failed, 0 unchecked"), "an ambiguous cite fails: exit 1")
    _write(os.path.join(src, "c", "FooBar.lean"), body)
    code, out, err, bl = _cc(tmp, ["FooBar 12 " + _mk("x")], src)
    _eq(bl[0][2][-1], "  FAIL ambiguous stem (3 files)", "K is the count of files")


@_case("RK-CC-MARK")
def _t_cc_mark(tmp):
    code, out, err, bl = _cc(tmp, ["see A.lean:2 with `intro h` and \"intro h\" in notation"])
    _eq((code, bl[0][2][-1], out.rstrip("\n").split("\n")[-1]), (0, "  unchecked (no marker)", "1 cites, 0 failed, 1 unchecked"),
        "backtick and double-quoted spans are not words: no marker, unchecked, exit 0")
    _true(not [ln for ln in bl[0][2] if "words:" in ln], "no words line from a backtick or a quoted span")
    code, out, err, bl = _cc(tmp, ["A.lean:2 " + _mk("intro h"),                                   # 0 the words in a marker: ok
                                   "A.lean:5 " + _mk("intro h"),                                   # 1 not on the line: FAIL, nearest line
                                   "A.lean:3 " + _mk("exact a.b x") + " " + _mk("rfl"),            # 2 two markers, one off the line
                                   "A.lean:3 " + _mk("exact a.b x") + " " + _mk("exact   a.b x"),  # 3 two markers, both on the line
                                   "A.lean:2 and A.lean:9 " + _mk("exact foo"),                    # 4,5 the marker belongs to the later cite
                                   "A.lean:9 " + _mk("exact foo") + " and A.lean:2",               # 6,7 and not to the cite after it
                                   _mk("intro h") + " A.lean:2",                                   # 8 a marker before a cite
                                   "A.lean:2 then " + _mk("intro h"),                              # 9 not directly after
                                   "A.lean:2  " + _mk("intro h"),                                  # 10 two spaces are not directly after
                                   "A.lean:2" + _mk("intro h"),                                    # 11 no space is directly after
                                   "A.lean:2 " + _mk("intro h") + " then " + _mk("zzz"),           # 12 the second marker is not in the row
                                   "A.lean:2, " + _mk("intro h"),                                  # 13 a comma is between
                                   "(A.lean:2) " + _mk("intro h")])                                # 14 a parenthesis is between
    st = [b[2][-1] for b in bl]
    _eq(len(bl), 15, "fifteen cites")
    _eq(st[0], "  ok", "the words in a marker")
    _true(st[1].startswith("  FAIL words not on line 5; found on line 2"), "marker words off the line: the nearest line (%s)" % st[1])
    _true(st[2].startswith("  FAIL words not on line 3; found on line 5") and "rfl" in st[2], "two markers after one cite, one off the line, fail the cite (%s)" % st[2])
    _eq(st[3], "  ok", "two markers after one cite, both on the line")
    _eq([ln for ln in bl[3][2] if "words:" in ln], ["  words: exact a.b x", "  words: exact   a.b x"], "one words line per marker")
    _eq(st[4:8], ["  unchecked (no marker)", "  ok", "  ok", "  unchecked (no marker)"], "a marker belongs only to the cite it directly follows")
    _eq(st[8:12], ["  unchecked (no marker)"] * 3 + ["  ok"], "a marker not directly after a cite has no effect; no space at all is directly after")
    _eq(st[13:], ["  unchecked (no marker)"] * 2, "a comma or a parenthesis between the cite and the marker: no marker")
    _eq(st[12], "  ok", "the second marker, after other words, is no part of the row")
    _eq([ln for ln in bl[12][2] if "words:" in ln], ["  words: intro h"], "only the marker in the row is its words")
    _eq(out.rstrip("\n").split("\n")[-1], "15 cites, 2 failed, 7 unchecked", "the counts")
    _eq(code, 1, "exit 1")


@_case("RK-CC-ZERO")
def _t_cc_zero(tmp):
    src = _cite_world(tmp)
    for draft in ([], ["no cites here"], ["Numbers: 42; 3, 4-5; 3.5%; 80."], [_mk("x") + " " + _mk("y")]):
        code, out, err, bl = _cc(tmp, draft, src)
        _eq((code, out, err), (3, "0 cites\n", ""), "no cite in %r: exactly `0 cites`, exit 3, empty stderr" % (draft,))
    code, out, err, bl = _cc(tmp, ["see A.lean:2"], src)
    _eq((code, out, err), (0, "1: A.lean:2\n  source: intro h\n  unchecked (no marker)\n1 cites, 0 failed, 1 unchecked\n", ""),
        "one unchecked cite is `1 cites, 0 failed, 1 unchecked` and exit 0: exit 3 is only K = 0")
    _one_err(_run(["check-cites", os.path.join(tmp, "nodraft.md"), "--src", src]), "an unreadable DRAFT is exit 2, not 3")


@_case("RK-CC-UNCLOSED")
def _t_cc_unclosed(tmp):
    src = _stem_world(tmp)
    code, out, err, bl = _cc(tmp, ["FooBar 12 " + MARK_OPEN + "abc",                              # 1 never closed
                                   "A.lean:2 " + _mk("intro h") + " " + MARK_OPEN + "abc",    # 2 a closed marker, then one never closed
                                   "A.lean:2 " + _mk("intro h"),                              # 3 ok
                                   MARK_OPEN + "abc",                                         # 4 no cite: no effect
                                   "A.lean:2 " + _mk("intro h"),                              # 5 the line before does not leak into this one
                                   "A.lean:2 " + MARK_CLOSE + "intro h" + MARK_OPEN], src)    # 6 a close with no open is no marker at all
    _eq([(b[0], b[1]) for b in bl], [(1, "deep/er/FooBar.lean:12"), (2, "A.lean:2"), (3, "A.lean:2"), (5, "A.lean:2"), (6, "A.lean:2")], "the cites")
    _eq([b[2][-1] for b in bl], ["  FAIL unclosed marker", "  FAIL unclosed marker", "  ok", "  ok", "  unchecked (no marker)"],
        "an opened and never closed marker fails its cite")
    _eq((code, out.rstrip("\n").split("\n")[-1]), (1, "5 cites, 2 failed, 1 unchecked"), "exit 1 and the counts")


@_case("RK-CC-DOCFACTS")
def _t_cc_docfacts(tmp):
    code, out, err, bl = _cc(tmp, ["A.lean:5-3 " + _mk("intro h"),                # 1 M < N
                                   "A.lean:0 " + _mk("intro h"),                  # 2 line 0
                                   "A.lean:0-2 " + _mk("intro h"),                # 3 line 0 as the start of a range
                                   "```", "A.lean:2 " + _mk("intro h"), "```"])    # 5 a cite inside a fenced code block counts
    st = {b[0]: b[2][-1] for b in bl}
    _eq(st[1], "  FAIL bad range 5-3", "M < N is `bad range N-M`")
    _eq(st[2], "  FAIL line 0 beyond end (file has 10 lines)", "line 0 is `line 0 beyond end`")
    _eq(st[3], "  FAIL line 0 beyond end (file has 10 lines)", "a range starting at 0")
    _eq(st[5], "  ok", "a cite inside a fenced code block counts like any other")
    _true(out.rstrip("\n").endswith("4 cites, 3 failed, 0 unchecked"), "the fence lines are no cites (%r)" % out[-60:])
    code, out, err, bl = _cc(tmp, ["A.lean:2 " + _mk("intro h")])
    _eq(out.rstrip("\n").split("\n")[-1], "1 cites, 0 failed, 0 unchecked", "one cite reads `1 cites`, not pluralised")
    # the stem rule: the dotted stem matches the whole token
    src = _stem_world(tmp)
    _write(os.path.join(src, "Algebra.IsUnramifiedAt.lean"), "l1\nl2 unram\nl3\n")
    code, out, err, bl = _cc(tmp, ["Algebra.IsUnramifiedAt 2 " + _mk("unram"),        # 1 the whole dotted token is a file stem
                                   "Algebra 2 " + _mk("unram"),                       # 2 a namespace word that is no file stem
                                   "IsUnramifiedAt 2 " + _mk("unram"),                # 3 a tail of the token is not the stem
                                   "Ns.FooBar 12 " + _mk("text"),                        # 4 `FooBar` alone is a stem, `Ns.FooBar` is not
                                   "see FooBar 12 " + _mk("text")], src)                 # 5 an ordinary stem
    _eq([(b[0], b[1], b[2][-1]) for b in bl], [(1, "Algebra.IsUnramifiedAt.lean:2", "  ok"), (5, "deep/er/FooBar.lean:12", "  ok")],
        "the dotted stem matches the whole token; a word that is no file stem is no cite")
    # the marker pair stated in the docstring is the pair the code uses, and the exit status stated for K = 0 is the one it returns
    _true(MARK_OPEN in __doc__ and MARK_CLOSE in __doc__, "the docstring names the marker pair in use")
    _true("exit 3" in __doc__, "the docstring states exit 3")
    code, out, err, bl = _cc(tmp, ["only prose, Lemma 5"], src)
    _eq((code, out), (3, "0 cites\n"), "exit 3 for `0 cites`, as the docstring states")


def selftest():
    failed = 0
    for cid, fn in _CASES:
        tmp = tempfile.mkdtemp(prefix="readkit-selftest-")
        try:
            fn(tmp)
            print("CASE %s PASS" % cid)
        except Exception as e:      # an AssertionError, or any error of the code under test: the case fails, the run goes on
            failed += 1
            print("CASE %s FAIL %s: %s" % (cid, type(e).__name__, str(e)[:600]))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    print("SELFTEST %s" % ("FAIL" if failed else "PASS"))
    return 4 if failed else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    sys.exit(main(sys.argv[1:]))
