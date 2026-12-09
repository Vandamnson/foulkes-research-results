import FreeLayer.Decompose
import FreeLayer.Dominance
import FreeLayer.View
import FreeLayer.Kernel
import FreeLayer.Transport
import FreeLayer.Blocks
import Lean.Util.CollectAxioms
#check FixedRank.FreeLayer.view_iff
#print axioms FixedRank.FreeLayer.view_iff
#check FixedRank.FreeLayer.view_tensor
#print axioms FixedRank.FreeLayer.view_tensor
#check FixedRank.FreeLayer.view_product
#print axioms FixedRank.FreeLayer.view_product
#check FixedRank.FreeLayer.pack_insertZero
#print axioms FixedRank.FreeLayer.pack_insertZero
#check FixedRank.FreeLayer.decompose
#print axioms FixedRank.FreeLayer.decompose
#check FixedRank.FreeLayer.form_dominant
#print axioms FixedRank.FreeLayer.form_dominant
#check FixedRank.FreeLayer.dominant
#print axioms FixedRank.FreeLayer.dominant
#check FixedRank.FreeLayer.pull_weight
#print axioms FixedRank.FreeLayer.pull_weight
#check FixedRank.FreeLayer.view_kernel
#print axioms FixedRank.FreeLayer.view_kernel
#check FixedRank.FreeLayer.split
#print axioms FixedRank.FreeLayer.split
#check FixedRank.FreeLayer.full
#print axioms FixedRank.FreeLayer.full
#check FixedRank.FreeLayer.transport
#print axioms FixedRank.FreeLayer.transport
#check FixedRank.FreeLayer.witness
#print axioms FixedRank.FreeLayer.witness
#check FixedRank.FreeLayer.multiply
#print axioms FixedRank.FreeLayer.multiply
#check FixedRank.FreeLayer.pad_missing
#print axioms FixedRank.FreeLayer.pad_missing
#check FixedRank.FreeLayer.raise_degree
#print axioms FixedRank.FreeLayer.raise_degree
#check FixedRank.FreeLayer.wt_add
#print axioms FixedRank.FreeLayer.wt_add
#check FixedRank.FreeLayer.block_add
#print axioms FixedRank.FreeLayer.block_add
#check FixedRank.FreeLayer.wt_succ
#print axioms FixedRank.FreeLayer.wt_succ
#check FixedRank.FreeLayer.block_raise
#print axioms FixedRank.FreeLayer.block_raise
#check FixedRank.FreeLayer.block_add_many
#print axioms FixedRank.FreeLayer.block_add_many
#check FixedRank.FreeLayer.wt_shape
#print axioms FixedRank.FreeLayer.wt_shape
#check FixedRank.FreeLayer.block_full
#print axioms FixedRank.FreeLayer.block_full
#check FixedRank.FreeLayer.wt_grow
#print axioms FixedRank.FreeLayer.wt_grow
#check FixedRank.FreeLayer.block_gap
#print axioms FixedRank.FreeLayer.block_gap
#check FixedRank.FreeLayer.block_tail
#print axioms FixedRank.FreeLayer.block_tail

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`FreeLayer).isPrefixOf mod.module then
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
  logInfo m!"FreeLayer audit passed for {total} theorem declarations in {count} modules"
