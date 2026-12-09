import Moments.Transfer
import Moments.Symmetry
import Moments.Taylor
import Moments.Covariance
import Moments.Quadratic
import Moments.Center
import Moments.OneStep
import Lean.Util.CollectAxioms
#check FixedRank.Moments.power_square_sum
#print axioms FixedRank.Moments.power_square_sum
#check FixedRank.Moments.second_formula
#print axioms FixedRank.Moments.second_formula
#check FixedRank.Moments.evaluation_second
#print axioms FixedRank.Moments.evaluation_second
#check FixedRank.Moments.single_center
#print axioms FixedRank.Moments.single_center
#check FixedRank.Moments.wave_taylor
#print axioms FixedRank.Moments.wave_taylor
#check FixedRank.Moments.single_gaussian
#print axioms FixedRank.Moments.single_gaussian

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Moments).isPrefixOf mod.module then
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
  logInfo m!"Moments audit passed for {total} theorem declarations in {count} modules"
