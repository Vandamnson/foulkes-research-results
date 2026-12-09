import TiltBridge.Prefactor
import TiltBridge.Source
import TiltBridge.Identity
import TiltBridge.Ratio
import TiltBridge.Test
import Lean.Util.CollectAxioms
#check FixedRank.TiltBridge.prefactor_log
#print axioms FixedRank.TiltBridge.prefactor_log
#check FixedRank.TiltBridge.enlarged
#print axioms FixedRank.TiltBridge.enlarged
#check FixedRank.TiltBridge.identity
#print axioms FixedRank.TiltBridge.identity
#check FixedRank.TiltBridge.envelope
#print axioms FixedRank.TiltBridge.envelope
#check FixedRank.TiltBridge.prefactor_bound
#print axioms FixedRank.TiltBridge.prefactor_bound
#check FixedRank.TiltBridge.count_mass_le
#print axioms FixedRank.TiltBridge.count_mass_le
#check FixedRank.TiltBridge.source_le
#print axioms FixedRank.TiltBridge.source_le
#check FixedRank.TiltBridge.criterion
#print axioms FixedRank.TiltBridge.criterion
#check FixedRank.TiltBridge.target_test
#print axioms FixedRank.TiltBridge.target_test

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TiltBridge).isPrefixOf mod.module then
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
  unless count == 5 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"TiltBridge audit passed for {total} theorem declarations in {count} modules"
