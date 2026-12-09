import Extraction.Denominator
import Mathlib.Analysis.SpecialFunctions.Exp

namespace FixedRank.Extraction
open Finset

theorem weyl_denominator_real {n : ℕ} (z : Fin n → ℝ) (hz : ∀ i, z i ≠ 0) :
    (∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) *
        (∏ i : Fin n, z i ^ i.val) / (∏ i : Fin n, z i ^ (σ i).val)) =
      ∏ j : Fin n, ∏ i ∈ univ.filter (· < j), (1 - z j / z i) := by
  have hh := weyl_denominator (fun i => (z i : ℂ)) (fun i => Complex.ofReal_ne_zero.mpr (hz i))
  apply Complex.ofReal_injective
  push_cast
  exact hh

end FixedRank.Extraction
