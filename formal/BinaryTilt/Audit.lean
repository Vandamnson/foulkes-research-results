import BinaryTilt.Budget
import BinaryTilt.Peak
import BinaryTilt.Moments
import BinaryTilt.Separation
import BinaryTilt.Series
import BinaryTilt.Padding
import BinaryTilt.Gap
import BinaryTilt.Comparison
import BinaryTilt.Product
import BinaryTilt.Uniform
import Lean.Util.CollectAxioms
#check FixedRank.BinaryTilt.ratio_bounds
#print axioms FixedRank.BinaryTilt.ratio_bounds
#check FixedRank.BinaryTilt.step
#print axioms FixedRank.BinaryTilt.step
#check FixedRank.BinaryTilt.cross
#print axioms FixedRank.BinaryTilt.cross
#check FixedRank.BinaryTilt.peak
#print axioms FixedRank.BinaryTilt.peak
#check FixedRank.BinaryTilt.coefficient
#print axioms FixedRank.BinaryTilt.coefficient
#check FixedRank.BinaryTilt.convolution
#print axioms FixedRank.BinaryTilt.convolution
#check FixedRank.BinaryTilt.series
#print axioms FixedRank.BinaryTilt.series
#check FixedRank.BinaryTilt.line_comparison
#print axioms FixedRank.BinaryTilt.line_comparison
#check FixedRank.BinaryTilt.moment_cross
#print axioms FixedRank.BinaryTilt.moment_cross
#check FixedRank.BinaryTilt.moment
#print axioms FixedRank.BinaryTilt.moment
#check FixedRank.BinaryTilt.cost_series
#print axioms FixedRank.BinaryTilt.cost_series
#check FixedRank.BinaryTilt.truncate
#print axioms FixedRank.BinaryTilt.truncate
#check FixedRank.BinaryTilt.budget
#print axioms FixedRank.BinaryTilt.budget
#check FixedRank.BinaryTilt.cost_mono
#print axioms FixedRank.BinaryTilt.cost_mono
#check FixedRank.BinaryTilt.padding
#print axioms FixedRank.BinaryTilt.padding
#check FixedRank.BinaryTilt.discount
#print axioms FixedRank.BinaryTilt.discount
#check FixedRank.BinaryTilt.exp_cost
#print axioms FixedRank.BinaryTilt.exp_cost
#check FixedRank.BinaryTilt.tail_comparison
#print axioms FixedRank.BinaryTilt.tail_comparison
#check FixedRank.BinaryTilt.product_comparison
#print axioms FixedRank.BinaryTilt.product_comparison
#check FixedRank.BinaryTilt.br_floor
#print axioms FixedRank.BinaryTilt.br_floor
#check FixedRank.BinaryTilt.separation
#print axioms FixedRank.BinaryTilt.separation
#check FixedRank.BinaryTilt.saving_lower
#print axioms FixedRank.BinaryTilt.saving_lower
#check FixedRank.BinaryTilt.uniform
#print axioms FixedRank.BinaryTilt.uniform

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BinaryTilt).isPrefixOf mod.module then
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
  unless count == 10 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"BinaryTilt audit passed for {total} theorem declarations in {count} modules"
