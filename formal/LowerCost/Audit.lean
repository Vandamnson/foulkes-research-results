import LowerCost.Collapse
import LowerCost.ExtraPower
import LowerCost.Fold
import LowerCost.Residual
import Lean.Util.CollectAxioms
#check FixedRank.LowerCost.mass_foldLast
#print axioms FixedRank.LowerCost.mass_foldLast
#check FixedRank.LowerCost.collapse_word
#print axioms FixedRank.LowerCost.collapse_word
#check FixedRank.LowerCost.collapse
#print axioms FixedRank.LowerCost.collapse
#check FixedRank.LowerCost.extra_power
#print axioms FixedRank.LowerCost.extra_power
#check FixedRank.LowerCost.one_index
#print axioms FixedRank.LowerCost.one_index
#check FixedRank.LowerCost.two_index
#print axioms FixedRank.LowerCost.two_index
#check FixedRank.LowerCost.restore
#print axioms FixedRank.LowerCost.restore
#check FixedRank.LowerCost.tail_size
#print axioms FixedRank.LowerCost.tail_size
#check FixedRank.LowerCost.extra_anti
#print axioms FixedRank.LowerCost.extra_anti
#check FixedRank.LowerCost.fold_mass
#print axioms FixedRank.LowerCost.fold_mass
#check FixedRank.LowerCost.fold_one
#print axioms FixedRank.LowerCost.fold_one
#check FixedRank.LowerCost.fold_two
#print axioms FixedRank.LowerCost.fold_two
#check FixedRank.LowerCost.weight_bound
#print axioms FixedRank.LowerCost.weight_bound
#check FixedRank.LowerCost.cap
#print axioms FixedRank.LowerCost.cap

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`LowerCost).isPrefixOf mod.module then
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
  unless count == 4 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"LowerCost audit passed for {total} theorem declarations in {count} modules"
