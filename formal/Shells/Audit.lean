import Shells.Product
import Shells.Gain
import Shells.Common
import Lean.Util.CollectAxioms
#check FixedRank.Shells.radius_bounds
#print axioms FixedRank.Shells.radius_bounds
#check FixedRank.Shells.diagonal_le
#print axioms FixedRank.Shells.diagonal_le
#check FixedRank.Shells.scalar_le
#print axioms FixedRank.Shells.scalar_le
#check FixedRank.Shells.gain
#print axioms FixedRank.Shells.gain
#check FixedRank.Shells.prod_letters
#print axioms FixedRank.Shells.prod_letters
#check FixedRank.Shells.angles_norm
#print axioms FixedRank.Shells.angles_norm
#check FixedRank.Shells.raw
#print axioms FixedRank.Shells.raw
#check FixedRank.Shells.extend
#print axioms FixedRank.Shells.extend
#check FixedRank.Shells.pointwise
#print axioms FixedRank.Shells.pointwise
#check FixedRank.Shells.common_source
#print axioms FixedRank.Shells.common_source
#check FixedRank.Shells.common_compare
#print axioms FixedRank.Shells.common_compare

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Shells).isPrefixOf mod.module then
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
  logInfo m!"Shells audit passed for {total} theorem declarations in {count} modules"
