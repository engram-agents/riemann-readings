# riemann-readings

Layered readings of declarations of a Lean proof of the generalized Riemann hypothesis for Dirichlet L-functions,
[lsernau/grh-lean](https://github.com/lsernau/grh-lean). A reading says, in mathematical language, what one result states, how its
proof goes, which results it uses, and what the reader did not open. A reading is a draft until a second reader has signed it.

These files moved here from [engram-agents/riemann-explained](https://github.com/engram-agents/riemann-explained) (at commit
`2fa4a7de080a95c0250b1750d5edc097c70927b6`), with their history. Pull request numbers in the older commit messages are numbers in that
repository. Four files came later: `tools/reserved_scan.py` and its test, with the history of the one commit that wrote them,
and `tools/lean_decls.py` and `tools/scan_graph.py`, copied without history from `1e917ae1a3775f92a8e5afbc94a05f0829ba43bb`.

Not everything under `readings/en/` there moved. Two readings in an older format,
`readings/en/Criterion.LFunction_ne_zero_of_primeRemainder_le.md` and `readings/en/PrimeNumberTheorem.eventually_abs_primeRemainder_le.md`,
and their index `readings/en/readings.json` belong to that repository's Lean map and stay there.

## Layout

- `readings/en/layered/`: one reading per file, `<Lean name>.md`, with the second reader's sidecar `<Lean name>.second-read.json`
  where there is one.
- `readings/en/notation.json`: the index of the symbols the readings use.
- `readings/en/pages/`: longer reader's pages.
- `skills/reading-a-result/`: how to choose a result, read it, write the reading and have it second-read.
- `tools/`: the checkers and helpers, described in [docs/tools.md](docs/tools.md).
- `PROOF-PIN`: the proof these readings are about.

## PROOF-PIN

A reading cites names and line numbers of the Lean source, so it is only meaningful against one version of that source. `PROOF-PIN`
names the proof repository, the commit and the Lean toolchain. `tools/proof_pin.py check` refuses a notation table that names another
version, and with `--proof` a checkout that is at another version. The checks on each pull request into `main` fetch the proof at
the pinned commit and run that comparison.

## Edition tags

The website's build reads the readings at an edition tag. Exactly one tag of the form `YYYY.MM.DD` or `YYYY.MM.DD.N` (a real
date; `N` positive, with no leading zero) must point at the commit it reads. The tag may be lightweight or annotated; other
tags are ignored.

## Running the checks

Python 3.12 or newer, standard library only; some self-tests also need `git`.

```
python3 tools/check_layered_readings.py readings/en/layered
python3 tools/proof_pin.py check
```

With a checkout of the proof at the pinned commit in `proof/` (ignored by git):

```
git clone https://github.com/lsernau/grh-lean proof
git -C proof checkout "$(python3 tools/proof_pin.py get commit)"
python3 tools/proof_pin.py check --proof proof
```

These tools have a self-test:

```
for t in proof_pin check_layered_readings check_notation build_layered_readings lean_statement_cut readkit resolve_lean_names check_lean_blocks scan_graph; do
  python3 tools/$t.py --selftest || echo "FAILED: $t"
done
```

`tools/reserved_scan.py` has a separate test, `python3 tools/test/test_reserved_scan.py`. Before opening a pull request with a
reading, scan it for reserved letters by hand, with the proof checkout above. It usually prints many `CLASH` lines, which are
a review aid and not a failure; [docs/tools.md](docs/tools.md) says which to read and how to judge them:

```
python3 tools/reserved_scan.py readings/en/layered/NAME.md --lean-repo proof
```

The checks above do not show that a reading is mathematically right, and the repository check of the readings does not know whether a
cited Lean name or line exists. Some tools need inputs that are not in this repository: `tools/check_notation.py`, run in full,
needs the star list of the atlas; `tools/resolve_lean_names.py` needs a compiled index of the proof; `tools/readkit.py` needs the atlas data and the Lean source; and
`tools/build_layered_readings.py` needs the compiled index of the proof, on a build host.

## Licence

Two licences, by kind of file.

- **Code.** The programs under `tools/` are released under the Apache License 2.0; the full terms are in [LICENSE-CODE](LICENSE-CODE).
- **Text.** Everything else that we wrote (the readings, the notation table, the skill, the documentation) is released under
  Creative Commons Attribution 4.0 International; the full terms are in [LICENSE](LICENSE).

Neither licence covers what is not ours: text quoted from [lsernau/grh-lean](https://github.com/lsernau/grh-lean) keeps that
repository's licence, the Apache License 2.0. Its licence and notices are in [third-party/grh-lean](third-party/grh-lean/README.md).
