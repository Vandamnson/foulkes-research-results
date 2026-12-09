import TiltMean.Order
import TiltMean.Minimum
import TiltMean.Differential
import TiltMean.Calibration
import Lean.Util.CollectAxioms
#check FixedRank.TiltMean.radius_lower
#print axioms FixedRank.TiltMean.radius_lower
#check FixedRank.TiltMean.equal_iff
#print axioms FixedRank.TiltMean.equal_iff
#check FixedRank.TiltMean.gap_control
#print axioms FixedRank.TiltMean.gap_control
#check FixedRank.TiltMean.minimum
#print axioms FixedRank.TiltMean.minimum
#check FixedRank.TiltMean.balance
#print axioms FixedRank.TiltMean.balance
#check FixedRank.TiltMean.calibrated
#print axioms FixedRank.TiltMean.calibrated
#check FixedRank.TiltMean.interior
#print axioms FixedRank.TiltMean.interior

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TiltMean).isPrefixOf mod.module then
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
  logInfo m!"TiltMean audit passed for {total} theorem declarations in {count} modules"
