import Support.Evaluate
import Support.Realize
import Support.Bracket
import Support.Operations
import Lean.Util.CollectAxioms
#check FixedRank.Radial.Words.rowEval_sym
#print axioms FixedRank.Radial.Words.rowEval_sym
#check FixedRank.Radial.Words.positive_of_raw
#print axioms FixedRank.Radial.Words.positive_of_raw
#check FixedRank.Radial.Words.positive_of_orbit
#print axioms FixedRank.Radial.Words.positive_of_orbit
#check FixedRank.Radial.Words.match_sites
#print axioms FixedRank.Radial.Words.match_sites
#check FixedRank.Radial.Words.contract_relabel
#print axioms FixedRank.Radial.Words.contract_relabel
#check FixedRank.Radial.Words.Realized.positive
#print axioms FixedRank.Radial.Words.Realized.positive
#check FixedRank.Radial.Words.Realized.linear
#print axioms FixedRank.Radial.Words.Realized.linear
#check FixedRank.Radial.Words.Realized.mul
#print axioms FixedRank.Radial.Words.Realized.mul
#check FixedRank.Radial.Words.realized_product
#print axioms FixedRank.Radial.Words.realized_product
#check FixedRank.Radial.Words.wedge_high
#print axioms FixedRank.Radial.Words.wedge_high
#check FixedRank.Radial.Words.realized_bracket
#print axioms FixedRank.Radial.Words.realized_bracket

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Support).isPrefixOf mod.module then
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
  logInfo m!"Support audit passed for {total} theorem declarations in {count} modules"
