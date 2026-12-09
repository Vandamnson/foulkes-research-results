import BinarySource.Compositions
import BinarySource.Source
import BinarySource.Margin
import BinarySource.Cost
import Lean.Util.CollectAxioms
#check FixedRank.BinarySource.pick_eq
#print axioms FixedRank.BinarySource.pick_eq
#check FixedRank.BinarySource.recover_row
#print axioms FixedRank.BinarySource.recover_row
#check FixedRank.BinarySource.ordered
#print axioms FixedRank.BinarySource.ordered
#check FixedRank.BinarySource.component_sum
#print axioms FixedRank.BinarySource.component_sum
#check FixedRank.BinarySource.binary_record
#print axioms FixedRank.BinarySource.binary_record
#check FixedRank.BinarySource.ordered_record
#print axioms FixedRank.BinarySource.ordered_record
#check FixedRank.BinarySource.recover_list
#print axioms FixedRank.BinarySource.recover_list
#check FixedRank.BinarySource.source
#print axioms FixedRank.BinarySource.source
#check FixedRank.BinarySource.listWord_bijective
#print axioms FixedRank.BinarySource.listWord_bijective
#check FixedRank.BinarySource.word_card_choose_sum
#print axioms FixedRank.BinarySource.word_card_choose_sum
#check FixedRank.BinarySource.word_card
#print axioms FixedRank.BinarySource.word_card
#check FixedRank.BinarySource.choose_bound
#print axioms FixedRank.BinarySource.choose_bound
#check FixedRank.BinarySource.word_card_le
#print axioms FixedRank.BinarySource.word_card_le
#check FixedRank.BinarySource.schur_upper
#print axioms FixedRank.BinarySource.schur_upper
#check FixedRank.BinarySource.sufficient
#print axioms FixedRank.BinarySource.sufficient
#check FixedRank.BinarySource.composition_cost
#print axioms FixedRank.BinarySource.composition_cost
#check FixedRank.BinarySource.binary_cost
#print axioms FixedRank.BinarySource.binary_cost
#check FixedRank.BinarySource.margin_cost
#print axioms FixedRank.BinarySource.margin_cost

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BinarySource).isPrefixOf mod.module then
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
  logInfo m!"BinarySource audit passed for {total} theorem declarations in {count} modules"
