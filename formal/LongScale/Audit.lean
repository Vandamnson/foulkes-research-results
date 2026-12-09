import LongScale.Source
import LongScale.Gap
import LongScale.Lower
import LongScale.Target
import LongScale.Dense
import LongScale.Escape
import Lean.Util.CollectAxioms
#check FixedRank.LongScale.slope
#print axioms FixedRank.LongScale.slope
#check FixedRank.LongScale.narrow
#print axioms FixedRank.LongScale.narrow
#check FixedRank.LongScale.finite_sum
#print axioms FixedRank.LongScale.finite_sum
#check FixedRank.LongScale.total_cost
#print axioms FixedRank.LongScale.total_cost
#check FixedRank.LongScale.powers
#print axioms FixedRank.LongScale.powers
#check FixedRank.LongScale.factors
#print axioms FixedRank.LongScale.factors
#check FixedRank.LongScale.loss
#print axioms FixedRank.LongScale.loss
#check FixedRank.LongScale.target
#print axioms FixedRank.LongScale.target
#check FixedRank.LongScale.dense
#print axioms FixedRank.LongScale.dense
#check FixedRank.LongScale.schur_dense
#print axioms FixedRank.LongScale.schur_dense
#check FixedRank.LongScale.bulk_escape
#print axioms FixedRank.LongScale.bulk_escape

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`LongScale).isPrefixOf mod.module then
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
  unless count == 6 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"LongScale audit passed for {total} theorem declarations in {count} modules"
