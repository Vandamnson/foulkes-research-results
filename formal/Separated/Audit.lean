import Separated.Weyl
import Separated.Framework
import Separated.Bounds
import Separated.Preparation
import Separated.Comparison
import Separated.Schur
import Lean.Util.CollectAxioms
#check FixedRank.Separated.perturb_bounds
#print axioms FixedRank.Separated.perturb_bounds
#check FixedRank.Separated.controlled
#print axioms FixedRank.Separated.controlled
#check FixedRank.Separated.rows_gap
#print axioms FixedRank.Separated.rows_gap
#check FixedRank.Separated.scale_transfer
#print axioms FixedRank.Separated.scale_transfer
#check FixedRank.Separated.gap_transfer
#print axioms FixedRank.Separated.gap_transfer
#check FixedRank.Separated.compare_values
#print axioms FixedRank.Separated.compare_values
#check FixedRank.Separated.gaussian_mass
#print axioms FixedRank.Separated.gaussian_mass
#check FixedRank.Separated.gaussian_control
#print axioms FixedRank.Separated.gaussian_control
#check FixedRank.Separated.source_upper
#print axioms FixedRank.Separated.source_upper
#check FixedRank.Separated.target_lower
#print axioms FixedRank.Separated.target_lower
#check FixedRank.Separated.prepare
#print axioms FixedRank.Separated.prepare
#check FixedRank.Separated.strict_transfer
#print axioms FixedRank.Separated.strict_transfer
#check FixedRank.Separated.separated
#print axioms FixedRank.Separated.separated
#check FixedRank.Separated.schur_separated
#print axioms FixedRank.Separated.schur_separated
#check FixedRank.Separated.restrict_to_remaining
#print axioms FixedRank.Separated.restrict_to_remaining
#check FixedRank.Separated.schur_iff_no_remaining_escape
#print axioms FixedRank.Separated.schur_iff_no_remaining_escape

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Separated).isPrefixOf mod.module then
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
  logInfo m!"Separated audit passed for {total} theorem declarations in {count} modules"
