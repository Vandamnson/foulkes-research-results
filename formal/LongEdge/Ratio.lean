import LongEdge.Tail
import TiltBridge.Ratio

namespace FixedRank.LongEdge
open Conditioned
noncomputable section

/-- Choose the loss for extending the alphabet before fixing the truncation point. -/
theorem ratio {ρ ε θ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) (he : 0 < ε)
    (hθ : 0 < θ) (hθ1 : θ < 1) :
    ∃ γ : ℝ, 0 < γ ∧ ∃ P A : ℕ, ∀ a b J : ℕ, A ≤ a → P ≤ J →
    (1+1)*(a:ℝ) ≤ ((J*a:ℕ):ℝ) → J*a ≤ b →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z < 1 → (∀ i, 0 < x i ∧ x i ≤ 1) → x 0 = 1 →
      x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 → x 2/x 1 ≤ ρ → x 1^a ≤ θ →
      ∃ w : ℝ, 0 < w ∧ w < 1 ∧
        prefactor a z x * z^(J*a) ≤ prefactor b w x * w^a * Real.exp (-γ*a) := by
  obtain ⟨c,hc,A,hA⟩ := TiltBridge.prefactor_bound hr hr1 he zero_lt_one le_rfl
  have hd : 0 < c/2 := by positivity
  obtain ⟨P,hP⟩ := extension hr1 hθ hθ1 hd
  refine ⟨c/2,hd,P,A,?_⟩
  intro a b J ha hj hm hb z x hz hz1 hx hx0 ht hq hu hrat hpow
  obtain ⟨w,hw,hw1,hw'⟩ := hA a (J*a) ha hm z x hz hz1 hx hx0 ht hq hu
  refine ⟨w,hw,hw1,hw'.trans ?_⟩
  have hp := hP a b J hj hb w x hw hw1 hx hx0 hrat hpow
  refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hp
    (pow_nonneg hw.le a)) (Real.exp_pos _).le).trans_eq ?_
  rw [show -(c/2)*(a:ℝ) = c/2*a + -c*a by ring,Real.exp_add]
  ring

theorem large_gap {T θ : ℝ} (hT : 0 < T) (hθ1 : θ < 1) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ q : ℝ, 0 < q → q^a ≤ θ →
      T ≤ (a:ℝ)*Real.sqrt a*(1-q) := by
  have hh := sub_pos.mpr hθ1
  obtain ⟨N,hN⟩ := exists_nat_gt ((T/(1-θ))^2)
  refine ⟨N,?_⟩
  intro a ha q hq hp
  have h : T/(1-θ) ≤ Real.sqrt a :=
    (Real.le_sqrt (by positivity) (Nat.cast_nonneg a)).mpr (hN.le.trans (Nat.cast_le.mpr ha))
  linarith only [(div_le_iff₀ hh).mp h,
    mul_le_mul_of_nonneg_right (deficit hq hp) (Real.sqrt_nonneg a)]

end
end FixedRank.LongEdge
