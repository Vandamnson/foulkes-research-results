import Quadratic.Proof
import Library.PartitionSeries
import Lean.Util.CollectAxioms

#print axioms FixedRank.noOnes_product
#print axioms FixedRank.Radial.Words.liftGrid
#print axioms FixedRank.Radial.Words.shuffle_kernel
#print axioms FixedRank.Radial.Words.quadratic_compare
#print axioms FixedRank.Sample.lower_degree
#print axioms FixedRank.schur_iff_no_remaining_escape
#print axioms FixedRank.schur_of_remaining_estimates
#check FixedRank.Radial.Words.quadratic_compare
#check FixedRank.Sample.lower_degree
#print FixedRank.Sample.Frontier
#print FixedRank.Sample.Remaining
#check FixedRank.schur_iff_no_remaining_escape
#check FixedRank.schur_of_remaining_estimates

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Quadratic).isPrefixOf mod.module || mod.module == `Library.PartitionSeries then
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
  logInfo m!"Extension audit passed for {total} theorem declarations in {count} modules"
