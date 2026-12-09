import Window.Bounds
import Window.Real
import Window.Logarithmic
import Window.Exclusion
import Window.Schur
import Lean.Util.CollectAxioms
#check FixedRank.Window.normalized_product
#print axioms FixedRank.Window.normalized_product
#check FixedRank.Window.variance_order
#print axioms FixedRank.Window.variance_order
#check FixedRank.Window.tail_decay
#print axioms FixedRank.Window.tail_decay
#check FixedRank.Window.scaled_integral
#print axioms FixedRank.Window.scaled_integral
#check FixedRank.Window.approximation
#print axioms FixedRank.Window.approximation
#check FixedRank.Window.prediction_bounds
#print axioms FixedRank.Window.prediction_bounds
#check FixedRank.Window.decide_window
#print axioms FixedRank.Window.decide_window
#check FixedRank.Window.density_comparison
#print axioms FixedRank.Window.density_comparison
#check FixedRank.Window.logarithmic_window
#print axioms FixedRank.Window.logarithmic_window
#check FixedRank.schur_logarithmic_window
#print axioms FixedRank.schur_logarithmic_window
#check FixedRank.restrict_to_outside
#print axioms FixedRank.restrict_to_outside
#check FixedRank.schur_iff_no_outside_escape
#print axioms FixedRank.schur_iff_no_outside_escape

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Window).isPrefixOf mod.module then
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
  logInfo m!"Window audit passed for {total} theorem declarations in {count} modules"
