import TiltIntegral.Envelope
import TiltIntegral.Lower
import TiltIntegral.Product
import TiltIntegral.Scale
import TiltIntegral.Error
import TiltIntegral.Quadratic
import TiltIntegral.Regular
import TiltIntegral.Source
import Lean.Util.CollectAxioms
#check FixedRank.TiltIntegral.integrate
#print axioms FixedRank.TiltIntegral.integrate
#check FixedRank.TiltIntegral.scaled_remainder
#print axioms FixedRank.TiltIntegral.scaled_remainder
#check FixedRank.TiltIntegral.difference_le
#print axioms FixedRank.TiltIntegral.difference_le
#check FixedRank.TiltIntegral.integrated_error
#print axioms FixedRank.TiltIntegral.integrated_error
#check FixedRank.TiltIntegral.product_bound
#print axioms FixedRank.TiltIntegral.product_bound
#check FixedRank.TiltIntegral.product_error
#print axioms FixedRank.TiltIntegral.product_error
#check FixedRank.TiltIntegral.power_transfer
#print axioms FixedRank.TiltIntegral.power_transfer
#check FixedRank.TiltIntegral.uniform_regular
#print axioms FixedRank.TiltIntegral.uniform_regular
#check FixedRank.TiltIntegral.source_le
#print axioms FixedRank.TiltIntegral.source_le
#check FixedRank.TiltIntegral.integrated_source
#print axioms FixedRank.TiltIntegral.integrated_source
#check FixedRank.TiltIntegral.quadratic_continuous
#print axioms FixedRank.TiltIntegral.quadratic_continuous
#check FixedRank.TiltIntegral.quadratic_le
#print axioms FixedRank.TiltIntegral.quadratic_le
#check FixedRank.TiltIntegral.wave_coord_pow
#print axioms FixedRank.TiltIntegral.wave_coord_pow
#check FixedRank.TiltIntegral.lower
#print axioms FixedRank.TiltIntegral.lower

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TiltIntegral).isPrefixOf mod.module then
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
  logInfo m!"TiltIntegral audit passed for {total} theorem declarations in {count} modules"
