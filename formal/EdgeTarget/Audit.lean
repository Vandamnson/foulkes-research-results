import EdgeTarget.Data
import EdgeTarget.Threshold
import EdgeTarget.Grouped
import EdgeTarget.Ordinary
import EdgeTarget.Dense
import Lean.Util.CollectAxioms
#check FixedRank.EdgeTarget.threshold
#print axioms FixedRank.EdgeTarget.threshold
#check FixedRank.EdgeTarget.grouped_scalar
#print axioms FixedRank.EdgeTarget.grouped_scalar
#check FixedRank.EdgeTarget.ordinary_scalar
#print axioms FixedRank.EdgeTarget.ordinary_scalar
#check FixedRank.EdgeTarget.data
#print axioms FixedRank.EdgeTarget.data
#check FixedRank.EdgeTarget.grouped
#print axioms FixedRank.EdgeTarget.grouped
#check FixedRank.EdgeTarget.ordinary
#print axioms FixedRank.EdgeTarget.ordinary
#check FixedRank.EdgeTarget.dense
#print axioms FixedRank.EdgeTarget.dense
#check FixedRank.EdgeTarget.schur_dense
#print axioms FixedRank.EdgeTarget.schur_dense

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeTarget).isPrefixOf mod.module then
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
  logInfo m!"EdgeTarget audit passed for {total} theorem declarations in {count} modules"
