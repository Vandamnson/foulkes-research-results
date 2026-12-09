import EdgeNormal.Cells
import EdgeNormal.Taylor
import EdgeNormal.Product
import EdgeNormal.Uniform
import EdgeNormal.Joint
import Lean.Util.CollectAxioms
#check FixedRank.EdgeNormal.centered_bound
#print axioms FixedRank.EdgeNormal.centered_bound
#check FixedRank.EdgeNormal.gaussian_bound
#print axioms FixedRank.EdgeNormal.gaussian_bound
#check FixedRank.EdgeNormal.denominator
#print axioms FixedRank.EdgeNormal.denominator
#check FixedRank.EdgeNormal.centered_taylor
#print axioms FixedRank.EdgeNormal.centered_taylor
#check FixedRank.EdgeNormal.exp_neg_sub_linear_bound
#print axioms FixedRank.EdgeNormal.exp_neg_sub_linear_bound
#check FixedRank.EdgeNormal.uniform
#print axioms FixedRank.EdgeNormal.uniform
#check FixedRank.EdgeNormal.one_error
#print axioms FixedRank.EdgeNormal.one_error
#check FixedRank.EdgeNormal.product_error
#print axioms FixedRank.EdgeNormal.product_error
#check FixedRank.EdgeNormal.angle_size
#print axioms FixedRank.EdgeNormal.angle_size
#check FixedRank.EdgeNormal.triangle_error
#print axioms FixedRank.EdgeNormal.triangle_error
#check FixedRank.EdgeNormal.linear_eq
#print axioms FixedRank.EdgeNormal.linear_eq
#check FixedRank.EdgeNormal.identity
#print axioms FixedRank.EdgeNormal.identity
#check FixedRank.EdgeNormal.approximation
#print axioms FixedRank.EdgeNormal.approximation

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeNormal).isPrefixOf mod.module then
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
  logInfo m!"EdgeNormal audit passed for {total} theorem declarations in {count} modules"
