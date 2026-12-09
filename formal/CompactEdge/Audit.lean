import CompactEdge.Lower
import CompactEdge.Triangle
import CompactEdge.Slopes
import CompactEdge.Peak
import CompactEdge.Transverse
import CompactEdge.Ties
import CompactEdge.Means
import CompactEdge.Uniform
import CompactEdge.Calibrated
import Lean.Util.CollectAxioms
#check FixedRank.CompactEdge.tri_swap
#print axioms FixedRank.CompactEdge.tri_swap
#check FixedRank.CompactEdge.tri_sum
#print axioms FixedRank.CompactEdge.tri_sum
#check FixedRank.CompactEdge.ordered
#print axioms FixedRank.CompactEdge.ordered
#check FixedRank.CompactEdge.calibrated
#print axioms FixedRank.CompactEdge.calibrated
#check FixedRank.CompactEdge.low_lines
#print axioms FixedRank.CompactEdge.low_lines
#check FixedRank.CompactEdge.line_bounds
#print axioms FixedRank.CompactEdge.line_bounds
#check FixedRank.CompactEdge.base_lower
#print axioms FixedRank.CompactEdge.base_lower
#check FixedRank.CompactEdge.line_moment
#print axioms FixedRank.CompactEdge.line_moment
#check FixedRank.CompactEdge.power_lower_of_pos
#print axioms FixedRank.CompactEdge.power_lower_of_pos
#check FixedRank.CompactEdge.peak_bound
#print axioms FixedRank.CompactEdge.peak_bound
#check FixedRank.CompactEdge.transverse
#print axioms FixedRank.CompactEdge.transverse
#check FixedRank.CompactEdge.first_moment
#print axioms FixedRank.CompactEdge.first_moment
#check FixedRank.CompactEdge.last_moment
#print axioms FixedRank.CompactEdge.last_moment
#check FixedRank.CompactEdge.padded_count
#print axioms FixedRank.CompactEdge.padded_count
#check FixedRank.CompactEdge.uniform
#print axioms FixedRank.CompactEdge.uniform
#check FixedRank.CompactEdge.comparison_data
#print axioms FixedRank.CompactEdge.comparison_data

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`CompactEdge).isPrefixOf mod.module then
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
  unless count == 9 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"CompactEdge audit passed for {total} theorem declarations in {count} modules"
