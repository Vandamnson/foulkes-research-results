import Arc.Bernoulli

/-! Normalizing the factors of the tilted product gives Bernoulli factors. -/
namespace FixedRank.Tilt
open Finset
noncomputable section

def prob (z : ℝ) : ℝ := z / (1 + z)

theorem prob_mem {z : ℝ} (hz : 0 ≤ z) : 0 ≤ prob z ∧ prob z ≤ 1 := by
  have hd : 0 < 1 + z := add_pos_of_pos_of_nonneg zero_lt_one hz
  exact ⟨div_nonneg hz hd.le, (div_le_one₀ hd).mpr (le_add_of_nonneg_left zero_le_one)⟩

theorem odds_factor {z : ℝ} (hz : 0 ≤ z) (w : ℂ) :
    1 + (z : ℂ) * w =
      ((1 + z : ℝ) : ℂ) * ((1 - (prob z : ℂ)) + (prob z : ℂ) * w) := by
  have hd : 0 < 1 + z := add_pos_of_pos_of_nonneg zero_lt_one hz
  have hm : (1 + z) * prob z = z := by
    rw [mul_comm, prob, div_mul_cancel₀ _ hd.ne']
  have hc : ((1 + z : ℝ) : ℂ) * (prob z : ℂ) = (z : ℂ) := by
    rw [← Complex.ofReal_mul, hm]
  rw [mul_add, mul_sub, mul_one, ← mul_assoc, hc, Complex.ofReal_add,
    Complex.ofReal_one, add_sub_cancel_right]

theorem odds_product (n : ℕ) (z f : ℕ → ℝ) (hz : ∀ i ∈ range n, 0 ≤ z i) :
    ‖∏ i ∈ range n, (1 + (z i : ℂ) * Complex.exp ((f i : ℂ) * Complex.I))‖ ≤
      (∏ i ∈ range n, (1 + z i)) *
        Real.exp (-(∑ i ∈ range n, prob (z i) * (1 - prob (z i)) * (1 - Real.cos (f i)))) := by
  have hn : 0 ≤ ∏ i ∈ range n, (1 + z i) :=
    prod_nonneg fun i hi => add_nonneg zero_le_one (hz i hi)
  have he : (∏ i ∈ range n, (1 + (z i : ℂ) * Complex.exp ((f i : ℂ) * Complex.I))) =
      ∏ i ∈ range n, ((1 + z i : ℝ) : ℂ) *
        ((1 - (prob (z i) : ℂ)) + (prob (z i) : ℂ) * Complex.exp ((f i : ℂ) * Complex.I)) :=
    prod_congr rfl fun i hi => odds_factor (hz i hi) _
  have hnorm : ‖∏ i ∈ range n, ((1 + z i : ℝ) : ℂ)‖ = ∏ i ∈ range n, (1 + z i) := by
    rw [Complex.norm_prod]
    exact prod_congr rfl fun i hi => Complex.norm_of_nonneg (add_nonneg zero_le_one (hz i hi))
  rw [he, prod_mul_distrib, Complex.norm_mul, hnorm]
  exact mul_le_mul_of_nonneg_left
    (Arc.product_bound (range n) (fun i => prob (z i)) f (fun i hi => prob_mem (hz i hi))) hn

end
end FixedRank.Tilt
