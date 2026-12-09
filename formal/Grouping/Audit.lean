import Grouping.Partition
import Grouping.Uniform
import Grouping.Schur
import Lean.Util.CollectAxioms
#check FixedRank.Grouping.shell
#print axioms FixedRank.Grouping.shell
#check FixedRank.Grouping.means
#print axioms FixedRank.Grouping.means
#check FixedRank.Grouping.rows_gap
#print axioms FixedRank.Grouping.rows_gap
#check FixedRank.Grouping.prepare
#print axioms FixedRank.Grouping.prepare
#check FixedRank.Grouping.transfer
#print axioms FixedRank.Grouping.transfer
#check FixedRank.Grouping.gap_transfer
#print axioms FixedRank.Grouping.gap_transfer
#check FixedRank.Grouping.calibrated_comparison
#print axioms FixedRank.Grouping.calibrated_comparison
#check FixedRank.Grouping.interior
#print axioms FixedRank.Grouping.interior
#check FixedRank.Grouping.schur_interior
#print axioms FixedRank.Grouping.schur_interior
#check FixedRank.Grouping.cases_of_failure
#print axioms FixedRank.Grouping.cases_of_failure
#check FixedRank.Grouping.schur_iff_no_boundary_failure
#print axioms FixedRank.Grouping.schur_iff_no_boundary_failure

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Grouping).isPrefixOf mod.module then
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
  logInfo m!"Grouping audit passed for {total} theorem declarations in {count} modules"
