import Transition.Reduction
import Lean.Util.CollectAxioms
#check FixedRank.Transition.residual
#check FixedRank.Transition.thin_failure
#check FixedRank.Transition.restrict_remaining
#check FixedRank.Transition.no_escape_of_remaining
#print axioms FixedRank.Transition.residual
#print axioms FixedRank.Transition.thin_failure
#print axioms FixedRank.Transition.restrict_remaining
#print axioms FixedRank.Transition.no_escape_of_remaining
open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Transition).isPrefixOf mod.module then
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
  unless count == 2 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Transition audit passed for {total} theorem declarations in {count} modules"
