import Saddle.Alphabet
import Saddle.Minimum
import Saddle.Differential
import Saddle.Triangle
import Saddle.Unique
import Saddle.Existence
import Saddle.Order
import Saddle.Radii
import Saddle.Counterfamily
import Saddle.Ordinary
import Saddle.Variance
import Saddle.MonomialCalibration
import Lean.Util.CollectAxioms
#check FixedRank.Saddle.exists_local_min
#print axioms FixedRank.Saddle.exists_local_min
#check FixedRank.Saddle.mean_equations
#print axioms FixedRank.Saddle.mean_equations
#check FixedRank.Saddle.exists_calibration
#print axioms FixedRank.Saddle.exists_calibration
#check FixedRank.Saddle.eq_of_response_eq
#print axioms FixedRank.Saddle.eq_of_response_eq
#check FixedRank.Saddle.le_of_response_lt
#print axioms FixedRank.Saddle.le_of_response_lt
#check FixedRank.Saddle.triangle_sum
#print axioms FixedRank.Saddle.triangle_sum
#check FixedRank.Saddle.exists_bulk_saddle
#print axioms FixedRank.Saddle.exists_bulk_saddle
#check FixedRank.Saddle.exists_repaired
#print axioms FixedRank.Saddle.exists_repaired
#check FixedRank.Saddle.violations_realized
#print axioms FixedRank.Saddle.violations_realized
#check FixedRank.Saddle.exists_ordinary
#print axioms FixedRank.Saddle.exists_ordinary
#check FixedRank.Saddle.ordinary_unique
#print axioms FixedRank.Saddle.ordinary_unique
#check FixedRank.Saddle.radii_occupation
#print axioms FixedRank.Saddle.radii_occupation
#check FixedRank.Saddle.exists_positive_radii
#print axioms FixedRank.Saddle.exists_positive_radii

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Saddle).isPrefixOf mod.module then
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
  unless count == 12 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Saddle audit passed for {total} theorem declarations in {count} modules"
