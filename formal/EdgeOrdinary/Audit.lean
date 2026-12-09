import EdgeOrdinary.Scalar
import EdgeOrdinary.Radii
import EdgeOrdinary.Roots
import EdgeOrdinary.Phase
import EdgeOrdinary.Bound
import EdgeOrdinary.Average
import EdgeOrdinary.Mass
import EdgeOrdinary.Comparison
import EdgeOrdinary.Dense
import Lean.Util.CollectAxioms
#check FixedRank.EdgeOrdinary.deficit
#print axioms FixedRank.EdgeOrdinary.deficit
#check FixedRank.EdgeOrdinary.transverse
#print axioms FixedRank.EdgeOrdinary.transverse
#check FixedRank.EdgeOrdinary.gap_scale
#print axioms FixedRank.EdgeOrdinary.gap_scale
#check FixedRank.EdgeOrdinary.weyl
#print axioms FixedRank.EdgeOrdinary.weyl
#check FixedRank.EdgeOrdinary.roots_estimate
#print axioms FixedRank.EdgeOrdinary.roots_estimate
#check FixedRank.EdgeOrdinary.ordinary
#print axioms FixedRank.EdgeOrdinary.ordinary
#check FixedRank.EdgeOrdinary.base_bounds
#print axioms FixedRank.EdgeOrdinary.base_bounds
#check FixedRank.EdgeOrdinary.product
#print axioms FixedRank.EdgeOrdinary.product
#check FixedRank.EdgeOrdinary.approx
#print axioms FixedRank.EdgeOrdinary.approx
#check FixedRank.EdgeOrdinary.local_bound
#print axioms FixedRank.EdgeOrdinary.local_bound
#check FixedRank.EdgeOrdinary.lower_product
#print axioms FixedRank.EdgeOrdinary.lower_product
#check FixedRank.EdgeOrdinary.mass_lower
#print axioms FixedRank.EdgeOrdinary.mass_lower
#check FixedRank.EdgeOrdinary.discrepancy
#print axioms FixedRank.EdgeOrdinary.discrepancy
#check FixedRank.EdgeOrdinary.transfer
#print axioms FixedRank.EdgeOrdinary.transfer
#check FixedRank.EdgeOrdinary.comparison
#print axioms FixedRank.EdgeOrdinary.comparison
#check FixedRank.EdgeOrdinary.dense
#print axioms FixedRank.EdgeOrdinary.dense
#check FixedRank.EdgeOrdinary.schur_dense
#print axioms FixedRank.EdgeOrdinary.schur_dense

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeOrdinary).isPrefixOf mod.module then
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
  unless count == 9 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"EdgeOrdinary audit passed for {total} theorem declarations in {count} modules"
