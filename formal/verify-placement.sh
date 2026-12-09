#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${FIXEDRANK_OUT:?Use the checked output directory after verify-errors.sh}"
export FIXEDRANK_OUT
test -f "$FIXEDRANK_OUT/Errors/Gap.olean"
mkdir -p "$FIXEDRANK_OUT/Placement"
for f in Placement/Absorb Placement/Transverse Placement/StripLists Placement/Decompose Placement/Erase Placement/Functional Placement/Marked Placement/Base Placement/Tags Placement/Budget Placement/Collapse Placement/Fiber Placement/Group Placement/Saving Placement/Regroup Placement/Classes Placement/PacketBound Placement/Test Placement/PacketSaving Placement/PacketTotal Placement/Estimate Placement/Best Placement/Comparison; do
  echo "Checking $f"
  ./lean-local -j1 -DwarningAsError=true -o "$FIXEDRANK_OUT/$f.olean" "$f.lean"
done
./lean-local -j1 -DwarningAsError=true Placement/Audit.lean
