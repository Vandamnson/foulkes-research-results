import TiltGaussian.Taylor
import TiltGaussian.Bounds
import TiltGaussian.Center
import TiltGaussian.Ordinary
import Lean.Util.CollectAxioms
#check FixedRank.TiltGaussian.taylor
#print axioms FixedRank.TiltGaussian.taylor
#check FixedRank.TiltGaussian.energy_lower
#print axioms FixedRank.TiltGaussian.energy_lower
#check FixedRank.TiltGaussian.gaussian_error
#print axioms FixedRank.TiltGaussian.gaussian_error
#check FixedRank.TiltGaussian.centered
#print axioms FixedRank.TiltGaussian.centered
#check FixedRank.TiltGaussian.factor_wave
#print axioms FixedRank.TiltGaussian.factor_wave
#check FixedRank.TiltGaussian.ordinary_gaussian
#print axioms FixedRank.TiltGaussian.ordinary_gaussian

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TiltGaussian).isPrefixOf mod.module then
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
  logInfo m!"TiltGaussian audit passed for {total} theorem declarations in {count} modules"
