import RankLayer.Parts
import RankLayer.Project
import RankLayer.Range
import RankLayer.Lift
import RankLayer.Slots
import RankLayer.More
import Lean.Util.CollectAxioms
#check FixedRank.RankLayer.transport
#print axioms FixedRank.RankLayer.transport
#check FixedRank.RankLayer.witness
#print axioms FixedRank.RankLayer.witness
#check FixedRank.RankLayer.multiply
#print axioms FixedRank.RankLayer.multiply
#check FixedRank.RankLayer.pad_missing
#print axioms FixedRank.RankLayer.pad_missing
#check FixedRank.RankLayer.raise_degree
#print axioms FixedRank.RankLayer.raise_degree
#check FixedRank.RankLayer.rows_mass
#print axioms FixedRank.RankLayer.rows_mass
#check FixedRank.RankLayer.rows_add
#print axioms FixedRank.RankLayer.rows_add
#check FixedRank.RankLayer.rows_smul
#print axioms FixedRank.RankLayer.rows_smul
#check FixedRank.RankLayer.cons_anti
#print axioms FixedRank.RankLayer.cons_anti
#check FixedRank.RankLayer.rows_anti
#print axioms FixedRank.RankLayer.rows_anti
#check FixedRank.RankLayer.rows_shape
#print axioms FixedRank.RankLayer.rows_shape
#check FixedRank.RankLayer.pad_coeff
#print axioms FixedRank.RankLayer.pad_coeff
#check FixedRank.RankLayer.pad_block
#print axioms FixedRank.RankLayer.pad_block
#check FixedRank.RankLayer.chop_invariant
#print axioms FixedRank.RankLayer.chop_invariant
#check FixedRank.RankLayer.chop_sym
#print axioms FixedRank.RankLayer.chop_sym
#check FixedRank.RankLayer.view_iff
#print axioms FixedRank.RankLayer.view_iff
#check FixedRank.RankLayer.view_tensor
#print axioms FixedRank.RankLayer.view_tensor
#check FixedRank.RankLayer.view_product
#print axioms FixedRank.RankLayer.view_product
#check FixedRank.RankLayer.pull_weight
#print axioms FixedRank.RankLayer.pull_weight
#check FixedRank.RankLayer.view_kernel
#print axioms FixedRank.RankLayer.view_kernel
#check FixedRank.RankLayer.split
#print axioms FixedRank.RankLayer.split
#check FixedRank.RankLayer.full
#print axioms FixedRank.RankLayer.full
#check FixedRank.RankLayer.wt_add
#print axioms FixedRank.RankLayer.wt_add
#check FixedRank.RankLayer.block_add
#print axioms FixedRank.RankLayer.block_add
#check FixedRank.RankLayer.block_add_many
#print axioms FixedRank.RankLayer.block_add_many
#check FixedRank.RankLayer.wt_succ
#print axioms FixedRank.RankLayer.wt_succ
#check FixedRank.RankLayer.block_raise
#print axioms FixedRank.RankLayer.block_raise
#check FixedRank.RankLayer.wt_shape
#print axioms FixedRank.RankLayer.wt_shape
#check FixedRank.RankLayer.block_full
#print axioms FixedRank.RankLayer.block_full
#check FixedRank.RankLayer.wt_grow
#print axioms FixedRank.RankLayer.wt_grow
#check FixedRank.RankLayer.block_gap
#print axioms FixedRank.RankLayer.block_gap
#check FixedRank.RankLayer.block_tail
#print axioms FixedRank.RankLayer.block_tail

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`RankLayer).isPrefixOf mod.module then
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
  logInfo m!"RankLayer audit passed for {total} theorem declarations in {count} modules"
