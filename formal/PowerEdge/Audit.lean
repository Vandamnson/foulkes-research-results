import PowerEdge.Bounds
import PowerEdge.Target
import PowerEdge.Dense
import PowerEdge.Escape
import Lean.Util.CollectAxioms
#check FixedRank.PowerEdge.radius
#print axioms FixedRank.PowerEdge.radius
#check FixedRank.PowerEdge.cost
#print axioms FixedRank.PowerEdge.cost
#check FixedRank.PowerEdge.scalar
#print axioms FixedRank.PowerEdge.scalar
#check FixedRank.PowerEdge.source
#print axioms FixedRank.PowerEdge.source
#check FixedRank.PowerEdge.balanced_parts
#print axioms FixedRank.PowerEdge.balanced_parts
#check FixedRank.PowerEdge.sorted
#print axioms FixedRank.PowerEdge.sorted
#check FixedRank.PowerEdge.transfer
#print axioms FixedRank.PowerEdge.transfer
#check FixedRank.PowerEdge.loss
#print axioms FixedRank.PowerEdge.loss
#check FixedRank.PowerEdge.grouped
#print axioms FixedRank.PowerEdge.grouped
#check FixedRank.PowerEdge.recover
#print axioms FixedRank.PowerEdge.recover
#check FixedRank.PowerEdge.last_cost
#print axioms FixedRank.PowerEdge.last_cost
#check FixedRank.PowerEdge.balanced
#print axioms FixedRank.PowerEdge.balanced
#check FixedRank.PowerEdge.cut
#print axioms FixedRank.PowerEdge.cut
#check FixedRank.PowerEdge.crossover
#print axioms FixedRank.PowerEdge.crossover
#check FixedRank.PowerEdge.dense
#print axioms FixedRank.PowerEdge.dense
#check FixedRank.PowerEdge.schur_dense
#print axioms FixedRank.PowerEdge.schur_dense
#check FixedRank.PowerEdge.cap
#print axioms FixedRank.PowerEdge.cap
#check FixedRank.PowerEdge.high
#print axioms FixedRank.PowerEdge.high
#check FixedRank.PowerEdge.bulk_escape
#print axioms FixedRank.PowerEdge.bulk_escape

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`PowerEdge).isPrefixOf mod.module then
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
  logInfo m!"PowerEdge audit passed for {total} theorem declarations in {count} modules"
