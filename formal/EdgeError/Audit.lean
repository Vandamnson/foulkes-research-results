import EdgeError.Interpolation
import EdgeError.Decay
import EdgeError.Average
import EdgeError.Box
import EdgeError.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.EdgeError.basic
#print axioms FixedRank.EdgeError.basic
#check FixedRank.EdgeError.combine
#print axioms FixedRank.EdgeError.combine
#check FixedRank.EdgeError.threshold
#print axioms FixedRank.EdgeError.threshold
#check FixedRank.EdgeError.central
#print axioms FixedRank.EdgeError.central
#check FixedRank.EdgeError.envelope
#print axioms FixedRank.EdgeError.envelope
#check FixedRank.EdgeError.model_decay
#print axioms FixedRank.EdgeError.model_decay
#check FixedRank.EdgeError.difference_decay
#print axioms FixedRank.EdgeError.difference_decay
#check FixedRank.EdgeError.continuous_proxy
#print axioms FixedRank.EdgeError.continuous_proxy
#check FixedRank.EdgeError.discrepancy
#print axioms FixedRank.EdgeError.discrepancy
#check FixedRank.EdgeError.sufficient
#print axioms FixedRank.EdgeError.sufficient
#check FixedRank.EdgeError.continuous_density
#print axioms FixedRank.EdgeError.continuous_density
#check FixedRank.EdgeError.swap_box
#print axioms FixedRank.EdgeError.swap_box
#check FixedRank.EdgeError.proxy_re
#print axioms FixedRank.EdgeError.proxy_re

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeError).isPrefixOf mod.module then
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
  logInfo m!"EdgeError audit passed for {total} theorem declarations in {count} modules"
