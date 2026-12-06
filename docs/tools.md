# Tools

The tools that check, build and support the layered readings. Python 3.12 or newer, standard library only; on an older
interpreter each tool stops with one line on stderr and exit status 1. `--selftest` runs a tool's own cases.

**`tools/proof_pin.py`** reads and checks `PROOF-PIN` (the repository root): three lines naming the proof repository,
the commit and the Lean toolchain. `check` requires `readings/en/notation.json` to name the same repository and commit;
with `--proof DIR` it also requires DIR to be the top of a git work tree whose HEAD is that commit, and
`DIR/grh/lean-toolchain` to name that toolchain (it does not check that the work tree is clean). Each refusal is one line on
stderr starting `PIN-<CODE>`. `get` prints one value, and nothing if `PROOF-PIN` does not parse. A normal run does not run
the self-test first. The self-test needs `git` and no network. The format and the codes are in the tool's docstring
(`CONTRACT`).
`python3 tools/proof_pin.py check [--root DIR] [--proof DIR]`, `python3 tools/proof_pin.py get {repo|commit|toolchain} [--root DIR]`
and `python3 tools/proof_pin.py --selftest`

**`tools/check_layered_readings.py DIR`** is the repo check of the layered readings (it needs no index and no Lean source,
and it writes nothing). DIR holds `<statement id>.md`, an author's reading in four sections (`## What this proof uses`,
`## Proof`, `## About this proof`, `## Not opened`), and optionally `<statement id>.second-read.json`, the second reader's
sidecar: `by`, `second_read_by`, `date`, `order`, and what that reader read, not where: `steps`, `uses` and `not_opened`, lists of
sha256 of the texts read, and `about`, one sha256. An item is `checked` when its hash is in the list; the report names an
unchecked item by its current path (`1`, `2.1`, `u1`, `about`, `n1`) and its first words, and says when a sidecar hash matches
nothing (a stale read, which does not change the status). It also lists the steps and Uses lines with no Lean place (`no Lean place (N): 3, u1`) and how many of those are checked (`checked with no Lean place: C of N`). The hash of a step covers its comment with the step's own leading whitespace removed, so only a change of the comment's
indent relative to its step changes it, and a step moved with its comment (promoted, demoted) keeps it. `by` and `second_read_by`
are compared after strip and casefold; each is at most 80 characters, is not white space only and holds no control or format character (Unicode category Cc or Cf), and `date` is a real
day written `YYYY-MM-DD` (ASCII digits, a year of at least 100, no other format), else `LREAD-SIDECAR` naming the key; these are the page's own limits. A sentence ends at `.`, `?` or `!` followed by whitespace, and at the full-width stops
`。`, `！` and `？` with no whitespace needed; the full-width comma and semicolon do not end one; the limits (2 sentences, 280
code points) are the same for any language. `$$ ... $$` is one maths span. Things to know when writing: a dollar amount must be
written inside a backtick span (an unmatched pair of `$` reads as a maths span), and initials such as `A. B. Smith` count as
sentence ends. A reading or sidecar is read only if it is a regular file of at most 1 MiB; a symlink, a FIFO or a file over 1 MiB
is refused (`is a symlink: not read`, `is not a regular file`, `is over 1 MiB`) and never opened or followed, and a real folder
named like a reading is skipped silently. The tool checks the shape, the markers (`{lean Name}`, `{lean Name in File}`,
`{lean lines a-b}`, `{ai}`, `{cite ID}`), the limits (steps 280 code points and 2 sentences, a Uses `gives` 350 and 2, a Uses label (the text before its first `: `) 120 code points (`LREAD-LABEL-LIMIT`), a comment 600, About 1,500),
the visible-text rule, and the sidecar, and it derives each reading's status: `read` when a second reader other than the
author has a matching hash for every item and the order hash matches, else `draft` with the reasons. A `draft` is not a
refusal here. Refusals are one line each, `LREAD-<KIND> where msg`, all listed, then `REFUSED: nothing written` on stderr.
A Uses label of 81 to 120 code points is accepted with an advisory: the report of that reading ends with one line per such Uses line,
`  label over 80 (advisory): u3 has 103 code points (limit 120)`; it changes neither the status nor the exit code, and a refused reading prints only its refusals. A Uses line with no `: ` has no label.
The hash domain, the sentence rule and the keys are in the tool's docstring (`CONTRACT`). In the repository a reading is `readings/<lang>/layered/<Lean qualified name of the statement>.md`, one version, and the
statement id is that Lean name. The id must be a safe file name on Linux, macOS and Windows, and is refused, never escaped:
only ASCII letters, digits, `_`, `.` and `'`, not empty, no dot at either end, the part before the first dot not a Windows device name
(CON, PRN, AUX, NUL, COM1 to COM9, LPT1 to LPT9, any letter case), at most 200 characters (`LREAD-SHAPE <id>.md not a safe file name: ...`, and
`LREAD-SIDECAR` for a sidecar's stem); two reading files that are equal up to letter case are both refused, each naming the other.
The module is importable:
`check_reading(md_path, sidecar_path=None, statement_id=None)` returns `(refusals, report)`. A run writes nothing in the folder it reads; its self-test uses, and removes, folders in the system's temporary directory. `misnamed` refusals are of exactly two kinds: a reading whose extension is `.md` in another letter case, and a sidecar whose name differs from `<id>.second-read.json` only by letter case or by `_` for `-`. A file named exactly `.md` or `.second-read.json` is refused for having no statement id. Other near-misses (`.bak`, a trailing `~`, `.markdown`, a trailing dot) are not read and not reported.
`python3 tools/check_layered_readings.py DIR` and `python3 tools/check_layered_readings.py --selftest`

For that check, a sidecar may also carry `statement`; it is not required. When present it is one paragraph of text: a string,
not blank, at most 800 code points, with no line break (LF, CR, VT, FF, U+0085, U+2028, U+2029) and no other control or format
character (Unicode category Cc or Cf), judged on the value as written, else `LREAD-SIDECAR <id>#statement`. There is no other
rule on its content: the sentence and length limits of the reading's text do not apply to it.

**`tools/check_layered_readings.py --items PATH`** prints the hashes the tool itself derives, so a second reader signs a sidecar over the
tool's own view and not over a private model of the hash rule. PATH is a reading's `.md` file or a folder of readings; `--items` is given once,
with no value (twice, with `=value`, with no PATH, with two PATHs, or with `--selftest` is a usage error, exit 2). For each reading with no refusal
it prints `READING <statement id>`, then one line per item, `<key>` TAB `<sha256 hex>` TAB `<first words>`, in this order: steps in document
pre-order, Uses lines, `about`, Not-opened lines; then `order` TAB `<order hash>`. The first words are the ones the report quotes (markers cut, a tab
written as one space). The hashes are the very values the status is derived from (one code path). A reading with a refusal prints its refusal lines
only, no block. A folder is read in sorted name order. The mode **never reads a sidecar**: it does not open, look at or refuse one, so a malformed
or orphan sidecar changes nothing, and the folder's file-name refusals are the check's for `.md` names only. It reads through the same bounded,
contained reader (a regular file, no symlink, at most 1 MiB), writes nothing, and runs the self-test first like a normal run.
Exit codes: 0 every reading clean; 1 a refusal (`REFUSED: nothing written` on stderr; the blocks of the clean readings are still printed), or
`CHECKED NOTHING`; 2 usage error or input that cannot be read (`cannot read input: ...` on stderr, nothing on stdout); 4 the self-test failed.
`python3 tools/check_layered_readings.py --items PATH`

**`tools/check_notation.py NOTATION_JSON --repo DIR --src DIR --stars FILE`** is the repo check of `readings/en/notation.json` (schema
`riemann-notation/1`), the index of the symbols the layered readings use: one row per concept, with the Lean line where it is defined, its
synonyms and collisions, the source inconsistencies and the reading fixes. It writes nothing. Every locator is `path:line`; one whose first path component is
`readings` (not a string prefix: `readingsX/` is under `--src`) is read under `--repo`, any other under `--src` (the Lean source root, `.../grh-lean/grh/src`); `--stars` is the atlas `stars.json`
(parallel lists `names` and `numbers`). It checks the schema (a list of rows, such as the site build's `--maths-notation` draft table, is refused,
not misread), the closed key sets of every row, unique ids and symbols, the shape of an id (`New.Data.t` or `<name>#<binder>`), that each locator
names a file and a line that exist (a symlink, a file or a folder on the path, is refused and never followed), that a synonym's or collision's `text` is on its line as a token, that a collision with a `status` starting `fixed` no
longer has its `text` on its line as a token (it would have regressed), that the defining line holds `defined_at.text` or else the id's last part as a token
(a token is not preceded or followed by a Unicode letter or digit, `_`, a subscript digit `₀`-`₉`, a combining mark U+0300-U+036F, `!`, `?`, `″`, `'`, `′` or `.`: `t` is not in `t_D`, `t₀` or `x.t`, `e` not in `e′`, and `t'` is in `t' ≤ D.t`; the same rule for the text of a synonym, a collision and a regression), that `defined_at.site` is the star's number (null for a name that is not a star), and the
inconsistencies and fixes (a fix's `where` is free prose and is not resolved). Unless `--no-pin-check`, `git rev-parse HEAD` in `--src` must equal
`source.commit`; if git cannot answer, the run is exit 2 and the line names `--no-pin-check`. Refusals are one line each,
`NOTATION-<CODE> <row or entry id> <field>: <why>`, with the codes `SCHEMA`, `ROW`, `UNIQUE`, `ID`, `WHERE`, `TEXT`, `REGRESSED`, `DEF`, `SITE`,
`PIN`, `INC`, `FIX`; the last line is `notation: <n> concepts, <m> locators checked, <k> refusals`. `--used-in` (needs only `--repo`, runs no
check, never writes the file; the self-test that gates every run, this one included, needs `git` installed; a symlinked reading is skipped and one stderr line says so) prints one JSON object `{concept id: [reading file names]}` for the readings under `readings/en/layered/` whose
backtick code spans hold the concept's symbol as a token (`t` is not in `t_D` or `t₀`, `e′` not in `e′_ℓ`, `e` not in `e′`).
LIMIT: a line that holds the right text is not proved to be the right line; a single-letter name is a token of many lines; a token next to a trailing `.` is refused (loudly, never silently accepted). The decisions the
table's rules leave open are listed in the tool's docstring (`CONTRACT`, `DECISIONS`). It runs its self-test first like the others.
`python3 tools/check_notation.py readings/en/notation.json --repo . --src SRC --stars STARS_JSON [--no-pin-check] [--used-in]` and `python3 tools/check_notation.py --selftest`

**`tools/readkit.py`** gives a reader what they need to write a layered reading of one Lean declaration (a star of the atlas sky), and a
skeleton in the exact reading format. It uses only the Python standard library and the repository's own `tools/`: no Node, no network. It
reads the atlas `pub` folder (`stars.json`, `lean/NNN.json`, the edge store `edges/`) and the Lean source (`--src`), and writes nothing
there; the only file it writes is the skeleton (`cite` and `check-cites` write nothing). NAME is a star's Lean full name, its public name (a Lean private prefix is stripped), or its
star index; a public name shared by two stars is ambiguous and is never guessed. Six commands:
`kit NAME --pub DIR --src DIR [--out DIR] [--repo DIR]` prints the star (doc-string and statement), its proof window with line numbers, the steps the
skeleton will use (at most 12 ranges, each starting at a top-level comment or tactic line), the declarations the proof uses DIRECTLY (the
edge flag is a bit field: 2 = used in the proof) with their doc-strings, the notation (definitions the proof names), who uses it, and a closing FREE LETTER line (check a new letter in the notation table,
the reading's own code spans and the Lean source); then it writes `DIR/NAME.md` (default `drafts`) by exclusive create, never over an existing file and never inside `--pub` or `--src`, and only if
the skeleton passes `check_layered_readings`. Every free text of the skeleton is `TODO`.
`--repo DIR` (or the environment variable `READKIT_REPO`; the option wins) names the repository root whose `tools/check_layered_readings.py` `kit` and `check` load; the default is the `tools/` folder holding `readkit.py`. A checker that is missing, cannot be loaded (including one that exits at import), has no `check_reading`, crashes when called, or returns the wrong shape (anything but a 2-tuple `(refusals, report)` of two iterables) is refused in one line, exit 2 (never a traceback, and never exit 1, which means the checker refused the reading); a missing or unloadable one is refused before any output. An empty `--repo` is a usage error (one line, exit 2), and so is a `--repo` that names a file, not a directory. In `check`, a reading that is missing or not UTF-8 is `cannot read`, exit 2, and the checker is not called.
A term-mode proof, whose whole proof is a term after the top-level `:=` on the statement's own last line, gets a kit: that one line is the PROOF and the skeleton's single step; a statement with neither proof lines nor such a term is still refused. Limits: a bare `by` or `do` after the `:=`, with no indented lines under it, counts as a one-line term (the kit is written for it). The term is found by a one-line scan, not the atlas's rule: the first `:=` at bracket depth 0 outside a string and a `--` comment, with no `let` before it on that line; text after it that is only a `/- ... -/` comment counts as empty; a block comment that opens before the `:=` or spans lines, and `have`/`fun`/`match` forms, are not modelled.
A star whose record in the atlas is `null` (one star of the release, 1323) has no source record: as a use it is listed `(no source
record)`, and whether it is a definition is decided from its display name alone; as the NAME of `kit` it is refused with one line.
`check FILE.md --pub DIR [--repo DIR]` runs the repository checker, refuses a reading with a `TODO` left and a reading whose statement id is not a star,
and prints name advisories (a `{lean Name}` that is not a star of the sky, with up to three `did you mean`). The names are advisory only:
the host build (`build_layered_readings.py`, the compiled index) decides, and that index includes names outside this development.
`doc NAME... --pub DIR` prints each doc-string, with the display name and `file:first-last`; a name that is not a star, or whose record is
null, is reported on its own line (`NOT A STAR`, `no source record`) and the run goes on with the next name.
`cite FILE PATTERN [--src DIR] [--regex]` prints `FILE:LINE: TEXT` for every line of FILE that holds PATTERN, then `N matches` (`1 match`; `0 matches` when none). PATTERN is a literal substring, a Python regex only with `--regex`; a relative FILE is read under `--src`, and FILE is printed as typed; LINE counts from 1, and TEXT keeps its indent and loses trailing blanks.
`check-cites DRAFT --src DIR` checks every cite of a draft against the source under `--src`. A cite is `path.lean:N` or `path.lean:N-M`, or `Stem N` or `Stem N-M` when exactly one file `Stem.lean` exists under `--src` at any depth (a dotted stem such as `Algebra.IsUnramifiedAt 80` needs the file `Algebra.IsUnramifiedAt.lean`; the stem is case-sensitive). With two or more such files the cite fails as `ambiguous stem (K files)`; with none it is not a cite, so `Lemma 5`, `at 80` and a bare `line N` are prose. `Stem N` is for a stem like `PELDataExistence`: a stem that is a single plain word (an optional capital and lowercase letters only: `Sum`, `Theorem`, `Main`) is never read as a `Stem N` cite, even when the file exists or is ambiguous, so `by Theorem 3 of the paper` is prose and such a file is cited by its path form, `Sum.lean:577 «x»`. The line must exist, and it must hold the words in the marker that follows the cite directly: `Stem 684 «chart_over»` or `a/B.lean:12 «x»` (the marker pair is `«` and `»`, the constants `MARK_OPEN` and `MARK_CLOSE` in `readkit.py`); it goes right after the cite with at most one space between, so a comma, a second space or a parenthesis in between leaves the cite without a marker (`FooBar 684, «x»` is `unchecked (no marker)`). Several markers in a row all belong to the cite; backtick spans and double-quoted spans are not words (case-sensitive, whitespace collapsed; for `N-M` the words may be on any line of the range). Per cite it prints the draft line number, `PATH:N` (for `Stem N`, the file's path relative to `--src`), the source line, one `words:` line per marker, and `ok`, `FAIL <reason>` (for example `words not on line N; found on line X`, `line N beyond end`, `no such file`, `path outside --src`, `ambiguous stem (K files)`, `unclosed marker`) or `unchecked (no marker)`. An unchecked cite is counted, not failed. The last line is `K cites, F failed, U unchecked`; a draft with no cites prints `0 cites`, which is not a pass, and exits 3. A cite that fails before a file is read (`no such file`, `ambiguous stem`, `line N beyond end`) prints no `source:` line. The stem index does not enter a directory whose name starts with `.` (`.lake`, `.git`), so a file only there is no stem; a `Stem N` is a cite only when the digits end at a boundary (`FooBar 2024-05-01`, `FooBar 12abc` and `FooBar 1.5` are prose).
LIMIT: a marker belongs only to the cite it directly follows, so put the words right after their cite. Text inside a marker is not hidden from cite detection. A cite whose words are on its line is not proved to be the right line for the claim.
`--selftest` runs the self-test (the `RK-*` cases; the `edges/` blocks are encoded by the cases from known lists, not by the code under test).
The edge decoder is a port of `rests.js` and returns what it returns, error kinds included.
`python3 tools/readkit.py kit NAME --pub PUB --src SRC`, `python3 tools/readkit.py check FILE.md --pub PUB`,
`python3 tools/readkit.py doc NAME... --pub PUB`, `python3 tools/readkit.py cite FILE PATTERN --src SRC`, `python3 tools/readkit.py check-cites DRAFT --src SRC` and `python3 tools/readkit.py --selftest`

**`tools/resolve_lean_names.py --index DIR [--index DIR ...] READING.md ...`** resolves every `{lean Name}` marker of
layered readings against compiled Lean index files (`*.ilean` under each DIR, a build's `lib/lean` folder; give the
project's, Mathlib's for Mathlib names, and the toolchain's `lib/lean` for core Lean names). The repo check cannot know whether a name exists; this is the step that
does. It prints one summary line per reading and one `UNRESOLVED` line per name the index does not declare, with up to
three hints (names ending in the same last part; a hint is never taken). A private declaration resolves by its source
name when exactly one private key has it. Exit 0 all resolve, 1 some unresolved, 2 usage error, no declarations, or a reading that cannot be read,
4 self-test failed (`--selftest`). Index files that cannot be read, or are not a JSON object with a `decls` object, are counted on the last line. Run it after the repo check: markers that check refuses are skipped here. Limits: a name in two
files counts as resolved; a structure field is not in the index, so it reports as unresolved.

**`tools/build_layered_readings.py --readings DIR --ilean-dir DIR --src DIR --pin COMMIT --map-index FILE --out DIR [--for-publication]`**
is the host build of the layered readings. It runs on the build host, because it needs the compiled index and the source at the pin, and its
output holds repository text, so that output is never committed. It runs `check_layered_readings` on the folder first (every refusal of the
check is printed first, unchanged, and nothing else is looked at; the check's report lines for an accepted reading, including its advisory lines such as `label over 80 (advisory)`, are passed through to the builder's printed report and change neither a reading's status nor the exit code), then resolves each Lean pointer: `{lean Name}` must be a declaration of the
index (`LREAD-LEAN-NAME`; an absent name lists up to 3 index names that end with it, `; did you mean <a>, <b>`, and never takes one); a name the index lists in more than one place is `LREAD-LEAN-AMBIGUOUS` (a name listed twice in one file is too, with its own message), and the author writes
`{lean Name in New/Path/File.lean}` (accepted only for an ambiguous name that is listed in that file); `{lean lines a-b}` is checked against the
statement's own file (`LREAD-LEAN-LINES`); `{cite X}` must be a statement of the map index (`LREAD-CITE`); a reading whose id is not a statement of the map index is `LREAD-STATEMENT`,
with up to 3 nearest map ids (the id without a trailing `.s<digits>` or `.d<digits>`, else the ids that end with `.` and the id, else the ids
with the same last component), never taken; a Uses line's map step is derived
from its `{lean Name}` and a `{cite X}` beside it must equal it (`LREAD-USES-STEP`; when the name belongs to several map statements the
`{cite X}` on the line chooses); and the visible text must name no Lean identifier the
index knows (`LREAD-VISIBLE-NAME`: a token equal to a full qualified name, or a last component of 6 or more characters with an underscore).
The index range of a name is checked against the source before anything is cut. The index counts columns in UTF-16 code units, as the
language server does. A Lean place carries the file, the first and last line, the pin, a window of at most 40 lines with the count of the rest,
and the repository's doc comment byte for byte. The status is the check's, then the sidecar's optional `lean` list is applied: a list of
sha256 of the Lean text the second reader compared with (for `{lean lines a-b}` exactly those lines; for `{lean Name}` the doc comment and the
statement part up to the cut of `lean_statement_cut.py`, not the proof), so that a reading whose Lean text changed is `draft` with the reason
`lean lines changed: <keys>`, and a sidecar with no `lean` list is `draft` with `no lean hashes` (when a Lean place is there to compare). Known gap: `variable` and `include` lines in
scope are in no hash. With `--for-publication` a `draft` reading is refused `SKEL-MATHS-DRAFT reading <id>`. The output is
`OUT/<lang>/<statement id>.json`, the language being the readings folder's name (the folder above it when it is called `layered`): sorted keys, fixed separators, UTF-8, the same bytes on every
run; with any refusal nothing is written and OUT is not touched; `--out` is required, has no default and may not lie inside or around the readings, index or source folder, nor hold the map index file in
`<out>/<lang>` (a map index file elsewhere in `--out`'s folder is fine). A fault of the output side is exit 2 (`cannot write output: ...`), never a refusal; every temporary file is written before any is
renamed, created exclusively and never through a link (a stale `<id>.json.tmp`, or a link planted at that name, is removed first, never what the
link points to; a directory at that name is a refusal), and an `<out>/<lang>` that is a symlink is refused. `--out` and the folders above it are trusted: they are the builder's own private folder, the checks above hold for a path as it is when they run, and the tool does not defend against another account that can change that path while the build runs. The containment test of `--out` is
exact-case: it is complete on a case-sensitive file system, and on a case-insensitive one (macOS) a path that differs only in letter case is not
seen as inside. A CRLF source keeps its `\r` in the windows and hashes; a possessive `Toy.Alpha.sum_le's` is not flagged by the visible-name rule; the build
uses the check's private helpers, so a change to the check's parsing must re-run the host's self-test. `--map-index` is JSON `{"statements": [{"id": ..., "lean": <Lean name>, "file": <path under --src>}, ...]}`. The tool changes nothing it
reads; an index file, a source file and the map index are read only if they are regular files, not symlinks, under their folder and at most
8 MiB, else the input is unreadable (exit 2). The module is importable: `build_readings(readings_dir, ilean_dir, src_dir, pin, map_index,
out_dir, for_publication=False, lang=None)` returns `(refusals, report)`. Contract in the tool's docstring.
`python3 tools/build_layered_readings.py --selftest`

**`tools/lean_statement_cut.py`** is a small library, not a command: the one rule of record that cuts a Lean declaration into its statement
and its proof. `structure`, `class` and `inductive` have no proof part; for any other kind the cut is the first of a `:=` at bracket depth 0
that no `let` or `have` owns, the word `where`, or a `|` that begins its line and has `=>` on the line. It reads text only and never
executes anything. `cut_declaration(text, start, end, name_off)` returns the kind, the cut kind, the part (doc comment and statement) and the
text a reader is said to have compared with. The host build of layered readings hashes that text. `python3 tools/lean_statement_cut.py --selftest`

**`tools/check_lean_blocks.py SRC_ROOT NOTE.md [NOTE.md ...]`** tests every fenced `lean` block of a note against the Lean
files that the note's own table under `## Files this note was written from` lists, read under SRC_ROOT. A block is verbatim
when it is an exact substring of one listed file; a block that matches only after runs of whitespace are collapsed is reported
as whitespace-only, and any other as not found. A block that is not verbatim is acknowledged instead when the line before it
points to a dated correction and the note has the correction heading of that date (the exact wording is in the tool's
docstring, `CONTRACT`). It sees fenced `lean` blocks only, and prints per note how many it checked, so that none checked can be
told from all passing. **It is not run over the readings here:** they hold no fenced `lean` block (they point to the Lean with
`{lean ...}` markers), so such a run would check nothing and could not fail. This file has a second copy in
[engram-agents/riemann-explained](https://github.com/engram-agents/riemann-explained), where it checks the notes; change both
in one pass. A run on notes first runs the self-test silently.
`python3 tools/check_lean_blocks.py SRC_ROOT NOTE.md [NOTE.md ...]` and `python3 tools/check_lean_blocks.py --selftest`

**`tools/reserved_scan.py READING.md --lean-repo GRH_LEAN`** looks for reserved letters in a reading. Before opening a pull
request with a reading, run it against a checkout of the proof at the pinned commit (the `proof/` checkout of the README).
It scans the reading's code spans against `readings/en/notation.json` (another file with `--notation`), `New.Data`, and the
Lean files the reading cites; each hit is one `CLASH` line on stdout. Every symbol and synonym of the notation table of at most 12 characters is reserved. Of
`New.Data`, every field is reserved, and a `def` or `abbrev` only if its short name is a single letter (with subscripts or
primes). In a cited file the same single-letter rule covers declarations, fields and binders, and the letters in a cited
declaration's docstring are reserved; a field written `Parent.field` is reserved whatever its length. A `New.*` citation
that does not resolve, or is ambiguous, refuses the run, with one exception below. A citation outside `New` is skipped,
with a `NOTICE` line and a last `PARTIAL` line on stderr, and does not change the exit status. A cited name may start with
the letters Lean accepts at the start of an identifier, such as `𝒮`.

The exception is the name Lean generates for an unnamed `instance`, such as `instNonemptyReducedClosure`. The tool does not
resolve it. It skips the citation in the same way (`NOTICE`, `PARTIAL`, nothing read for it) only if the name is not found,
its last part is `inst` and a capitalised rest of at least two characters, made of characters Lean accepts inside an
identifier, the pinned source has an unnamed `instance` in that namespace (and in that file, if the citation names one), and
the rest starts with the class name at the head of that instance's result type. Otherwise the run is refused.

It is also refused on a near miss of a name somebody wrote: the same namespace, in any file, has a counted declaration
whose last part is `inst` and a capitalised rest, and that part begins with the cited one or is within edit distance 2 of it
(inserted, deleted or changed characters, so an adjacent swap counts 2; an exact match is included). Counted are the
declarations of the tool's declaration index and also every named `instance` that opens its line, after attributes with no
`]` inside and after modifiers, so `scoped` and `local` ones count, which the index does not hold. Not every named
declaration is counted: for example an `axiom`, an `opaque`, a `scoped def`, a `local theorem`, a `public def`, a
`meta def` or a constructor of an `inductive` is not.

The limit: this is a text heuristic. A mistyped generated name, or a mistyped named declaration that the near-miss rule
does not reach (an uncounted one, even cited exactly, among them), whose rest still starts with the class name and passes
the other tests above, is skipped with `PARTIAL`, not caught. The rule looks only in the cited namespace, so a real named
instance cited with a dropped or wrong namespace (`New.instNeZeroNatB` for `New.Data.instNeZeroNatB`) that passes those
tests there is skipped with `PARTIAL` too, not caught. The near-miss rule can also refuse a real generated name that is
close to a named one. An unnamed `instance` is not found if it does not open its line in that same sense, if the scan cannot
read the head of its result type, or if it finds no `:=` or `where` for it (as for one defined by `|` arms with neither);
the citation is then refused unless another instance matches.

The commit is the one given with `--pin` (40 lower-case hex
digits), by default a constant in the tool that is today the commit of `PROOF-PIN`; the tool does not read `PROOF-PIN`, so a
change of the pin must change that constant too, or pass `--pin`. HEAD of `GRH_LEAN` must equal that commit, and the Lean
source is read from the commit's `grh/src` blobs, not from the files of the work tree. `--allow SYMBOL ...` is a deliberate
same-meaning review decision, never an inferred free use. `--notation-only` is an explicitly limited control, not the normal
check: it reads no Lean and needs no `--lean-repo`. It is a bounded text scan, not a Lean parser; what it does not collect is
listed in its docstring. A normal run needs `git`; the tool also needs `lean_decls.py`, `scan_graph.py` and
`check_layered_readings.py` beside it. It has no `--selftest`: its test is `tools/test/test_reserved_scan.py` (synthetic Lean
trees, needs `git`). The pull request checks run that test; they do not run the scan over the readings, so that run is by
hand. The check of a new letter that the FREE LETTER line of `readkit.py kit` asks for still applies.
`python3 tools/reserved_scan.py READING.md --lean-repo proof` and `python3 tools/test/test_reserved_scan.py`

Judging the output: a `CLASH` line gives the reading's line, the letter and what reserves it. It is a review aid, not a
failure, and the exit status is 0 with such lines as without them. A line whose letter the notation file reserves ends in
`notation row <id>`; if the Lean side reserves the letter too, the Lean place comes first and `; notation row <id>` follows
it. The second reader of a new or edited reading reads the `CLASH` lines whose label (in brackets) starts `New.Data` and
every line that ends in a notation row; such a line is a finding only when the reading gives that letter a different
meaning, and then the letter is renamed in the reading. If it means the same thing, it is no finding; `--allow` with that
symbol leaves its lines out. There is no sweep of existing readings and no check on the count. Expect many lines: on
2026-12-04, over the 362 layered readings then in `readings/en/layered/`, against the pinned proof, the median was 98
`CLASH` lines per reading (lowest 2, highest 294).

The test has an optional history control that replays four earlier versions of two readings. Those commits are in
[engram-agents/riemann-explained](https://github.com/engram-agents/riemann-explained), not here. In a clone of that repository run
`git fetch origin refs/pull/542/head refs/pull/544/head 9baa4ef5ab1e9a0725550c5127b9314ca49e9435 dca875efd9eef3bbc04e83eade6e0e6992a319af 152f1c99b791603f23b4887c252d1fcefdc8ad59 ab79b07fedf128ea89aec13503a460575e875d20`,
then here run `python3 tools/test/test_reserved_scan.py --public-history-repo CLONE --lean-repo proof`. It writes those
readings only to a temporary folder. (`--real-drafts-root` is a second control, over private drafts.)

**`tools/scan_graph.py SRC_ROOT OUT_DIR`** answers: which Lean files exist, how big, what do they import? It writes
`files.tsv` (one row per file, with word counts) and `edges.tsv` (one row per internal import), from the source text only;
nothing is compiled. `reserved_scan.py` takes its comment mask from it. A normal run first runs the self-test silently. A run
that checks nothing (no `.lean` file under SRC_ROOT) writes nothing, and if OUT_DIR already holds a file that run would have
written it prints `OUT_DIR holds files from an earlier run: <names>; this run wrote nothing`; it does not delete them. The
self-test case `AGREE1` compares with `import_closure.py`, which is not in this repository, so here it is reported as `SKIP`.
The contract and the limits are in the tool's docstring.
`python3 tools/scan_graph.py SRC_ROOT OUT_DIR` and `python3 tools/scan_graph.py --selftest`

**`tools/lean_decls.py`** is a small library, not a command: the text rule for reading Lean declarations (the regexes and
`parse_decls`), which `reserved_scan.py` uses. It has no `--selftest`; some of what `parse_decls` returns is asserted in
`tools/test/test_reserved_scan.py`.

## Exit codes

- `check_layered_readings.py`: 0 no refusal (a `draft` reading is not a refusal); 1 a refusal, or `CHECKED NOTHING` (no reading in DIR); 2 usage error, DIR not a folder, or a reading that is not UTF-8; 4 the self-test failed, nothing reported. `--selftest`: 0 all pass, 4 any fails. `--items PATH`: 0 every reading clean; 1 a refusal (clean readings still print) or `CHECKED NOTHING`; 2 usage error or unreadable input; 4 the self-test failed.
- `check_notation.py`: 0 no refusal; 1 a refusal, or `CHECKED NOTHING` (no concept); 2 usage error, or an input that cannot be read (the table, the stars, a repeated JSON key, a JSON nested too deeply, a pin git cannot read); 4 the self-test failed, nothing reported (the REFUSED line on stderr names the failing cases). `--used-in`: 0 printed; 2 as above. `--selftest`: 0 all pass, 4 any fails.
- `readkit.py`: `kit`: 0 skeleton written; 1 nothing written (not a star or ambiguous, no source record for the star, no proof lines, the skeleton refused by the repository checker, or the skeleton file exists); 2 usage error, `--out` inside `--pub` or `--src`, a repository checker that is not found, cannot be loaded, crashes or returns the wrong shape, an empty `--repo` or one that is a file, or an input that cannot be read or is of the wrong shape. `check`: 0 no refusal (advisories do not refuse); 1 a refusal of the checker, a statement that is not a star, or a `TODO` left; 2 usage error, a checker that is not found, cannot be loaded, crashes or returns the wrong shape, or unreadable input (a missing or non-UTF-8 reading included). `doc`: 0 every name printed; 1 a name that is not a star or has no source record (the other names are still printed); 2 usage error or unreadable input. `cite`: 0 matches found; 1 zero matches; 2 usage error or an unreadable FILE (or a bad `--regex`). `check-cites`: 0 at least one cite and no failed cite (unchecked cites included); 1 at least one failed cite; 2 DRAFT or `--src` unreadable, or usage error; 3 no cite in the draft (`0 cites`). `--selftest`: 0 all pass, 4 any fails.
- `build_layered_readings.py`: 0 built (a `draft` reading builds unless `--for-publication`); 1 refused, nothing written (a refusal of the check, `LREAD-*` of the host, `SKEL-MATHS-DRAFT`, or `CHECKED NOTHING`); 2 usage error, or an input that cannot be read (a symlink, a file over 8 MiB, a map index of the wrong shape, an output folder inside an input folder); 4 the self-test failed, nothing reported. `--selftest`: 0 all pass, 4 any fails.
- `lean_statement_cut.py --selftest`: 0 all pass, 4 any fails; any other command line is a usage error, exit 2.
- `check_lean_blocks.py`: 0 every block of every note is verbatim or acknowledged (a note with no `lean` block passes, as checked 0); 1 a block that is whitespace-only or not found, or a listed file that is missing (a note that cannot be read also ends with status 1, with a Python traceback); 2 usage error, or a note with blocks and no parsable file table; 4 the self-test failed, no result reported. `--selftest`: 0 all pass, 4 a case fails or the self-test leaves files in its temporary folder.
- `proof_pin.py`: 0 all pass (`get`: the value printed); 1 one or more refusals; 2 usage error. `--selftest`: 0 all pass, 4 any fails.
- `reserved_scan.py`: 0 the scan ran, with or without `CLASH` lines (also when citations outside `New`, or of generated instance names, were skipped, `PARTIAL`); 2 a refusal (`REFUSED: ...` on stderr, for example a missing reading or notation file, a reading with no code span, no `--lean-repo`, a HEAD that is not the pin, no citation under `## What this proof uses`, or a `New.*` citation that does not resolve and is not skipped as a generated instance name) or a usage error; any other status means the scan did not finish normally: Python older than 3.12, a crash, or output that could not be written.
- `scan_graph.py`: 0 clean; 1 an unresolved import under a folder or file of the root, an undecodable or unreadable file, or no `.lean` file; 2 usage error or SRC_ROOT not a directory; 4 the self-test failed, no result reported. `--selftest`: 0 all pass (a skipped case does not fail), 4 any fails.
