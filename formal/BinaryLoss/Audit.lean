import BinaryLoss.Cost
import BinaryLoss.Data
import BinaryLoss.Uniform
import Lean.Util.CollectAxioms
#check FixedRank.BinaryLoss.polynomial
#print axioms FixedRank.BinaryLoss.polynomial
#check FixedRank.BinaryLoss.raise
#print axioms FixedRank.BinaryLoss.raise
#check FixedRank.BinaryLoss.bound
#print axioms FixedRank.BinaryLoss.bound
#check FixedRank.BinaryLoss.parameters
#print axioms FixedRank.BinaryLoss.parameters
#check FixedRank.BinaryLoss.slack
#print axioms FixedRank.BinaryLoss.slack
#check FixedRank.BinaryLoss.controlled
#print axioms FixedRank.BinaryLoss.controlled
#check FixedRank.BinaryLoss.uniform
#print axioms FixedRank.BinaryLoss.uniform

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BinaryLoss).isPrefixOf mod.module then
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
  logInfo m!"BinaryLoss audit passed for {total} theorem declarations in {count} modules"
