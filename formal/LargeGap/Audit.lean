import LargeGap.Many
import LargeGap.Split
import LargeGap.Support
import LargeGap.Positive
import LargeGap.Coincidence
import LargeGap.Comparison
import LargeGap.Rectangle
import Lean.Util.CollectAxioms
#check FixedRank.Universal.support_at
#print axioms FixedRank.Universal.support_at
#check FixedRank.Universal.support
#print axioms FixedRank.Universal.support
#check FixedRank.Universal.positive_second
#print axioms FixedRank.Universal.positive_second
#check FixedRank.Universal.schur_occurs
#print axioms FixedRank.Universal.schur_occurs
#check FixedRank.Universal.support_comparison
#print axioms FixedRank.Universal.support_comparison
#check FixedRank.Universal.equal_or_positive
#print axioms FixedRank.Universal.equal_or_positive
#check FixedRank.Universal.same_support
#print axioms FixedRank.Universal.same_support
#check FixedRank.Universal.many
#print axioms FixedRank.Universal.many
#check FixedRank.Universal.many_positive
#print axioms FixedRank.Universal.many_positive
#check FixedRank.Universal.split_shape
#print axioms FixedRank.Universal.split_shape
#check FixedRank.Universal.long_strict
#print axioms FixedRank.Universal.long_strict
#check FixedRank.Universal.long_range
#print axioms FixedRank.Universal.long_range
#check FixedRank.Universal.square_last
#print axioms FixedRank.Universal.square_last
#check FixedRank.Universal.schur_square_last
#print axioms FixedRank.Universal.schur_square_last
#check FixedRank.Universal.schur_iff_no_square_edge
#print axioms FixedRank.Universal.schur_iff_no_square_edge

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`LargeGap).isPrefixOf mod.module then
      count := count + 1
      let mut localCount : Nat := 0
      for c in data.constants do
        if c.isAxiom then throwError "Project axiom {c.name}"
        if c.isTheorem then
          for dep in ← collectAxioms c.name do
            unless #[`propext, `Classical.choice, `Quot.sound].contains dep do
              throwError "Unexpected dependency {dep} in {c.name}"
          total := total + 1
          localCount := localCount + 1
      logInfo m!"Audited {mod.module}, {localCount} theorem declarations"
  unless count == 7 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"LargeGap audit passed for {total} theorem declarations in {count} modules"
