import Blocks.Classes
import Blocks.Alternants
import Blocks.Model
import Blocks.Modes
import Lean.Util.CollectAxioms
#check FixedRank.Blocks.index_offset
#print axioms FixedRank.Blocks.index_offset
#check FixedRank.Blocks.prod_classes
#print axioms FixedRank.Blocks.prod_classes
#check FixedRank.Blocks.prod_pairs
#print axioms FixedRank.Blocks.prod_pairs
#check FixedRank.Blocks.masked_det
#print axioms FixedRank.Blocks.masked_det
#check FixedRank.Blocks.masked_sum
#print axioms FixedRank.Blocks.masked_sum
#check FixedRank.Blocks.shift_factor
#print axioms FixedRank.Blocks.shift_factor
#check FixedRank.Blocks.correction_bound
#print axioms FixedRank.Blocks.correction_bound
#check FixedRank.Blocks.double_bound
#print axioms FixedRank.Blocks.double_bound
#check FixedRank.Blocks.weylFactor_split
#print axioms FixedRank.Blocks.weylFactor_split
#check FixedRank.Blocks.crossBase_pos
#print axioms FixedRank.Blocks.crossBase_pos
#check FixedRank.Blocks.internal_sum
#print axioms FixedRank.Blocks.internal_sum
#check FixedRank.Blocks.wall_expansion
#print axioms FixedRank.Blocks.wall_expansion
#check FixedRank.Blocks.count_le
#print axioms FixedRank.Blocks.count_le
#check FixedRank.Blocks.gapProduct_ge_one
#print axioms FixedRank.Blocks.gapProduct_ge_one
#check FixedRank.Blocks.angular_radius
#print axioms FixedRank.Blocks.angular_radius
#check FixedRank.Blocks.balanced_centered
#print axioms FixedRank.Blocks.balanced_centered
#check FixedRank.Blocks.gaussian_det
#print axioms FixedRank.Blocks.gaussian_det
#check FixedRank.Blocks.centered_weight
#print axioms FixedRank.Blocks.centered_weight
#check FixedRank.Blocks.signed_gaussian
#print axioms FixedRank.Blocks.signed_gaussian
#check FixedRank.Blocks.model_phase
#print axioms FixedRank.Blocks.model_phase
#check FixedRank.Blocks.model_shift
#print axioms FixedRank.Blocks.model_shift

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Blocks).isPrefixOf mod.module then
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
  unless count == 4 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Blocks audit passed for {total} theorem declarations in {count} modules"
