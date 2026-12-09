#!/bin/sh
# Use a new olean tree. Input consists of the named sources and pinned upstream Lean artifacts.
set -eu
cd "$(dirname "$0")"
mkdir -p build
case "${1:-core}" in
  core) modules="Exhaustion Coefficients Binary Padding RankTwo TwoRows Increment Units FirstBoundary Reduction Alternant Schur Weights Symmetry Expansion Contraction Shells GapBounds Cap Bulk Thin Unequal Comparisons Pieri Horizontal DropLast EvenRound Center Constrained Marked BulkUniformity BulkFamily MarkedRatio Tableau FiberFunctions FirstHit PackEquiv Progression RadialBase SlotBase SplitInverse TailAlt TraceRank Adams CasGap MatrixUnits RadialAlgebra RadialInterior RadialString SlotRecurrence SlotSplit SlotSymmetry AdamsSum CasForm Central RadialTrace Restrict WeightMaps Words ActionTraces CasAction Pack WidthCap WordBracket WordForm CasKernel GridInvariant WordLift Character PackDelete GridWeight OuterMap OuterStep Narrow WideReduction"; audit=Audit; target=core ;;
  embedding) modules="Embedding"; audit=AuditEmbedding; target=embedding ;;
  *) echo 'Usage: ./verify.sh [core|embedding]' >&2; exit 2 ;;
esac
FIXEDRANK_OUT=$(mktemp -d "$PWD/build/$target.XXXXXX")
export FIXEDRANK_OUT
mkdir -p "$FIXEDRANK_OUT/FixedRank"
echo "Build directory $FIXEDRANK_OUT"
./lean-local --version
check() {
  echo "Checking $1"
  ./lean-local -j2 -DwarningAsError=true -o "$FIXEDRANK_OUT/$1.olean" "$1.lean"
}
for m in $modules; do check "FixedRank/$m"; done
if [ "$target" = core ]; then check FixedRank; fi
./lean-local -j2 -DwarningAsError=true "$audit.lean" > "$FIXEDRANK_OUT/axioms.txt"
cat "$FIXEDRANK_OUT/axioms.txt"
python3 - "$audit.lean" "$FIXEDRANK_OUT/axioms.txt" <<'PY'
import re,sys,pathlib
source,log=[pathlib.Path(x).read_text() for x in sys.argv[1:]]
checks=re.findall(r'^#print axioms (\S+)',source,flags=re.M)
if not checks: raise SystemExit("No audit entries")
for thm in checks:
    m=re.search(re.escape("'"+thm+"'")+r" depends on axioms:\s*\[([^\]]*)\]",log)
    if not m:
        if "'"+thm+"' does not depend on any axioms" in log: continue
        raise SystemExit("Missing audit result for "+thm)
    extra=set(x.strip() for x in m[1].split(','))-{'propext','Quot.sound','Classical.choice'}
    if extra: raise SystemExit("Unexpected axioms in "+thm+": "+str(extra))
print("Passed",len(checks),"axiom checks")
PY
