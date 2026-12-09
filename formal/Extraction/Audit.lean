import Extraction.Full
import Extraction.Torus
import Extraction.Denominator
import Extraction.Upper
import Extraction.Falling
import Extraction.GaussianBounds
import Extraction.Rare
import Extraction.Weights
import Extraction.AverageBounds
import Extraction.RealDenom
import Extraction.Poisson
import Extraction.GeometricLaw
import Extraction.Perturb
import Extraction.RareBlock
import Extraction.Alternating
import Extraction.Gaussian
import Extraction.PoissonMass
import Extraction.ApproxBlock
import Extraction.Density
import Extraction.Integral
import Extraction.GaussianModel
import Extraction.PoissonFourier
import Extraction.Comparison
import Extraction.Anchor
import Extraction.Factor
import Extraction.RareSign
import Extraction.Threshold
import Extraction.Signed
import Extraction.Sparse
import Extraction.MixedSign
import Lean.Util.CollectAxioms
#check FixedRank.Extraction.coeff_le_weightCount
#print axioms FixedRank.Extraction.coeff_le_weightCount
#check FixedRank.Extraction.average_extract
#print axioms FixedRank.Extraction.average_extract
#check FixedRank.Extraction.average_expanded
#print axioms FixedRank.Extraction.average_expanded
#check FixedRank.Extraction.expanded_factor
#print axioms FixedRank.Extraction.expanded_factor
#check FixedRank.Extraction.weyl_denominator
#print axioms FixedRank.Extraction.weyl_denominator
#check FixedRank.Extraction.bulk_target_suffices
#print axioms FixedRank.Extraction.bulk_target_suffices
#check FixedRank.Extraction.poisson_det_pos
#print axioms FixedRank.Extraction.poisson_det_pos
#check FixedRank.Extraction.poisson_signed_pos
#print axioms FixedRank.Extraction.poisson_signed_pos
#check FixedRank.Extraction.signed_integral
#print axioms FixedRank.Extraction.signed_integral
#check FixedRank.Extraction.normalized_signed
#print axioms FixedRank.Extraction.normalized_signed
#check FixedRank.Extraction.uniform_relative_test
#print axioms FixedRank.Extraction.uniform_relative_test
#check FixedRank.Extraction.geometric_pgf
#print axioms FixedRank.Extraction.geometric_pgf
#check FixedRank.Extraction.geometric_mean
#print axioms FixedRank.Extraction.geometric_mean
#check FixedRank.Extraction.mean_poisson_entry
#print axioms FixedRank.Extraction.mean_poisson_entry
#check FixedRank.Extraction.signed_block_error
#print axioms FixedRank.Extraction.signed_block_error
#check FixedRank.Extraction.positive_sparse_block
#print axioms FixedRank.Extraction.positive_sparse_block
#check FixedRank.Extraction.mixed_phase_error
#print axioms FixedRank.Extraction.mixed_phase_error
#check FixedRank.Extraction.positive_mixed_sparse
#print axioms FixedRank.Extraction.positive_mixed_sparse
#check FixedRank.Extraction.weylZ_ne_zero
#print axioms FixedRank.Extraction.weylZ_ne_zero
#check FixedRank.Extraction.gaussShift_eq
#print axioms FixedRank.Extraction.gaussShift_eq
#check FixedRank.Extraction.alternating_gaussian_sum
#print axioms FixedRank.Extraction.alternating_gaussian_sum
#check FixedRank.Extraction.gaussian_gap_pos
#print axioms FixedRank.Extraction.gaussian_gap_pos
#check FixedRank.Extraction.gaussian_factor_bounds
#print axioms FixedRank.Extraction.gaussian_factor_bounds
#check FixedRank.Extraction.gaussian_product_pos
#print axioms FixedRank.Extraction.gaussian_product_pos
#check FixedRank.Extraction.gaussian_floor_pos
#print axioms FixedRank.Extraction.gaussian_floor_pos
#check FixedRank.Extraction.gaussian_product_bounds
#print axioms FixedRank.Extraction.gaussian_product_bounds
#check FixedRank.Extraction.gaussian_pos_of_error
#print axioms FixedRank.Extraction.gaussian_pos_of_error
#check FixedRank.Extraction.gaussian_model
#print axioms FixedRank.Extraction.gaussian_model
#check FixedRank.Extraction.gaussian_model_lower
#print axioms FixedRank.Extraction.gaussian_model_lower

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Extraction).isPrefixOf mod.module then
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
  unless count == 30 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Extraction audit passed for {total} theorem declarations in {count} modules"
