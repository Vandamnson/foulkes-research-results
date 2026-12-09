import BinaryTilt.Product
import BinaryTilt.Separation

/-! Uniform exponential saving for separated degrees. No fixed upper
bound on the ratio of degrees is needed in this product comparison. -/
namespace FixedRank.BinaryTilt
open Tilt
noncomputable section

def rate (ε κ : ℝ) := ε^2*κ/(1+ε^2*κ)*ε^2*ε^2/2

theorem saving_lower {q v ε κ : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (he : 0 < ε)
    (hk : 0 < κ) (hk1 : κ ≤ 1) {a d : ℕ} (ha : 0 < a) (hqa : ε ≤ q^a)
    (hd : κ*a ≤ (d:ℝ)) (hv : ε ≤ v) :
    rate ε κ * a ≤ saving q v a d := by
  have hx := separation hq hq1 he hk hk1 ha hqa hd
  have hy : (a:ℝ)*ε^2 ≤ br (q^2) a := by
    have h := br_floor (pow_pos hq 2) (pow_le_one₀ hq.le hq1) (le_refl a)
    rw [← pow_mul, Nat.mul_comm 2 a, pow_mul] at h
    exact (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ he.le hqa 2) (Nat.cast_nonneg _)).trans h
  have hx' : 0 ≤ 1-ratio q a d := sub_nonneg.mpr (ratio_bounds hq ha d).2
  unfold rate saving
  calc
    _ = ε^2*κ/(1+ε^2*κ)*ε^2*((a:ℝ)*ε^2)/2 := by ring
    _ ≤ _ := div_le_div_of_nonneg_right (mul_le_mul
      (mul_le_mul hx (pow_le_pow_left₀ he.le hv 2) (sq_nonneg _) hx') hy (by positivity)
      (mul_nonneg hx' (sq_nonneg _))) (by norm_num)

theorem uniform {ρ ε κ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) (he : 0 < ε)
    (hk : 0 < κ) (hk1 : κ ≤ 1) :
    ∃ c : ℝ, 0 < c ∧ ∃ A : ℕ, ∀ q z : ℝ, 0 < q → q ≤ 1 → 0 ≤ z → z < 1 →
      ∀ u : ℕ → ℝ, (∀ j, 0 ≤ u j ∧ u j ≤ ρ ∧ u j ≤ ρ^j) → ε ≤ u 0 →
      ∀ a d N : ℕ, A ≤ a → 0 < N → ε ≤ q^a → κ*a ≤ (d:ℝ) →
      z^(a+d) * product q (ratio q a d*z) (fun j => ratio q a d*u j) (a+d) N ≤
        (ratio q a d*z)^a * product q z u a N * Real.exp (-c*a) := by
  obtain ⟨K,_,h⟩ := product_comparison hr hr1
  have hc : 0 < rate ε κ / 2 := by unfold rate; positivity
  obtain ⟨A,hA⟩ := exists_nat_gt (K/(rate ε κ / 2))
  refine ⟨_,hc,A+1,?_⟩
  intro q z hq hq1 hz hz1 u hu he' a d N ha hN hqa hd
  have ha' : 0 < a := by omega
  refine (h q z hq hq1 hz hz1 u hu a d N ha' hN).trans ?_
  have hl : 0 < line q z (a+1) := by rw [← exp_cost hq hq1 hz hz1]; exact Real.exp_pos _
  have hp := (ratio_bounds hq ha' d).1
  apply mul_le_mul_of_nonneg_left _ (mul_nonneg (pow_nonneg (mul_nonneg hp.le hz) _)
    (mul_nonneg hl.le (Real.exp_pos _).le))
  apply Real.exp_le_exp.mpr
  have ht := (div_lt_iff₀ hc).mp (hA.trans_le (Nat.cast_le.mpr (show A ≤ a by omega)))
  linarith only [saving_lower hq hq1 he hk hk1 ha' hqa hd he', ht]

end
end FixedRank.BinaryTilt
