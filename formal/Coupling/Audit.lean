import Coupling.External
import Coupling.Transverse
import Coupling.Reality
import Coupling.Converge
import Coupling.Nested
import Coupling.WeylIntegral
import Coupling.Central
import Coupling.TargetLimit
import Coupling.ComplexError
import Coupling.AdjacentMarginal
import Lean.Util.CollectAxioms
#check FixedRank.RareCells.transverse_effective
#print axioms FixedRank.RareCells.transverse_effective
#check FixedRank.Coupling.external_product_error
#print axioms FixedRank.Coupling.external_product_error
#check FixedRank.Coupling.mixedGeom_split
#print axioms FixedRank.Coupling.mixedGeom_split
#check FixedRank.Coupling.actualSigned_average
#print axioms FixedRank.Coupling.actualSigned_average
#check FixedRank.RareCells.true_poisson_limit
#print axioms FixedRank.RareCells.true_poisson_limit
#check FixedRank.RareCells.rare_relative
#print axioms FixedRank.RareCells.rare_relative
#check FixedRank.Coupling.central_marked_error
#print axioms FixedRank.Coupling.central_marked_error
#check FixedRank.Coupling.actualSigned_phase_complex
#print axioms FixedRank.Coupling.actualSigned_phase_complex
#check FixedRank.Coupling.signed_central
#print axioms FixedRank.Coupling.signed_central

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Coupling).isPrefixOf mod.module then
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
  unless count == 10 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Coupling audit passed for {total} theorem declarations in {count} modules"
