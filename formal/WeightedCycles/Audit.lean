import WeightedCycles.Mean
import WeightedCycles.Step
import WeightedCycles.Induction
import WeightedCycles.Envelope
import WeightedCycles.Ordinary
import Lean.Util.CollectAxioms
#check FixedRank.WeightedCycles.err_le
#print axioms FixedRank.WeightedCycles.err_le
#check FixedRank.WeightedCycles.total_le
#print axioms FixedRank.WeightedCycles.total_le
#check FixedRank.WeightedCycles.joint
#print axioms FixedRank.WeightedCycles.joint
#check FixedRank.WeightedCycles.deficit
#print axioms FixedRank.WeightedCycles.deficit
#check FixedRank.WeightedCycles.iid
#print axioms FixedRank.WeightedCycles.iid
#check FixedRank.WeightedCycles.ordinary_iid
#print axioms FixedRank.WeightedCycles.ordinary_iid

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`WeightedCycles).isPrefixOf mod.module then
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
  logInfo m!"WeightedCycles audit passed for {total} theorem declarations in {count} modules"
