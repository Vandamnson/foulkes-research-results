import Weighted.Angular
import Weighted.Cauchy
import Weighted.Polynomial
import Weighted.Scale
import Weighted.Integral
import Weighted.Clipped
import Weighted.Power
import Weighted.Replacement
import Lean.Util.CollectAxioms
#check FixedRank.Weighted.average_cauchy
#print axioms FixedRank.Weighted.average_cauchy
#check FixedRank.Weighted.angular_radius
#print axioms FixedRank.Weighted.angular_radius
#check FixedRank.Weighted.scaled_loss
#print axioms FixedRank.Weighted.scaled_loss
#check FixedRank.Weighted.integrate_envelope
#print axioms FixedRank.Weighted.integrate_envelope
#check FixedRank.Weighted.scaled_envelope
#print axioms FixedRank.Weighted.scaled_envelope
#check FixedRank.Weighted.integrate_power
#print axioms FixedRank.Weighted.integrate_power
#check FixedRank.Weighted.weighted_power
#print axioms FixedRank.Weighted.weighted_power
#check FixedRank.Weighted.replacement
#print axioms FixedRank.Weighted.replacement

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Weighted).isPrefixOf mod.module then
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
  logInfo m!"Weighted audit passed for {total} theorem declarations in {count} modules"
