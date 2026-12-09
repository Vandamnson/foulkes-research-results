import MovingScale.Count
import MovingScale.Geometric
import MovingScale.Moments
import MovingScale.Small
import MovingScale.Diagonal
import MovingScale.Weight
import MovingScale.Multiplier
import MovingScale.Gap
import MovingScale.Data
import Lean.Util.CollectAxioms
#check FixedRank.MovingScale.br_nonneg
#print axioms FixedRank.MovingScale.br_nonneg
#check FixedRank.MovingScale.br_blocks
#print axioms FixedRank.MovingScale.br_blocks
#check FixedRank.MovingScale.width_floor
#print axioms FixedRank.MovingScale.width_floor
#check FixedRank.MovingScale.weighted_triangle
#print axioms FixedRank.MovingScale.weighted_triangle
#check FixedRank.MovingScale.width_count
#print axioms FixedRank.MovingScale.width_count
#check FixedRank.MovingScale.budget
#print axioms FixedRank.MovingScale.budget
#check FixedRank.MovingScale.small
#print axioms FixedRank.MovingScale.small
#check FixedRank.MovingScale.weight_bounds
#print axioms FixedRank.MovingScale.weight_bounds
#check FixedRank.MovingScale.lower_budget
#print axioms FixedRank.MovingScale.lower_budget
#check FixedRank.MovingScale.swap_moment
#print axioms FixedRank.MovingScale.swap_moment
#check FixedRank.MovingScale.difference
#print axioms FixedRank.MovingScale.difference
#check FixedRank.MovingScale.gap
#print axioms FixedRank.MovingScale.gap
#check FixedRank.MovingScale.deficit
#print axioms FixedRank.MovingScale.deficit
#check FixedRank.MovingScale.neg_log
#print axioms FixedRank.MovingScale.neg_log
#check FixedRank.MovingScale.diagonal_bound
#print axioms FixedRank.MovingScale.diagonal_bound
#check FixedRank.MovingScale.extend_width
#print axioms FixedRank.MovingScale.extend_width
#check FixedRank.MovingScale.multiplier_bound
#print axioms FixedRank.MovingScale.multiplier_bound
#check FixedRank.MovingScale.shrink
#print axioms FixedRank.MovingScale.shrink
#check FixedRank.MovingScale.blocks_four
#print axioms FixedRank.MovingScale.blocks_four
#check FixedRank.MovingScale.term_le
#print axioms FixedRank.MovingScale.term_le
#check FixedRank.MovingScale.cubic_root_bound
#print axioms FixedRank.MovingScale.cubic_root_bound
#check FixedRank.MovingScale.cubic
#print axioms FixedRank.MovingScale.cubic
#check FixedRank.MovingScale.data
#print axioms FixedRank.MovingScale.data

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`MovingScale).isPrefixOf mod.module then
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
  logInfo m!"MovingScale audit passed for {total} theorem declarations in {count} modules"
