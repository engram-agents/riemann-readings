#!/usr/bin/env python3
"""Contract tests for tools/reserved_scan.py, using synthetic Lean trees only."""
import sys
if sys.version_info[:2] < (3, 12):
    raise SystemExit("test_reserved_scan.py: needs Python 3.12 or newer")
import argparse
import json, os, shutil, subprocess, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from lean_decls import parse_decls
from scan_graph import mask_comments
TOOL = ROOT / "tools" / "reserved_scan.py"
PY = shutil.which("python3.12") or sys.executable
ROOT_CLASS_SOURCE = """namespace New.Variety
class P where
  plain : Nat
class inductive _root_.New.Variety.HasProjEmbedding (s : X) : Prop
  | mk
end New.Variety
"""
BARE_CLASS_INDUCTIVE_SOURCE = """namespace New.Variety
class inductive
class Q where
  q : Nat
end New.Variety
"""

def run(*args): return subprocess.run([PY, str(TOOL), *map(str,args)], text=True, capture_output=True)
def run_combined(*args): return subprocess.run([PY, str(TOOL), *map(str,args)], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
def help_text():
    # A wide COLUMNS keeps argparse from splitting a hyphenated term across two lines.
    r=subprocess.run([PY,str(TOOL),"--help"],text=True,capture_output=True,env={**os.environ,"COLUMNS":"100000"})
    ok(r.returncode==0,(r.returncode,r.stdout,r.stderr))
    return " ".join(r.stdout.split())
def write(p,s): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(s,encoding="utf-8")
def ok(v,m):
    if not v: raise AssertionError(m)
# A CLASH line does not change the exit status, so a hit and its absence are both read from stdout.
def clashes(r,*parts): return [line for line in r.stdout.splitlines() if line.startswith("CLASH ") and all(p in line for p in parts)]
def hit(r,*parts): return r.returncode == 0 and bool(clashes(r,*parts))
def quiet(r): return r.returncode == 0 and "CLASH" not in r.stdout
def fixture(td):
    td=Path(td); lean=td/"lean"; src=lean/"grh/src"
    write(lean / ".gitignore", "ignored/\n")
    write(src/"New/Reduction/Data/AdmissibleData.lean", """namespace New
structure Data where
  m : Nat
  r : Nat
  dataLong : Nat
namespace Data
def k : Nat := 0
def longName : Nat := 0
end Data
end New
""")
    write(src/"New/Target.lean", """namespace New.Target
/-- ordinary prose only. -/
def foo (longBinder : Nat) : Nat := longBinder
structure Cited where
  q : Nat
  longField : Nat
  weight_pos (v : Nat) : Nat
  /-
  phantom : Nat
  -/
/-- uncited doc has `valueAt a μ x`. -/
def uncited : Nat := 0
end New.Target
""")
    write(src/"New/Side.lean", """namespace New.Side
/-- The value uses `valueAt a μ x`. -/
@[inline]
def pointsOver (x : Nat) : Nat := x
end New.Side
""")
    write(src/"New/Ωmega.lean", """namespace New.Ωmega
/-- Greek declaration. -/
def σ : Nat := 0
end New.Ωmega
""")
    write(src/"New/Forms.lean", """namespace New.Forms
def existsCase : Prop := ∃ α, True
def uniqueCase : Prop := ∃! β, True
def sumCase := ∑ γ ∈ s, γ
def prodCase := ∏ δ ∈ s, δ
def multiCase : Prop := ∃ χ ψ, True
def typedCase : Prop := ∃ ω : Nat, True
end New.Forms
""")
    write(src/"New/Strings.lean", '''namespace New.T
structure C where
  message : String := "
  phantom : Nat
  /- ordinary-string comment marker -/
  "
  rawMessage : String := r#"
  rawPhantom : Nat
  -- raw-string comment marker
  "#
  quote : Char := '"'
  apostrophe : Char := '\\''
  sibling' : Nat
  μ : Nat
end New.T
''')
    write(src/"New/Root.lean", ROOT_CLASS_SOURCE)
    for a in (["git","init","-q"],["git","config","user.email","test@example.invalid"],["git","config","user.name","test"],["git","add","."],["git","commit","-qm","fixture"]): subprocess.run(a,cwd=lean,check=True)
    pin=subprocess.check_output(["git","rev-parse","HEAD"],cwd=lean,text=True).strip()
    note=td/"notation.json"; note.write_text(json.dumps({"rows":[{"id":"row-z","symbol":"z","synonyms":[["zed"]]},{"id":"row-e","symbol":"e","synonyms":[]}]}),encoding="utf-8")
    def reading(n,c,b):
        p=td/n; p.write_text("## What this proof uses\n- {lean "+c+"}\n\n## Proof\n"+b+"\n",encoding="utf-8"); return p
    return lean,pin,note,reading
def public_history_checks(repo, lean):
    repo, lean = Path(repo), Path(lean)
    path542 = "readings/en/layered/New.Exchange.eq_zero_of_petersson_translate_eq_zero.md"
    path544 = "readings/en/layered/New.Lift.KummerChart.PairingSide.SidePairing.isScaledCupCoboundary_of_cut_windows.md"
    cases = (("9baa4ef5ab1e9a0725550c5127b9314ca49e9435", path542, "k", "AdmissibleData.lean:200", True),
             ("dca875efd9eef3bbc04e83eade6e0e6992a319af", path542, "k", "", False),
             ("152f1c99b791603f23b4887c252d1fcefdc8ad59", path544, "μ", "SidePoints.lean:253", True),
             ("ab79b07fedf128ea89aec13503a460575e875d20", path544, "μ", "", False))
    with tempfile.TemporaryDirectory() as td:
        for number, (rev, path, token, origin, want) in enumerate(cases):
            shown = subprocess.run(["git", "-C", str(repo), "show", rev + ":" + path], text=True, capture_output=True)
            ok(shown.returncode == 0, (rev, shown.stderr))
            reading = Path(td) / ("reading-%d.md" % number)
            reading.write_text(shown.stdout, encoding="utf-8")
            r = run(reading, "--lean-repo", lean)
            found = clashes(r, repr(token))
            ok(r.returncode == 0, (rev, r.returncode, r.stdout, r.stderr))
            ok(bool(found) == want and (not origin or origin in "\n".join(found)), (rev, r.stdout, r.stderr))
            limited = run(reading, "--notation-only")
            ok(limited.returncode == 0 and not clashes(limited, repr(token)), (rev, limited.returncode, limited.stdout, limited.stderr))
    print("reserved_scan public-history target checks: PASS")

def real_draft_checks(root, lean):
    root, lean = Path(root), Path(lean)
    cases = (("pettranslate/reading-d3.md", "k", "AdmissibleData.lean", True),
             ("pettranslate/reading-d4.md", "k", "", False),
             ("cupwindows/reading-d2.md", "μ", "SidePoints.lean", True),
             ("cupwindows/reading-d3.md", "μ", "", False))
    for rel, token, origin, want in cases:
        r = run(root / rel, "--lean-repo", lean)
        found = clashes(r, repr(token))
        ok(r.returncode == 0, (rel, r.returncode, r.stdout, r.stderr))
        ok(bool(found) == want and (not origin or origin in "\n".join(found)), (rel, r.returncode, r.stdout, r.stderr))
        limited = run(root / rel, "--notation-only")
        ok(limited.returncode == 0 and not clashes(limited, repr(token)), (rel, limited.returncode, limited.stdout, limited.stderr))
    print("reserved_scan real-draft target checks: PASS")

def commit(lean):
    subprocess.run(["git","add","."],cwd=lean,check=True); subprocess.run(["git","commit","-qm","more"],cwd=lean,check=True)
    return subprocess.check_output(["git","rev-parse","HEAD"],cwd=lean,text=True).strip()

def citation_name_checks():
    with tempfile.TemporaryDirectory() as td:
        lean,_,note,reading=fixture(td)
        write(lean/"grh/src/New/Script.lean","""namespace New
/-- ordinary prose only. -/
def 𝒮 : Nat := 0
end New
""")
        write(lean/"grh/src/New/Binders.lean","""namespace New.Binders
def real (x : ℝ) : Prop := ∀ x ∈ ℝ, True
def named (𝒯 : Nat) : Prop := ∃ 𝒰, True
def summed := ∑ 𝒱 ∈ s, 1
structure Fields where
  ℳ : Nat
end New.Binders
""")
        args=("--notation",note,"--lean-repo",lean,"--pin",commit(lean))
        def cite(c): return run(reading("cite.md",c,"free `w`"),*args)
        # A script-letter declaration resolves and the scan proceeds.
        for c in ("New.𝒮","New.𝒮 in New/Script.lean"):
            r=cite(c); ok(quiet(r) and "REFUSED" not in r.stderr,(c,r.returncode,r.stdout,r.stderr))
        r=run(reading("script-hit.md","New.𝒮","free `𝒮`"),*args); ok(hit(r,"'𝒮'","New/Script.lean:3"),(r.returncode,r.stdout,r.stderr))
        # Initials Lean's isIdFirst accepts, at the ends of each range: parsed, then not resolved.
        accepted=["a","z","A","Z","_"]+[chr(n) for n in (0x3b1,0x3ba,0x3bc,0x3c9,0x391,0x39f,0x3a1,0x3a4,0x3a9,0x3ca,0x3fb,0x1f00,0x1ffe,0x2100,0x2118,0x214f,0x1d49c,0x1d4ae,0x1d59f,0xc0,0xd6,0xd8,0xf6,0xf8,0xff,0x100,0x17f)]
        for ch in accepted:
            name="New.Zz."+ch+"x"
            r=cite(name); ok(r.returncode==2 and "missing declaration "+name in r.stderr,(hex(ord(ch)),r.returncode,r.stderr))
        # Initials Lean rejects are malformed, including λ, Π and Σ inside the Greek block.
        rejected=["∑","λ","Π","Σ","×","÷","1","'","′","₀","!"]+[chr(n) for n in (0xbf,0x180,0x390,0x3aa,0x3b0,0x3fc,0x1eff,0x1fff,0x20ff,0x2150,0x1d49b,0x1d5a0)]
        for ch in rejected:
            for name in ("New.Zz."+ch+"x","New."+ch+".x",ch+"x.y"):
                r=cite(name); ok(r.returncode==2 and "malformed citation" in r.stderr,(hex(ord(ch)),name,r.returncode,r.stderr))
        # Later characters keep what was accepted and add letter-like and subscript ones; not ! or ?.
        for ch in ["0","_","'","′","λ","Π","Σ","℘","℀"]+[chr(n) for n in (0x2080,0x2089,0x2090,0x209c,0x1d62,0x1d6a,0x2c7c)]:
            name="New.Zz.x"+ch
            r=cite(name); ok(r.returncode==2 and "missing declaration "+name in r.stderr,(hex(ord(ch)),r.returncode,r.stderr))
        for ch in ("!","?","∑","×","÷","-"):
            r=cite("New.Zz.x"+ch); ok(r.returncode==2 and "malformed citation" in r.stderr,(ch,r.returncode,r.stderr))
        # Cited-file path components.
        for part in ("ℳ","℘x","𝒮/Deep","Ωmega℘"):
            r=cite("New.Zz.x in New/"+part+".lean"); ok(r.returncode==2 and "missing cited file" in r.stderr,(part,r.returncode,r.stderr))
        for part in ("λ","Πx","Σ","×","÷","∑"):
            r=cite("New.Zz.x in New/"+part+".lean"); ok(r.returncode==2 and "malformed cited file" in r.stderr,(part,r.returncode,r.stderr))
        # Binder and field collection are not widened.
        r=run(reading("not-widened.md","New.Binders.real","`ℝ` `𝒯` `𝒰` `𝒱` `ℳ`"),*args); ok(quiet(r),(r.returncode,r.stdout,r.stderr))
        r=run(reading("binder-control.md","New.Binders.real","`x`"),*args); ok(hit(r,"'x'","cited-file binder"),(r.returncode,r.stdout,r.stderr))

GEN_SOURCE = """namespace New.Variety
structure ReducedClosure where
  q : Nat
/-- Every family has a closure. -/
instance : Nonempty (ReducedClosure F) := by
  exact thing
instance (C : ReducedClosure F) : AlgebraicGeometry.IsReduced C.scheme.left :=
  C.property
@[simp] noncomputable instance (priority := 100) {α : Type}
    [Inhabited α] (n : Nat := 3) :
    Small.{0} α where
  x := 1
instance : ∀ i : ι, AddCommMonoid (M i) := fun i => inferInstance
instance : (forget C).Full := inferInstance
scoped instance : Zero Foo := ⟨0⟩
instance (priority := 50) namedOne : Countable Foo := inferInstance
instance instNamed : Finite Foo := inferInstance
-- instance : Commented Foo := inferInstance
/-
instance : Blocked Foo := inferInstance
-/
def text : String := "
instance : Stringy Foo := inferInstance
"
instance : DecidableEq Foo
  | a, b => isTrue rfl
instance : Fintype Foo :=
  inferInstance
instance : Nonempty Dup := inferInstance
instance instNonemptyDup : Nonempty Dup := inferInstance
end New.Variety
namespace New
namespace Variety
section
instance : Inv Foo := inferInstance
end
end Variety
end New
namespace New.Other
instance : Unique Foo := inferInstance
end New.Other
"""

def generated_instance_checks():
    with tempfile.TemporaryDirectory() as td:
        lean,_,note,reading=fixture(td)
        write(lean/"grh/src/New/Gen.lean",GEN_SOURCE)
        write(lean/"grh/src/New/GenTwo.lean","""namespace New.Variety
instance instNonemptyDup : Nonempty Dup := inferInstance
instance : Finite Foo := inferInstance
end New.Variety
""")
        write(lean/"grh/src/New/GenThree.lean","""namespace New.Variety
instance : Nonempty Foo := inferInstance
end New.Variety
""")
        args=("--notation",note,"--lean-repo",lean,"--pin",commit(lean))
        def cite(c,body="free `w`"): return run(reading("gen.md",c,body),*args)
        def skipped(c):
            r=cite(c); name=c.split(" in ")[0]
            ok(quiet(r) and "REFUSED" not in r.stderr and "NOTICE: skipped generated-instance citation %s at reading line 2" % name in r.stderr and r.stderr.splitlines()[-1].startswith("PARTIAL: "),(c,r.returncode,r.stdout,r.stderr))
        def refused(c,want):
            r=cite(c); ok(r.returncode==2 and want in r.stderr and "NOTICE" not in r.stderr,(c,r.returncode,r.stdout,r.stderr))
        for c in ("New.Variety.instNonemptyReducedClosure","New.Variety.instNonemptyReducedClosure in New/Gen.lean","New.Variety.instIsReducedLeftScheme","New.Variety.instSmall","New.Variety.instAddCommMonoid","New.Variety.instFullForget","New.Variety.instZeroFoo","New.Variety.instFintypeFoo","New.Variety.instInvFoo","New.Other.instUniqueFoo"):
            skipped(c)
        # Misspellings: a named declaration, and the class in a generated-looking name.
        for c in ("New.Variety.ReducedClosur","New.Variety.instNamd","New.Variety.instNonemtpyReducedClosure","New.Variety.instnonemptyReducedClosure","New.Variety.NonemptyReducedClosure"):
            refused(c,"missing declaration "+c)
        # Only the head of the result type counts, not binder classes, arguments or qualifiers.
        for c in ("New.Variety.instReducedClosure","New.Variety.instInhabited","New.Variety.instAlgebraicGeometry"):
            refused(c,"missing declaration "+c)
        # Named instances, comments, strings and a header with no `:=`/`where` do not count.
        for c in ("New.Variety.instCountableFoo","New.Variety.instCommentedFoo","New.Variety.instBlockedFoo","New.Variety.instStringyFoo","New.Variety.instDecidableEqFoo"):
            refused(c,"missing declaration "+c)
        # No unnamed instance in the namespace, or one only in another namespace.
        refused("New.Target.instNonemptyReducedClosure","missing declaration New.Target.instNonemptyReducedClosure")
        refused("New.Variety.instUniqueFoo","missing declaration New.Variety.instUniqueFoo")
        refused("New.instNonemptyReducedClosure","missing declaration New.instNonemptyReducedClosure")
        # A file hint must hold the unnamed instance.
        refused("New.Variety.instNonemptyReducedClosure in New/Target.lean","cited file New/Target.lean at reading line 2 does not contain")
        refused("New.Variety.instNonemptyReducedClosure in New/Absent.lean","missing cited file New/Absent.lean")
        # A resolving name is used normally, and is never turned into a skip.
        r=cite("New.Variety.instNamed"); ok(quiet(r) and "NOTICE" not in r.stderr and "PARTIAL" not in r.stderr,(r.returncode,r.stdout,r.stderr))
        r=cite("New.Variety.instNamed","`q`"); ok(hit(r,"'q'","New/Gen.lean:3"),(r.returncode,r.stdout,r.stderr))
        refused("New.Variety.instNamed in New/Target.lean","does not contain New.Variety.instNamed")
        refused("New.Variety.instNonemptyDup","ambiguous declaration New.Variety.instNonemptyDup")
        # A name that resolves elsewhere stays refused under a wrong hint, even if that file has a matching unnamed instance.
        refused("New.Variety.instNonemptyDup in New/GenThree.lean","does not contain New.Variety.instNonemptyDup")
        skipped("New.Variety.instFiniteFoo in New/GenTwo.lean")
        refused("New.Variety.instFiniteFoo in New/Gen.lean","does not contain New.Variety.instFiniteFoo")
        # A reading whose only citation is skipped scans like one with only outside-New citations.
        r=run_combined(reading("only.md","New.Variety.instNonemptyReducedClosure","`k`"),*args); ok(hit(r,"'k'") and r.stdout.splitlines()[-1]=="PARTIAL: 0 outside-New citation(s) skipped, 1 generated-instance citation(s) skipped",(r.returncode,r.stdout))
        mixed=Path(td)/"mixed.md"; mixed.write_text("## What this proof uses\n- {lean Mathlib.Foo.bar} {lean New.Variety.instNonemptyReducedClosure} {lean New.Target.foo}\n\n## Proof\n`w`\n",encoding="utf-8")
        r=run(mixed,*args); ok(quiet(r) and r.stderr.splitlines()==["NOTICE: skipped outside-New citation Mathlib.Foo.bar at reading line 2","NOTICE: skipped generated-instance citation New.Variety.instNonemptyReducedClosure at reading line 2","PARTIAL: 1 outside-New citation(s) skipped, 1 generated-instance citation(s) skipped"],(r.returncode,r.stdout,r.stderr))
        # --notation-only reads no citation.
        r=run(reading("limited.md","New.Variety.instNonemtpy","free `w`"),"--notation",note,"--notation-only"); ok(quiet(r) and "NOTICE" not in r.stderr and "PARTIAL" not in r.stderr,(r.returncode,r.stdout,r.stderr))
        # The class name must start the rest, and the namespace must be the same one, not a parent.
        for c in ("New.Variety.instBogusNonempty","New.Variety.Deeper.instNonemptyReducedClosure"):
            refused(c,"missing declaration "+c)
        # Only characters Lean accepts inside an identifier: the others are parsed, then refused, never skipped.
        for ch in ("λ","Π","Σ","′","µ","ª","²","ƀ","д","中","٠"):
            c="New.Variety.instNonemptyReducedClosure"+ch; refused(c,"missing declaration "+c)
        for ch in ("'","0","_","α","é","℘","₀","ᵢ","ⱼ"):
            skipped("New.Variety.instNonemptyReducedClosure"+ch)

NEAR_SOURCE = """namespace New.Near
instance : NeZero n := inferInstance
instance : Marker Foo where
instance : @IsScalarTower R S A _ _ _ := inferInstance
instance : Q Foo := inferInstance
private instance : Zeta Foo := inferInstance
instance : ∀ a, ∀ b, Paired a b := fun _ _ => inferInstance
instance : Nowhere Foo := inferInstance
instance : Kept whereabouts
  | x => x
set_option maxHeartbeats 1 in instance : Hidden Foo := inferInstance
private instance (priority := 10) instNeZeroPrivateTen : NeZero 10 := inferInstance
instance instNeZeroTriangleExponentLong : NeZero 3 := inferInstance
instance instNeZeroNatB : NeZero 4 := inferInstance
def instNeZeroDefinedThing : Nat := 0
local instance instNeZeroLocalOne : NeZero 5 := inferInstance
scoped instance instNeZeroScopedTwo : NeZero 6 := inferInstance
scoped instance (priority := 50) instNeZeroPrioThree : NeZero 7 := inferInstance
@[reducible] noncomputable local instance
    instNeZeroNextLineFour : NeZero 8 := inferInstance
local instance instNeZeroUniverseFive.{u} : NeZero 9 := inferInstance
public meta instance instNeZeroPublicNine : NeZero 9 := inferInstance
def instneZeroLower : Nat := 0
local instance instneZeroSmall : NeZero 2 := inferInstance
end New.Near
namespace New
local instance Near.instNeZeroDottedSeven : NeZero 1 := inferInstance
end New
namespace New.Elsewhere
scoped instance _root_.New.Near.instNeZeroRootedSix : NeZero 1 := inferInstance
instance instNeZeroOnlyIndexedElsewhere : NeZero 1 := inferInstance
local instance instNeZeroOnlyScopedElsewhere : NeZero 1 := inferInstance
end New.Elsewhere
"""

def near_miss_checks():
    with tempfile.TemporaryDirectory() as td:
        lean,_,note,reading=fixture(td)
        write(lean/"grh/src/New/Near.lean",NEAR_SOURCE)
        write(lean/"grh/src/New/NearTwo.lean","""namespace New.Near
local instance instNeZeroOtherFileEight : NeZero 2 := inferInstance
end New.Near
""")
        args=("--notation",note,"--lean-repo",lean,"--pin",commit(lean))
        def cite(c): return run(reading("near.md",c,"free `w`"),*args)
        def skipped(c):
            r=cite(c); name=c.split(" in ")[0]
            ok(quiet(r) and "REFUSED" not in r.stderr and "NOTICE: skipped generated-instance citation %s at reading line 2" % name in r.stderr and r.stderr.splitlines()[-1].startswith("PARTIAL: "),(c,r.returncode,r.stdout,r.stderr))
        def refused(c,want=None):
            r=cite(c); ok(r.returncode==2 and (want or "missing declaration "+c) in r.stderr and "NOTICE" not in r.stderr,(c,r.returncode,r.stdout,r.stderr))
        # Real generated names, including a `where` instance with no `:=` and an `@Class` head.
        for c in ("New.Near.instNeZeroOfNat","New.Near.instMarkerFoo","New.Near.instIsScalarTowerRSA"):
            skipped(c)
        # A prefix of a named declaration, far beyond the distance rule.
        refused("New.Near.instNeZeroTriangle")
        # Within distance 2 of a named declaration without being its prefix: change, adjacent swap, two extra.
        for c in ("New.Near.instNeZeroNatC","New.Near.instNeZeroNtaB","New.Near.instNeZeroNatBxy"):
            refused(c)
        # Distance 3 is outside the rule.
        skipped("New.Near.instNeZeroNatBxyz")
        # A declaration of the index counts, not only an `instance`.
        refused("New.Near.instNeZeroDefinedThin")
        # Named instances the index does not hold: exact, shortened and mistyped.
        for c in ("LocalOne","ScopedTwo","PrioThree","NextLineFour","UniverseFive","PublicNine","DottedSeven","RootedSix","OtherFileEight","PrivateTen"):
            refused("New.Near.instNeZero"+c)
        refused("New.Near.instNeZeroScoped")
        refused("New.Near.instNeZeroLocalOen")
        # All files count, not only the cited one.
        refused("New.Near.instNeZeroOtherFileEight in New/Near.lean","cited file New/Near.lean at reading line 2 does not contain New.Near.instNeZeroOtherFileEight")
        # A near miss in another namespace does not block a generated name.
        for c in ("New.Near.instNeZeroOnlyIndexedElsewher","New.Near.instNeZeroOnlyScopedElsewher"):
            skipped(c)
        # `inst` with no capital after it is not an instance name of this shape, in the index or in the source.
        for c in ("New.Near.instNeZeroLower","New.Near.instNeZeroSmall"):
            skipped(c)
        # Two changed characters are distance 2; an adjacent swap plus a change is distance 3.
        refused("New.Near.instNeZeroNztC")
        skipped("New.Near.instNeZeroNtaC")
        # A `private` unnamed instance counts, every leading `∀` is passed, and `where` inside a name is not the keyword.
        for c in ("New.Near.instZetaFoo","New.Near.instPaired","New.Near.instNowhereFoo"):
            skipped(c)
        # A one-letter rest; a head cut at `where` inside a name; a header ended only by such a substring; an
        # unnamed instance that does not open its line.
        for c in ("New.Near.instQ","New.Near.instNoFoo","New.Near.instKeptFoo","New.Near.instHiddenFoo"):
            refused(c)
        # The documented limit: a named instance cited under another namespace that has a matching unnamed instance.
        for c in ("New.Near.instNeZeroOnlyIndexedElsewhere","New.Near.instNeZeroOnlyScopedElsewhere"):
            skipped(c)

def notation_suffix_checks():
    """Every `CLASH` line whose letter the notation table reserves ends with the notation row, whatever label wins."""
    with tempfile.TemporaryDirectory() as td:
        lean,_,_,_=fixture(td)
        write(lean/"grh/src/New/DataMore.lean","""namespace New.Data
abbrev h : Nat := 0
abbrev g : Nat := 0
end New.Data
""")
        write(lean/"grh/src/New/Bind.lean","""namespace New.Bind
def bound (y : Nat) (u : Nat) : Nat := y
structure Box where
  q : Nat
end New.Bind
""")
        pin=commit(lean)
        note=Path(td)/"suffix-notation.json"
        note.write_text(json.dumps({"rows":[{"id":"row-m","symbol":"m"},{"id":"row-k","symbol":"k"},{"id":"row-h","symbol":"h"},{"id":"row-mu","symbol":"μ"},{"id":"row-y","symbol":"y"},{"id":"row-syn","symbol":"longSymbol","synonyms":[["u"],"zed","Box.q"]},{"id":"row-w","symbol":"w"},{"id":"row-long","symbol":"dataLong"}]}),encoding="utf-8")
        page=Path(td)/"suffix.md"
        page.write_text("## What this proof uses\n- {lean New.Side.pointsOver} {lean New.Bind.bound}\n\n## Proof\n"+"".join("`%s`\n" % t for t in ("m","k","h","μ","y","u","zed","w","r","g","x","dataLong","Box.q")),encoding="utf-8")
        data="New/Reduction/Data/AdmissibleData.lean"
        want=["CLASH %s:%d %r reserved by %s" % (page,no,token,rest) for no,token,rest in (
            (5,"m",data+":3 (New.Data field); notation row row-m"),
            (6,"k",data+":7 (New.Data def); notation row row-k"),
            (7,"h","New/DataMore.lean:2 (New.Data abbrev); notation row row-h"),
            (8,"μ","New/Side.lean:2 (cited declaration docstring); notation row row-mu"),
            (9,"y","New/Bind.lean:2 (cited-file binder); notation row row-y"),
            (10,"u","New/Bind.lean:2 (cited-file binder); notation row row-syn"),
            (11,"zed","notation row row-syn"),
            (12,"w","notation row row-w"),
            (13,"r",data+":4 (New.Data field)"),
            (14,"g","New/DataMore.lean:3 (New.Data abbrev)"),
            (15,"x","New/Side.lean:2 (cited declaration docstring)"),
            # Table entries longer than one character: a symbol and a synonym, each won by a Lean place.
            (16,"dataLong",data+":5 (New.Data field); notation row row-long"),
            (17,"Box.q","New/Bind.lean:4 (cited-file structure field projection); notation row row-syn"),
            (17,"q","New/Bind.lean:4 (cited-file structure field)"))]
        args=("--notation",note,"--lean-repo",lean,"--pin",pin)
        r=run(page,*args); got=r.stdout.splitlines()
        ok(r.returncode==0 and r.stderr=="",(r.returncode,r.stdout,r.stderr))
        ok(len(got)==len(want),(len(got),r.stdout))
        for have,line in zip(got,want): ok(have==line,(have,line))
        for line in got[8:11]+got[-1:]: ok(line.endswith(")"),line)
        # --allow leaves out whole lines, with or without the suffix.
        r=run(page,*args,"--allow","m","zed","r")
        ok(r.returncode==0 and r.stderr=="" and r.stdout.splitlines()==[line for line in want if not any(" %r " % t in line for t in ("m","zed","r"))],(r.returncode,r.stdout,r.stderr))
        # --notation-only has no Lean place, so each line names its row once.
        r=run(page,"--notation",note,"--notation-only")
        rows=((5,"m","row-m"),(6,"k","row-k"),(7,"h","row-h"),(8,"μ","row-mu"),(9,"y","row-y"),(10,"u","row-syn"),(11,"zed","row-syn"),(12,"w","row-w"),(16,"dataLong","row-long"),(17,"Box.q","row-syn"))
        ok(r.returncode==0 and r.stdout.splitlines()==["CLASH %s:%d %r reserved by notation row %s" % (page,no,token,row) for no,token,row in rows],(r.returncode,r.stdout,r.stderr))

def main(real_root=None, public_repo=None, lean_repo=None):
  help=help_text()
  for term in ("`obtain`", "`rcases`", "`rintro` angle-bracket patterns", "`set`", "`let`", "`have`", "big ∑/∏ binders without `∈`", "`∏ τ,`", "relation existentials other than `∈`", "`∃ C₀ ≠ …`", "A generated anonymous instance name is not resolved by the text index", "may be skipped as partial coverage", "A `CLASH` line is a review aid, not a failure", "every line that ends in a notation row"):
    ok(term in help,(term,help))
  root_rows=parse_decls(ROOT_CLASS_SOURCE,mask_comments(ROOT_CLASS_SOURCE))
  ok(root_rows == [(2,"class","New.Variety.P",3,("New","Variety")),(4,"inductive","New.Variety.HasProjEmbedding",5,("New","Variety"))],root_rows)
  bare_rows=parse_decls(BARE_CLASS_INDUCTIVE_SOURCE,mask_comments(BARE_CLASS_INDUCTIVE_SOURCE))
  ok(bare_rows == [(3,"class","New.Variety.Q",4,("New","Variety"))],bare_rows)
  with tempfile.TemporaryDirectory() as td:
    lean,pin,note,reading=fixture(td)
    args=("--notation",note,"--lean-repo",lean,"--pin",pin)
    k=reading("k.md","New.Target.foo","free `2^(−k)`")
    r=run(k,*args); ok(hit(r,"'k'","AdmissibleData.lean"),(r.returncode,r.stdout,r.stderr))
    r=run(k,*args,"--allow","k", "μ"); ok(quiet(r),(r.returncode,r.stdout,r.stderr))
    r=run(k,"--notation",note,"--notation-only"); ok(quiet(r) and "limited" in r.stderr and "\'k\'" not in r.stdout,(r.returncode,r.stdout,r.stderr))
    two=reading("two.md","New.Target.foo","`k` and `zed`"); r=run(two,*args)
    want=["CLASH %s:5 'k' reserved by New/Reduction/Data/AdmissibleData.lean:7 (New.Data def)" % two, "CLASH %s:5 'zed' reserved by notation row row-z" % two]
    ok(r.returncode==0 and r.stdout.splitlines()==want and r.stderr=="",(r.returncode,r.stdout,r.stderr))
    r=run(two,*args,"--no-such-option"); ok(r.returncode==2 and "usage:" in r.stderr and r.stdout=="",(r.returncode,r.stdout,r.stderr))
    refusal=reading("refusal.md","New.Nope.missing","`zed`"); r=run(refusal,*args); ok(r.returncode==2 and r.stderr.startswith("REFUSED: ") and r.stdout=="",(r.returncode,r.stdout,r.stderr))
    legacy=reading("legacy.md","New.Target.foo","notation `zed`"); r=run(legacy,"--notation",note,"--notation-only"); ok(hit(r,"'zed'","notation row row-z"),(r.returncode,r.stdout,r.stderr))
    mu=reading("mu.md","New.Side.pointsOver","free `μ`")
    r=run(mu,*args); ok(hit(r,"'μ'","Side.lean"),(r.returncode,r.stdout,r.stderr))
    r=run(mu,"--notation",note,"--notation-only"); ok(quiet(r) and "'μ'" not in r.stdout,(r.returncode,r.stdout,r.stderr))
    fixed=reading("fixed.md","New.Side.pointsOver","replacement `q`")
    r=run(fixed,*args); ok(quiet(r) and "'k'" not in r.stdout and "'μ'" not in r.stdout,(r.returncode,r.stdout,r.stderr))
    boundary=reading("boundary.md","New.Target.foo","not free `sk` or `value`")
    r=run(boundary,*args); ok(quiet(r) and "'k'" not in r.stdout,(r.returncode,r.stdout,r.stderr))
    euler=reading("euler.md","New.Target.foo","Euler `e^x`"); r=run(euler,*args); ok(quiet(r) and "'e'" not in r.stdout,(r.returncode,r.stdout,r.stderr))
    fake_doc=reading("fake-doc.md","New.Side.pointsOver","not a free `v`"); r=run(fake_doc,*args); ok(quiet(r),(r.returncode,r.stdout,r.stderr))
    data_field=reading("data-field.md","New.Target.foo","field `dataLong`"); r=run(data_field,*args); ok(hit(r,"'dataLong'","New.Data field"),(r.returncode,r.stdout,r.stderr))
    fields=reading("fields.md","New.Target.foo","fields `longField` and `q`"); r=run(fields,*args); ok(hit(r,"'q'","structure field") and "'longField'" not in r.stdout,(r.returncode,r.stdout,r.stderr))
    fake=reading("fake.md","New.Target.foo","literal ``{lean New.Nope.missing}`` and `q`"); r=run(fake,*args); ok(hit(r,"'q'") and "missing declaration" not in r.stderr,(r.returncode,r.stdout,r.stderr))
    hinted_ok=reading("hinted-ok.md","New.Target.foo in New/Target.lean","`q`"); r=run(hinted_ok,*args); ok(hit(r,"'q'","New/Target.lean"),(r.returncode,r.stdout,r.stderr))
    greek=reading("greek.md","New.Ωmega.σ in New/Ωmega.lean","`σ`"); r=run(greek,*args); ok(hit(r,"'σ'","New/Ωmega.lean"),(r.returncode,r.stdout,r.stderr))
    binders=reading("binders.md","New.Forms.existsCase","`α` `β` `γ` `δ`"); r=run(binders,*args); ok(all(hit(r,repr(token),"Forms.lean:%d " % line) for token,line in (("α",2),("β",3),("γ",4),("δ",5))),(r.returncode,r.stdout,r.stderr))
    exists_more=reading("exists-more.md","New.Forms.existsCase","`χ` `ψ` `ω`"); r=run(exists_more,*args); ok(all(hit(r,repr(token),"Forms.lean:%d " % line) for token,line in (("χ",6),("ψ",6),("ω",7))),(r.returncode,r.stdout,r.stderr))
    fake_binders=reading("fake-binders.md","New.Forms.existsCase","`αβ` `ε`"); r=run(fake_binders,*args); ok(quiet(r),(r.returncode,r.stdout,r.stderr))
    projection=reading("projection.md","New.Target.foo","`Cited.q` `Cited.weight_pos`"); r=run(projection,*args); ok(hit(r,"'Cited.q'","New/Target.lean:5") and hit(r,"'Cited.weight_pos'","New/Target.lean:7"),(r.returncode,r.stdout,r.stderr))
    field_citation=reading("field-citation.md","New.Target.Cited.weight_pos","`q`"); r=run(field_citation,*args); ok(hit(r,"'q'","New/Target.lean:5"),(r.returncode,r.stdout,r.stderr))
    data_field_citation=reading("data-field-citation.md","New.Data.dataLong","`k`"); r=run(data_field_citation,*args); ok(hit(r,"'k'","AdmissibleData.lean"),(r.returncode,r.stdout,r.stderr))
    phantom=reading("phantom.md","New.Target.foo","`phantom`"); r=run(phantom,*args); ok(quiet(r),(r.returncode,r.stdout,r.stderr))
    string_fields=reading("string-fields.md","New.T.C.message","`C.message` `C.rawMessage` `C.quote` `C.apostrophe` `C.sibling'` `C.μ`"); r=run(string_fields,*args); ok(all(hit(r,repr(token),"Strings.lean:%d " % line) for token,line in (("C.message",3),("C.rawMessage",7),("C.quote",11),("C.apostrophe",12),("C.sibling'",13),("C.μ",14))),(r.returncode,r.stdout,r.stderr))
    string_phantom=reading("string-phantom.md","New.T.C.phantom","`q`"); r=run(string_phantom,*args); ok(r.returncode==2 and "missing declaration New.T.C.phantom" in r.stderr,(r.returncode,r.stdout,r.stderr))
    raw_string_phantom=reading("raw-string-phantom.md","New.T.C.rawPhantom","`q`"); r=run(raw_string_phantom,*args); ok(r.returncode==2 and "missing declaration New.T.C.rawPhantom" in r.stderr,(r.returncode,r.stdout,r.stderr))
    plain_class=reading("plain-class.md","New.Variety.P","`P`"); r=run(plain_class,*args); ok(hit(r,"'P'","New/Root.lean:2","cited-file class"),(r.returncode,r.stdout,r.stderr))
    class_inductive=reading("class-inductive.md","New.Variety.HasProjEmbedding","`q`"); r=run(class_inductive,*args); ok(quiet(r),(r.returncode,r.stdout,r.stderr))
    phantom_inductive=reading("phantom-inductive.md","New.Variety.inductive","`q`"); r=run(phantom_inductive,*args); ok(r.returncode==2 and "missing declaration New.Variety.inductive" in r.stderr,(r.returncode,r.stdout,r.stderr))
    partial_only=reading("partial-only.md","Mathlib.Foo.bar","`w`"); r=run_combined(partial_only,*args); ok(quiet(r) and r.stdout.splitlines()[-1].startswith("PARTIAL"),(r.returncode,r.stdout))
    partial_hit=Path(td)/"partial-hit.md"; partial_hit.write_text("## What this proof uses\n- {lean Mathlib.Foo.bar} {lean New.Target.foo}\n\n## Proof\n`q`\n",encoding="utf-8"); r=run_combined(partial_hit,*args); ok(hit(r,"'q'","New/Target.lean") and r.stdout.splitlines()[-1].startswith("PARTIAL"),(r.returncode,r.stdout))
    no=reading("no.md","New.Target.foo","no span")
    r=run(no,*args); ok(r.returncode==2 and "code spans" in r.stderr,(r.returncode,r.stdout,r.stderr))
    absent=Path(td)/"absent.md"; absent.write_text("## What this proof uses\nnone\n\n`k`\n",encoding="utf-8")
    r=run(absent,*args); ok(r.returncode==2 and "rests-on" in r.stderr,(r.returncode,r.stdout,r.stderr))
    missing=reading("missing.md","New.Nope.missing","`k`"); r=run(missing,*args); ok(r.returncode==2 and "missing declaration" in r.stderr,(r.returncode,r.stdout,r.stderr))
    hinted=reading("hinted.md","New.Target.foo in New/Missing.lean","`k`"); r=run(hinted,*args); ok(r.returncode==2 and "missing cited file" in r.stderr,(r.returncode,r.stdout,r.stderr))
    data_path=lean/"grh/src/New/Reduction/Data/AdmissibleData.lean"
    original=data_path.read_text(encoding="utf-8")
    data_path.write_text(original.replace("def k : Nat := 0", "def changed : Nat := 0"),encoding="utf-8")
    subprocess.run(["git","update-index","--assume-unchanged",str(data_path.relative_to(lean))],cwd=lean,check=True)
    r=run(k,*args); ok(hit(r,"'k'","AdmissibleData.lean"),(r.returncode,r.stdout,r.stderr))
    subprocess.run(["git","update-index","--no-assume-unchanged",str(data_path.relative_to(lean))],cwd=lean,check=True)
    data_path.write_text(original,encoding="utf-8")
    write(lean/"ignored/extra.lean", "namespace New\nend New\n"); r=run(k,*args); ok(hit(r,"'k'","AdmissibleData.lean"),(r.returncode,r.stdout,r.stderr)); shutil.rmtree(lean/"ignored")
    write(lean/"grh/src/New/Another.lean","namespace New.Side\ndef pointsOver : Nat := 0\nend New.Side\n")
    subprocess.run(["git","add","."],cwd=lean,check=True); subprocess.run(["git","commit","-qm","duplicate"],cwd=lean,check=True); pin2=subprocess.check_output(["git","rev-parse","HEAD"],cwd=lean,text=True).strip()
    r=run(mu,"--notation",note,"--lean-repo",lean,"--pin",pin2); ok(r.returncode==2 and "ambiguous" in r.stderr,(r.returncode,r.stdout,r.stderr))
  citation_name_checks()
  generated_instance_checks()
  near_miss_checks()
  notation_suffix_checks()
  print("reserved_scan contract tests: PASS")
  if real_root is not None: real_draft_checks(real_root, lean_repo)
  if public_repo is not None: public_history_checks(public_repo, lean_repo)
if __name__=="__main__":
  parser=argparse.ArgumentParser()
  parser.add_argument("--real-drafts-root", type=Path)
  parser.add_argument("--lean-repo", type=Path)
  parser.add_argument("--public-history-repo", type=Path)
  args=parser.parse_args()
  if args.lean_repo is None and (args.real_drafts_root is not None or args.public_history_repo is not None): parser.error("history checks require --lean-repo")
  main(args.real_drafts_root,args.public_history_repo,args.lean_repo)
