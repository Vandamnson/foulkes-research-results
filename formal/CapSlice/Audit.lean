import CapSlice.Slice
import CapSlice.Factor
import CapSlice.Detect
import CapSlice.Probe
import CapSlice.Recover
import CapSlice.Cut
import CapSlice.Divide
import CapSlice.Rank
import CapSlice.Restore
import CapSlice.Exact
import CapSlice.Sum
import CapSlice.Compare
import Lean.Util.CollectAxioms
#check FixedRank.CapSlice.row_pad
#print axioms FixedRank.CapSlice.row_pad
#check FixedRank.CapSlice.pad_inv
#print axioms FixedRank.CapSlice.pad_inv
#check FixedRank.CapSlice.pad_onto
#print axioms FixedRank.CapSlice.pad_onto
#check FixedRank.CapSlice.pad_reflect
#print axioms FixedRank.CapSlice.pad_reflect
#check FixedRank.CapSlice.pad_positive
#print axioms FixedRank.CapSlice.pad_positive
#check FixedRank.CapSlice.missing_update
#print axioms FixedRank.CapSlice.missing_update
#check FixedRank.CapSlice.factor_ne
#print axioms FixedRank.CapSlice.factor_ne
#check FixedRank.CapSlice.factor_inv
#print axioms FixedRank.CapSlice.factor_inv
#check FixedRank.CapSlice.row_eq_sum
#print axioms FixedRank.CapSlice.row_eq_sum
#check FixedRank.CapSlice.update_count
#print axioms FixedRank.CapSlice.update_count
#check FixedRank.CapSlice.update_elsewhere
#print axioms FixedRank.CapSlice.update_elsewhere
#check FixedRank.CapSlice.factor_update
#print axioms FixedRank.CapSlice.factor_update
#check FixedRank.CapSlice.cut_apply
#print axioms FixedRank.CapSlice.cut_apply
#check FixedRank.CapSlice.cut_invariant
#print axioms FixedRank.CapSlice.cut_invariant
#check FixedRank.CapSlice.pad_update
#print axioms FixedRank.CapSlice.pad_update
#check FixedRank.CapSlice.pad_switch
#print axioms FixedRank.CapSlice.pad_switch
#check FixedRank.CapSlice.cut_zero_row
#print axioms FixedRank.CapSlice.cut_zero_row
#check FixedRank.CapSlice.cut_row
#print axioms FixedRank.CapSlice.cut_row
#check FixedRank.CapSlice.cut_highest
#print axioms FixedRank.CapSlice.cut_highest
#check FixedRank.CapSlice.cut_weight
#print axioms FixedRank.CapSlice.cut_weight
#check FixedRank.CapSlice.cut_faithful
#print axioms FixedRank.CapSlice.cut_faithful
#check FixedRank.CapSlice.detect
#print axioms FixedRank.CapSlice.detect
#check FixedRank.CapSlice.oneRow_apply
#print axioms FixedRank.CapSlice.oneRow_apply
#check FixedRank.CapSlice.pack_insertOne
#print axioms FixedRank.CapSlice.pack_insertOne
#check FixedRank.CapSlice.evalOne_weight
#print axioms FixedRank.CapSlice.evalOne_weight
#check FixedRank.CapSlice.probe_apply
#print axioms FixedRank.CapSlice.probe_apply
#check FixedRank.CapSlice.row_one
#print axioms FixedRank.CapSlice.row_one
#check FixedRank.CapSlice.probe_zero
#print axioms FixedRank.CapSlice.probe_zero
#check FixedRank.CapSlice.kernel_vanish
#print axioms FixedRank.CapSlice.kernel_vanish
#check FixedRank.CapSlice.divide_injective
#print axioms FixedRank.CapSlice.divide_injective
#check FixedRank.CapSlice.probe_rank
#print axioms FixedRank.CapSlice.probe_rank
#check FixedRank.CapSlice.restore_invariant
#print axioms FixedRank.CapSlice.restore_invariant
#check FixedRank.CapSlice.restore_missing
#print axioms FixedRank.CapSlice.restore_missing
#check FixedRank.CapSlice.restore_apply
#print axioms FixedRank.CapSlice.restore_apply
#check FixedRank.CapSlice.cut_restore
#print axioms FixedRank.CapSlice.cut_restore
#check FixedRank.CapSlice.restore_highest
#print axioms FixedRank.CapSlice.restore_highest
#check FixedRank.CapSlice.restore_weight
#print axioms FixedRank.CapSlice.restore_weight
#check FixedRank.CapSlice.divide_surjective
#print axioms FixedRank.CapSlice.divide_surjective
#check FixedRank.CapSlice.cap_exact
#print axioms FixedRank.CapSlice.cap_exact
#check FixedRank.CapSlice.shift_shape
#print axioms FixedRank.CapSlice.shift_shape
#check FixedRank.CapSlice.cap_step
#print axioms FixedRank.CapSlice.cap_step
#check FixedRank.CapSlice.cap_bound
#print axioms FixedRank.CapSlice.cap_bound
#check FixedRank.CapSlice.loss_le
#print axioms FixedRank.CapSlice.loss_le
#check FixedRank.CapSlice.lift_shape
#print axioms FixedRank.CapSlice.lift_shape
#check FixedRank.CapSlice.step_loss
#print axioms FixedRank.CapSlice.step_loss
#check FixedRank.CapSlice.total_loss
#print axioms FixedRank.CapSlice.total_loss
#check FixedRank.CapSlice.capped
#print axioms FixedRank.CapSlice.capped
#check FixedRank.CapSlice.outer_tail
#print axioms FixedRank.CapSlice.outer_tail
#check FixedRank.CapSlice.source_free
#print axioms FixedRank.CapSlice.source_free
#check FixedRank.CapSlice.single_rank
#print axioms FixedRank.CapSlice.single_rank
#check FixedRank.CapSlice.one_layer
#print axioms FixedRank.CapSlice.one_layer
#check FixedRank.CapSlice.sufficient
#print axioms FixedRank.CapSlice.sufficient

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`CapSlice).isPrefixOf mod.module then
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
  unless count == 12 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"CapSlice audit passed for {total} theorem declarations in {count} modules"
