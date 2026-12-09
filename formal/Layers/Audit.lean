import Series.Threshold
import Series.Expansion
import Series.Reciprocal
import Series.Fibers
import Series.PieriRule
import Series.RelabelPair
import Layers.Core
import Series.TailKernel
import Series.Convolution
import Series.Select
import Series.Slice
import Series.Inverse
import Series.Products
import Series.Refine
import Series.PairWeight
import Series.Branch
import Layers.Uncharge
import Layers.Gate
import Series.ProdChar
import Layers.Tagged
import Series.Adjoin
import Series.SplitBlock
import Series.PairMap
import Series.Weight
import Series.Stable
import Layers.Formula
import Series.LinearSlots
import Layers.PairTags
import Layers.Clipped
import Layers.OversizeSplit
import Series.PairCoefficient
import Layers.Interior
import Layers.Oversize
import Layers.Exceptional
import Layers.TwoTerms
import Layers.PairGate
import Layers.ChargeSum
import Layers.Gap
import Layers.Positive
import Layers.Restriction
import Layers.Schur
import Lean.Util.CollectAxioms

#check FixedRank.schur_tail_third
#print axioms FixedRank.schur_tail_third
#check FixedRank.Sample.deep_of_bad
#print axioms FixedRank.Sample.deep_of_bad
#check FixedRank.Sample.deep_thin
#print axioms FixedRank.Sample.deep_thin
#check FixedRank.Layers.interior_compare
#print axioms FixedRank.Layers.interior_compare
#check FixedRank.Layers.interior_gap
#print axioms FixedRank.Layers.interior_gap
#check FixedRank.Series.long_strip
#print axioms FixedRank.Series.long_strip
#check FixedRank.Series.pair_coefficient
#print axioms FixedRank.Series.pair_coefficient
#check FixedRank.Series.coeff_eq_reciprocal_sum
#print axioms FixedRank.Series.coeff_eq_reciprocal_sum
#check FixedRank.Radial.Words.split_block
#print axioms FixedRank.Radial.Words.split_block

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Series).isPrefixOf mod.module || (`Layers).isPrefixOf mod.module then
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
  unless count == 41 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Series and layers audit passed for {total} theorem declarations in {count} modules"
