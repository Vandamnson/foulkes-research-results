import EdgeTransfer.Continuous
import EdgeTransfer.Envelope
import EdgeTransfer.Transverse
import EdgeTransfer.Pointwise
import EdgeTransfer.Polynomial
import EdgeTransfer.Tail
import EdgeTransfer.Integrate
import EdgeTransfer.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.EdgeTransfer.root_bound
#print axioms FixedRank.EdgeTransfer.root_bound
#check FixedRank.EdgeTransfer.transverse_bound
#print axioms FixedRank.EdgeTransfer.transverse_bound
#check FixedRank.EdgeTransfer.product_error
#print axioms FixedRank.EdgeTransfer.product_error
#check FixedRank.EdgeTransfer.pointwise
#print axioms FixedRank.EdgeTransfer.pointwise
#check FixedRank.EdgeTransfer.global
#print axioms FixedRank.EdgeTransfer.global
#check FixedRank.EdgeTransfer.ellipsoid
#print axioms FixedRank.EdgeTransfer.ellipsoid
#check FixedRank.EdgeTransfer.coordinate
#print axioms FixedRank.EdgeTransfer.coordinate
#check FixedRank.EdgeTransfer.poly_bound
#print axioms FixedRank.EdgeTransfer.poly_bound
#check FixedRank.EdgeTransfer.exp_bound
#print axioms FixedRank.EdgeTransfer.exp_bound
#check FixedRank.EdgeTransfer.integrate
#print axioms FixedRank.EdgeTransfer.integrate
#check FixedRank.EdgeTransfer.scaled
#print axioms FixedRank.EdgeTransfer.scaled
#check FixedRank.EdgeTransfer.weighted
#print axioms FixedRank.EdgeTransfer.weighted
#check FixedRank.EdgeTransfer.continuous_corrected
#print axioms FixedRank.EdgeTransfer.continuous_corrected
#check FixedRank.EdgeTransfer.continuous_both
#print axioms FixedRank.EdgeTransfer.continuous_both
#check FixedRank.EdgeTransfer.sufficient
#print axioms FixedRank.EdgeTransfer.sufficient

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeTransfer).isPrefixOf mod.module then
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
  unless count == 8 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"EdgeTransfer audit passed for {total} theorem declarations in {count} modules"
