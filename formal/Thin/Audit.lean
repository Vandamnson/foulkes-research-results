import Thin.Split
import Thin.Newton
import Thin.Rectangle
import Thin.Product
import Thin.Toggle
import Thin.Bounds
import Thin.Gaussian
import Thin.Kernel
import Thin.Fiber
import Thin.Expansion
import Thin.Alphabet
import Thin.Residual
import Thin.Fractions
import Thin.Continuity
import Thin.Principal
import Thin.MarkedFormula
import Thin.Ideal
import Thin.Scalar
import Thin.Limit
import Thin.Comparison
import Thin.Infinite
import Thin.Reduction
import Lean.Util.CollectAxioms
#check FixedRank.Thin.marked_schur
#print axioms FixedRank.Thin.marked_schur
#check FixedRank.Thin.partial_fractions
#print axioms FixedRank.Thin.partial_fractions
#check FixedRank.Thin.schur_gap
#print axioms FixedRank.Thin.schur_gap
#check FixedRank.Thin.principal_identity
#print axioms FixedRank.Thin.principal_identity
#check FixedRank.Thin.geometric_stable
#print axioms FixedRank.Thin.geometric_stable
#check FixedRank.Thin.signed_strips
#print axioms FixedRank.Thin.signed_strips
#check FixedRank.Sample.gain_iff_scalar
#print axioms FixedRank.Sample.gain_iff_scalar
#check FixedRank.thin_scalar
#print axioms FixedRank.thin_scalar

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Thin).isPrefixOf mod.module then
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
  unless count == 22 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Thin audit passed for {total} theorem declarations in {count} modules"
