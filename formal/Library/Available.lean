import Mathlib.Combinatorics.Enumerative.Partition.Glaisher
import Mathlib.LinearAlgebra.Multilinear.Basis
import Mathlib.Analysis.Fourier.AddCircle
import Mathlib.Analysis.Fourier.Inversion
import Mathlib.Probability.CentralLimitTheorem
import Mathlib.Probability.Distributions.Geometric

/-! Mathlib-only inventory. Print types without importing any project
definitions or stating any conjectural results. -/

#check Nat.Partition.restricted
#check Nat.Partition.hasProd_genFun
#check Nat.Partition.hasProd_powerSeriesMk_card_restricted
#check Nat.Partition.powerSeriesMk_card_restricted_eq_tprod
#check Module.Basis.ext_multilinear
#check Module.Basis.constr_basis
#check Submodule.ker_mkQ
#check LinearMap.finrank_le_finrank_of_injective
#check orthonormal_fourier
#check fourierCoeff_fourier
#check MeasureTheory.Integrable.fourierInv_fourier_eq
#check ProbabilityTheory.geometricMeasure_real_singleton
#check ProbabilityTheory.geometricPMFRealSum
#check ProbabilityTheory.integral_geometricMeasure
#check ProbabilityTheory.charFun_inv_sqrt_mul_sum
#check ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub
