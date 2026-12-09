import TagProduct.Chop
import TagProduct.Filtration
import TagProduct.Tags
import TagProduct.Observe
import TagProduct.Product
import TagProduct.Combine
import Lean.Util.CollectAxioms
#check FixedRank.TagProduct.observed
#print axioms FixedRank.TagProduct.observed
#check FixedRank.TagProduct.filtration
#print axioms FixedRank.TagProduct.filtration
#check FixedRank.TagProduct.split_tag
#print axioms FixedRank.TagProduct.split_tag
#check FixedRank.TagProduct.tag_add
#print axioms FixedRank.TagProduct.tag_add
#check FixedRank.TagProduct.tag_zero_of_sum
#print axioms FixedRank.TagProduct.tag_zero_of_sum
#check FixedRank.TagProduct.restore_second
#print axioms FixedRank.TagProduct.restore_second
#check FixedRank.TagProduct.restore_binary
#print axioms FixedRank.TagProduct.restore_binary
#check FixedRank.TagProduct.code_eq
#print axioms FixedRank.TagProduct.code_eq
#check FixedRank.TagProduct.tag_code_injective
#print axioms FixedRank.TagProduct.tag_code_injective
#check FixedRank.TagProduct.code_card
#print axioms FixedRank.TagProduct.code_card
#check FixedRank.TagProduct.chop_invariant
#print axioms FixedRank.TagProduct.chop_invariant
#check FixedRank.TagProduct.chop_sym
#print axioms FixedRank.TagProduct.chop_sym
#check FixedRank.TagProduct.binary_support
#print axioms FixedRank.TagProduct.binary_support
#check FixedRank.TagProduct.chop_tensor
#print axioms FixedRank.TagProduct.chop_tensor
#check FixedRank.TagProduct.part_zero
#print axioms FixedRank.TagProduct.part_zero
#check FixedRank.TagProduct.separates
#print axioms FixedRank.TagProduct.separates
#check FixedRank.TagProduct.fiber_bound
#print axioms FixedRank.TagProduct.fiber_bound
#check FixedRank.TagProduct.observation_bound
#print axioms FixedRank.TagProduct.observation_bound
#check FixedRank.TagProduct.grid_product
#print axioms FixedRank.TagProduct.grid_product
#check FixedRank.TagProduct.coefficient_product
#print axioms FixedRank.TagProduct.coefficient_product
#check FixedRank.TagProduct.lift_loss
#print axioms FixedRank.TagProduct.lift_loss

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TagProduct).isPrefixOf mod.module then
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
  logInfo m!"TagProduct audit passed for {total} theorem declarations in {count} modules"
