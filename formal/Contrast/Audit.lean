import Contrast.Basics
import Contrast.Modes
import Lean.Util.CollectAxioms
#check FixedRank.Contrast.symmetric
#print axioms FixedRank.Contrast.symmetric
#check FixedRank.Contrast.cov_sum
#print axioms FixedRank.Contrast.cov_sum
#check FixedRank.Contrast.lin_deriv
#print axioms FixedRank.Contrast.lin_deriv
#check FixedRank.Contrast.energy_deriv
#print axioms FixedRank.Contrast.energy_deriv
#check FixedRank.Contrast.cov_permute
#print axioms FixedRank.Contrast.cov_permute
#check FixedRank.Contrast.equal_mean
#print axioms FixedRank.Contrast.equal_mean
#check FixedRank.Contrast.swap_invariant
#print axioms FixedRank.Contrast.swap_invariant
#check FixedRank.Contrast.pair_bounds
#print axioms FixedRank.Contrast.pair_bounds
#check FixedRank.Contrast.action
#print axioms FixedRank.Contrast.action
#check FixedRank.Contrast.rates
#print axioms FixedRank.Contrast.rates
#check FixedRank.Contrast.dual_product
#print axioms FixedRank.Contrast.dual_product
#check FixedRank.Contrast.dual_action
#print axioms FixedRank.Contrast.dual_action
#check FixedRank.Contrast.spectrum
#print axioms FixedRank.Contrast.spectrum
#check FixedRank.Contrast.face_bound
#print axioms FixedRank.Contrast.face_bound
#check FixedRank.Contrast.transform
#print axioms FixedRank.Contrast.transform

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Contrast).isPrefixOf mod.module then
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
  unless count == 2 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Contrast audit passed for {total} theorem declarations in {count} modules"
