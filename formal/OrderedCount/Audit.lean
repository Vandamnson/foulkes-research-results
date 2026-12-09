import OrderedCount.Box
import OrderedCount.Decrement
import OrderedCount.Stair
import OrderedCount.BoxWord
import OrderedCount.Transfer
import OrderedCount.Compare
import Lean.Util.CollectAxioms
#check FixedRank.OrderedCount.reflect
#print axioms FixedRank.OrderedCount.reflect
#check FixedRank.OrderedCount.shift
#print axioms FixedRank.OrderedCount.shift
#check FixedRank.OrderedCount.monotone_left
#print axioms FixedRank.OrderedCount.monotone_left
#check FixedRank.OrderedCount.unimodal
#print axioms FixedRank.OrderedCount.unimodal
#check FixedRank.OrderedCount.enlarge
#print axioms FixedRank.OrderedCount.enlarge
#check FixedRank.OrderedCount.move
#print axioms FixedRank.OrderedCount.move
#check FixedRank.OrderedCount.enlarge_many
#print axioms FixedRank.OrderedCount.enlarge_many
#check FixedRank.OrderedCount.enlarge_uniform
#print axioms FixedRank.OrderedCount.enlarge_uniform
#check FixedRank.OrderedCount.empty_count
#print axioms FixedRank.OrderedCount.empty_count
#check FixedRank.OrderedCount.push_bijective
#print axioms FixedRank.OrderedCount.push_bijective
#check FixedRank.OrderedCount.count_int
#print axioms FixedRank.OrderedCount.count_int
#check FixedRank.OrderedCount.count_word
#print axioms FixedRank.OrderedCount.count_word
#check FixedRank.OrderedCount.word_unimodal
#print axioms FixedRank.OrderedCount.word_unimodal
#check FixedRank.OrderedCount.word_enlarge
#print axioms FixedRank.OrderedCount.word_enlarge
#check FixedRank.OrderedCount.word_step
#print axioms FixedRank.OrderedCount.word_step
#check FixedRank.OrderedCount.word_delete
#print axioms FixedRank.OrderedCount.word_delete
#check FixedRank.OrderedCount.sorted_rows
#print axioms FixedRank.OrderedCount.sorted_rows
#check FixedRank.OrderedCount.order_rank
#print axioms FixedRank.OrderedCount.order_rank
#check FixedRank.OrderedCount.rank_unique
#print axioms FixedRank.OrderedCount.rank_unique
#check FixedRank.OrderedCount.stairs_strict
#print axioms FixedRank.OrderedCount.stairs_strict
#check FixedRank.OrderedCount.stairs_weight
#print axioms FixedRank.OrderedCount.stairs_weight
#check FixedRank.OrderedCount.staircase
#print axioms FixedRank.OrderedCount.staircase
#check FixedRank.OrderedCount.remove_marked
#print axioms FixedRank.OrderedCount.remove_marked
#check FixedRank.OrderedCount.decrement
#print axioms FixedRank.OrderedCount.decrement
#check FixedRank.OrderedCount.decrement_steps
#print axioms FixedRank.OrderedCount.decrement_steps
#check FixedRank.OrderedCount.below
#print axioms FixedRank.OrderedCount.below
#check FixedRank.OrderedCount.ordered_transfer
#print axioms FixedRank.OrderedCount.ordered_transfer
#check FixedRank.OrderedCount.partition_transfer
#print axioms FixedRank.OrderedCount.partition_transfer
#check FixedRank.OrderedCount.cancel_cost
#print axioms FixedRank.OrderedCount.cancel_cost
#check FixedRank.OrderedCount.cancel
#print axioms FixedRank.OrderedCount.cancel
#check FixedRank.OrderedCount.binary_compare
#print axioms FixedRank.OrderedCount.binary_compare

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`OrderedCount).isPrefixOf mod.module then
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
  logInfo m!"OrderedCount audit passed for {total} theorem declarations in {count} modules"
