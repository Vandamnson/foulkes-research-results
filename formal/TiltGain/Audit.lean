import TiltGain.Marks
import TiltGain.Gain
import TiltGain.Interior
import Lean.Util.CollectAxioms
#check FixedRank.TiltGain.marked_sum
#print axioms FixedRank.TiltGain.marked_sum
#check FixedRank.TiltGain.marked_succ
#print axioms FixedRank.TiltGain.marked_succ
#check FixedRank.TiltGain.char_lower
#print axioms FixedRank.TiltGain.char_lower
#check FixedRank.TiltGain.compare_power
#print axioms FixedRank.TiltGain.compare_power
#check FixedRank.TiltGain.basis_power
#print axioms FixedRank.TiltGain.basis_power
#check FixedRank.TiltGain.power_step
#print axioms FixedRank.TiltGain.power_step
#check FixedRank.TiltGain.gain
#print axioms FixedRank.TiltGain.gain
#check FixedRank.TiltGain.interior_gain
#print axioms FixedRank.TiltGain.interior_gain

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TiltGain).isPrefixOf mod.module then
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
  unless count == 3 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"TiltGain audit passed for {total} theorem declarations in {count} modules"
