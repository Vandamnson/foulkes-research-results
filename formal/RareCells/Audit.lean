import RareCells.Deletion
import RareCells.Labels
import RareCells.Reweight
import RareCells.Composite
import RareCells.Restore
import RareCells.Witness
import RareCells.Moments
import RareCells.SingleMass
import RareCells.Geometry
import RareCells.Marginal
import RareCells.RateApprox
import RareCells.Calibrated
import RareCells.LongLine
import RareCells.TrueMarginal
import Lean.Util.CollectAxioms
#check FixedRank.RareCells.composite_coordinate
#print axioms FixedRank.RareCells.composite_coordinate
#check FixedRank.RareCells.composite_mass_le
#print axioms FixedRank.RareCells.composite_mass_le
#check FixedRank.RareCells.rateDiscrepancy_units
#print axioms FixedRank.RareCells.rateDiscrepancy_units
#check FixedRank.RareCells.positive_calibrated_marginal
#print axioms FixedRank.RareCells.positive_calibrated_marginal
#check FixedRank.RareCells.monomial_marginal_long
#print axioms FixedRank.RareCells.monomial_marginal_long
#check FixedRank.RareCells.single_mass
#print axioms FixedRank.RareCells.single_mass
#check FixedRank.RareCells.radius_approx
#print axioms FixedRank.RareCells.radius_approx
#check FixedRank.RareCells.true_marginal_long
#print axioms FixedRank.RareCells.true_marginal_long

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`RareCells).isPrefixOf mod.module then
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
  unless count == 14 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"RareCells audit passed for {total} theorem declarations in {count} modules"
