import Walls.Gap
import Walls.Chord
import Walls.Difference
import Walls.Select
import Walls.Expand
import Walls.Bound
import Walls.Phase
import Walls.Estimate
import Lean.Util.CollectAxioms
#check FixedRank.Walls.det_row_sums
#print axioms FixedRank.Walls.det_row_sums
#check FixedRank.Walls.alternant_expand
#print axioms FixedRank.Walls.alternant_expand
#check FixedRank.Walls.gaps_split
#print axioms FixedRank.Walls.gaps_split
#check FixedRank.Walls.alternant_le
#print axioms FixedRank.Walls.alternant_le
#check FixedRank.Walls.norm_shift_sum
#print axioms FixedRank.Walls.norm_shift_sum
#check FixedRank.Walls.gaps_wallIndex
#print axioms FixedRank.Walls.gaps_wallIndex
#check FixedRank.Walls.correction_le
#print axioms FixedRank.Walls.correction_le
#check FixedRank.Walls.double_wall_le
#print axioms FixedRank.Walls.double_wall_le

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Walls).isPrefixOf mod.module then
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
  unless count == 8 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Walls audit passed for {total} theorem declarations in {count} modules"
