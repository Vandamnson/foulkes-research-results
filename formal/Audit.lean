import Lean.Util.CollectAxioms
import FixedRank
#print axioms FixedRank.schur_extraction
#print axioms FixedRank.schur_unique
#print axioms FixedRank.coeff_eq_alternant
#print axioms FixedRank.full_iff_compressed
#print axioms FixedRank.rank_one
#print axioms FixedRank.rank_two
#print axioms FixedRank.first_boundary_coeff
#print axioms FixedRank.compare_iff_increment
#print axioms FixedRank.fixedRank_iff_no_escape
#print axioms FixedRank.fixedRank_of_estimates
#print axioms FixedRank.full_fixedRank_of_estimates
#print axioms FixedRank.integer_fiber_contraction
#print axioms FixedRank.contraction_preimage_bound
#print axioms FixedRank.shell_sum
#print axioms FixedRank.central_dominates
#print axioms FixedRank.weight_positive_iff
#print axioms FixedRank.cleared_alternating
#print axioms FixedRank.schur_exists
#print axioms FixedRank.schur_iff_compressed
#print axioms FixedRank.schur_fixedRank_of_estimates
#print axioms FixedRank.two_rows_coeff
#print axioms FixedRank.gap_product_bound
#print axioms FixedRank.penalty_bound
#print axioms FixedRank.uniform_shells
#print axioms FixedRank.difference_truncation
#print axioms FixedRank.compare_of_truncated
#print axioms FixedRank.Sample.small_b
#print axioms FixedRank.Sample.thin_b
#print axioms FixedRank.schur_iff_no_escape

-- Keep the hypotheses of the main results visible in the audit transcript.
#print FixedRank.SchurAsymptotic
#print FixedRank.Sample.Admissible
#check FixedRank.difference_truncation
#check FixedRank.compare_of_truncated
#check FixedRank.two_rows_coeff
#check FixedRank.schur_iff_no_escape
#check FixedRank.schur_fixedRank_of_estimates
#check FixedRank.Estimates.mk
#print axioms FixedRank.radius_bound

#print axioms FixedRank.thin_root_gap
#print axioms FixedRank.thin_count_ratio
#print axioms FixedRank.thin_layer_sum
#print axioms FixedRank.thin_layers_vanish
#print axioms FixedRank.thin_layers_sign
#print axioms FixedRank.bulk_entropy_linear
#print axioms FixedRank.bulk_entropy_tendsto
#print axioms FixedRank.bulk_trial_entropy
#print axioms FixedRank.Unequal.nonnegative_ratio
#print axioms FixedRank.Unequal.mild_ratio
#print axioms FixedRank.Unequal.strong_ratio
#print axioms FixedRank.Unequal.ratio_tendsto
#print axioms FixedRank.Unequal.eventually_strict
#print axioms FixedRank.Cap.cap_saving
#print axioms FixedRank.Cap.exp_beats
#print axioms FixedRank.Cap.exponential_saving
#print axioms FixedRank.Cap.two_errors
#print axioms FixedRank.Sample.short_of_layers
#print axioms FixedRank.Sample.comparable_of_caps
#print axioms FixedRank.Sample.unequal_of_ratios
#print axioms FixedRank.Sample.bulk_of_entropy
#print axioms FixedRank.pieri_cancel
#print axioms FixedRank.horizontal_zero
#print axioms FixedRank.width_obstruction
#print axioms FixedRank.timesH_plethysm_zero
#print axioms FixedRank.weightCount_cons_zero
#print axioms FixedRank.drop_last_coeff
#print axioms FixedRank.lengths_suffice
#check FixedRank.Sample.short_of_layers
#check FixedRank.Sample.comparable_of_caps
#check FixedRank.Sample.unequal_of_ratios
#check FixedRank.Sample.bulk_of_entropy
#check FixedRank.timesH_plethysm_zero
#check FixedRank.lengths_suffice
#print axioms FixedRank.exists_even_central_round
#print axioms FixedRank.central_quadratic
#print axioms FixedRank.central_counts
#print axioms FixedRank.price_zero
#print axioms FixedRank.central_integer_point
#check FixedRank.central_integer_point
#print axioms FixedRank.diag_conditions
#print axioms FixedRank.center_tableau
#print axioms FixedRank.TableauPoint.loss_nonneg
#print axioms FixedRank.TableauPoint.exponent
#print axioms FixedRank.constrained_contraction
#print axioms FixedRank.BulkCheck.Saddle.cost_lower
#print axioms FixedRank.BulkCheck.no_uniform_L
#print axioms FixedRank.BulkCheck.family
#check FixedRank.center_tableau
#check FixedRank.constrained_contraction
#check FixedRank.BulkCheck.Saddle
#check FixedRank.BulkCheck.Saddle.cost_lower
#check FixedRank.BulkCheck.no_uniform_L
#check FixedRank.BulkCheck.family
#print axioms FixedRank.marked_size_bound
#print axioms FixedRank.marked_doubling
#print axioms FixedRank.marked_iterate
#print axioms FixedRank.marked_geometric
#print axioms FixedRank.marked_decay
#print axioms FixedRank.marked_shift
#check FixedRank.marked_geometric
#check FixedRank.marked_shift

#print axioms FixedRank.coeff_cap
#check FixedRank.coeff_cap
#print axioms FixedRank.inner_increment_zero
#check FixedRank.inner_increment_zero
#print axioms FixedRank.Radial.Action.weyl_dimension
#check FixedRank.Radial.Action.weyl_dimension
#print axioms FixedRank.Radial.Words.grid_highest_coeff
#check FixedRank.Radial.Words.grid_highest_coeff
#print axioms FixedRank.Radial.Words.gridPush_injective
#check FixedRank.Radial.Words.gridPush_injective
#print axioms FixedRank.Radial.Words.highestPush_injective
#check FixedRank.Radial.Words.highestPush_injective
#print axioms FixedRank.Radial.Words.outer_step
#check FixedRank.Radial.Words.outer_step
#print axioms FixedRank.outer_mono
#check FixedRank.outer_mono
#print axioms FixedRank.narrow_compare
#check FixedRank.narrow_compare
#print axioms FixedRank.narrow_rank
#check FixedRank.narrow_rank
#print axioms FixedRank.Sample.bad_width
#check FixedRank.Sample.bad_width
#print axioms FixedRank.fixedRank_iff_no_wide_escape
#check FixedRank.fixedRank_iff_no_wide_escape
#print axioms FixedRank.fixedRank_of_wide_estimates
#check FixedRank.fixedRank_of_wide_estimates
#print axioms FixedRank.schur_iff_no_wide_escape
#check FixedRank.schur_iff_no_wide_escape

/- Check every theorem declared by each imported project module, including
private lemmas and generated theorem declarations. This also covers proofs
not selected for individual printing above. -/
open Lean in
run_cmd do
  let env ← getEnv
  let mut total : Nat := 0
  let mut count : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`FixedRank).isPrefixOf mod.module then
      count := count + 1
      let mut localCount : Nat := 0
      for c in data.constants do
        if c.isAxiom then throwError "Project axiom {c.name}"
        if c.isTheorem then
          let deps ← collectAxioms c.name
          for dep in deps do
            unless #[`propext, `Classical.choice, `Quot.sound].contains dep do
              throwError "Unexpected dependency {dep} in {c.name}"
          total := total + 1
          localCount := localCount + 1
      logInfo m!"Audited {mod.module}, {localCount} theorem declarations"
  if count == 0 || total == 0 then throwError "No project theorems audited"
  logInfo m!"Full audit passed for {total} theorem declarations in {count} modules"
