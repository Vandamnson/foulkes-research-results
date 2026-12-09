import Central.Triangle
import Central.Powers
import Central.Lower
import Central.Gaussian
import Central.Comparison
import Central.Signed
import Lean.Util.CollectAxioms
#check FixedRank.Central.energy_lower
#print axioms FixedRank.Central.energy_lower
#check FixedRank.Central.powers_error
#print axioms FixedRank.Central.powers_error
#check FixedRank.Central.independent_gaussian
#print axioms FixedRank.Central.independent_gaussian
#check FixedRank.Central.integrated_gaussian
#print axioms FixedRank.Central.integrated_gaussian
#check FixedRank.Central.signed_error
#print axioms FixedRank.Central.signed_error
#check FixedRank.Central.signed_gaussian
#print axioms FixedRank.Central.signed_gaussian

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Central).isPrefixOf mod.module then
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
  logInfo m!"Central audit passed for {total} theorem declarations in {count} modules"
