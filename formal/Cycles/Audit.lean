import Cycles.Envelope
import Cycles.Oscillation
import Cycles.Marks
import Cycles.Mean
import Cycles.Size
import Cycles.Step
import Cycles.Decay
import Cycles.Approximation
import Cycles.Independent
import Lean.Util.CollectAxioms
#check FixedRank.Cycles.marked_succ
#print axioms FixedRank.Cycles.marked_succ
#check FixedRank.Cycles.volume_succ
#print axioms FixedRank.Cycles.volume_succ
#check FixedRank.Cycles.character_step
#print axioms FixedRank.Cycles.character_step
#check FixedRank.Cycles.err_step
#print axioms FixedRank.Cycles.err_step
#check FixedRank.Cycles.joint_bound
#print axioms FixedRank.Cycles.joint_bound
#check FixedRank.Cycles.error_bound
#print axioms FixedRank.Cycles.error_bound
#check FixedRank.Cycles.iid_bound
#print axioms FixedRank.Cycles.iid_bound
#check FixedRank.Cycles.ordinary_iid
#print axioms FixedRank.Cycles.ordinary_iid

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Cycles).isPrefixOf mod.module then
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
  unless count == 9 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Cycles audit passed for {total} theorem declarations in {count} modules"
