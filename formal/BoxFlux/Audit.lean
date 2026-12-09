import BoxFlux.Calculus
import BoxFlux.Path
import BoxFlux.Estimate
import Lean.Util.CollectAxioms
#check FixedRank.BoxFlux.average_deriv_eq_boundary
#print axioms FixedRank.BoxFlux.average_deriv_eq_boundary
#check FixedRank.BoxFlux.average_deriv_le
#print axioms FixedRank.BoxFlux.average_deriv_le
#check FixedRank.BoxFlux.swap_interval
#print axioms FixedRank.BoxFlux.swap_interval
#check FixedRank.BoxFlux.line
#print axioms FixedRank.BoxFlux.line
#check FixedRank.BoxFlux.time_deriv
#print axioms FixedRank.BoxFlux.time_deriv
#check FixedRank.BoxFlux.space_deriv
#print axioms FixedRank.BoxFlux.space_deriv
#check FixedRank.BoxFlux.path_norm
#print axioms FixedRank.BoxFlux.path_norm
#check FixedRank.BoxFlux.flux_identity
#print axioms FixedRank.BoxFlux.flux_identity
#check FixedRank.BoxFlux.transfer
#print axioms FixedRank.BoxFlux.transfer
#check FixedRank.BoxFlux.endpoints
#print axioms FixedRank.BoxFlux.endpoints

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BoxFlux).isPrefixOf mod.module then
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
  logInfo m!"BoxFlux audit passed for {total} theorem declarations in {count} modules"
