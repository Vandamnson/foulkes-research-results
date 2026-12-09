import BinaryGain.Dense
import Lean.Util.CollectAxioms
#check FixedRank.BinaryGain.split_target
#print axioms FixedRank.BinaryGain.split_target
#check FixedRank.BinaryGain.reduce
#print axioms FixedRank.BinaryGain.reduce
#check FixedRank.BinaryGain.moving
#print axioms FixedRank.BinaryGain.moving

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BinaryGain).isPrefixOf mod.module then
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
  unless count == 1 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"BinaryGain audit passed for {total} theorem declarations in {count} modules"
