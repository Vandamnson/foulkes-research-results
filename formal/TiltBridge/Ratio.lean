import BinaryTilt.Uniform
import TiltBridge.Identity

/-! A change in the count radius only. The row radii agree on both sides. -/
namespace FixedRank.TiltBridge
open BinaryTilt Conditioned
noncomputable section

theorem prefactor_bound {ρ ε κ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) (he : 0 < ε)
    (hk : 0 < κ) (hk1 : κ ≤ 1) :
    ∃ c : ℝ, 0 < c ∧ ∃ A : ℕ, ∀ a b : ℕ, A ≤ a → (1+κ)*a ≤ (b:ℝ) →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z < 1 → (∀ i, 0 < x i ∧ x i ≤ 1) → x 0 = 1 →
      x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
      ∃ w : ℝ, 0 < w ∧ w < 1 ∧
        prefactor a z x * z^b ≤ prefactor b w x * w^a * Real.exp (-c*a) := by
  obtain ⟨c,hc,A,h⟩ := BinaryTilt.uniform hr hr1 he hk hk1
  refine ⟨c,hc,A+1,?_⟩
  intro a b ha hb z x hz hz1 hx hx0 ht hq hu
  have ha0 : 0 < a := by omega
  have hd : (a:ℝ) + κ*a ≤ (b:ℝ) := by linarith only [hb]
  have hab : a ≤ b := Nat.cast_le (α:=ℝ) |>.mp
    ((le_add_of_nonneg_right (mul_nonneg hk.le (Nat.cast_nonneg a))).trans hd)
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hab
  obtain ⟨hp,hp1⟩ := ratio_bounds (hx 1).1 ha0 d
  have hw := mul_pos hp hz
  have hw1 := (mul_le_of_le_one_left hz.le hp1).trans_lt hz1
  refine ⟨_,hw,hw1,?_⟩
  have hs := h (x 1) z (hx 1).1 (hx 1).2 hz.le hz1 (shells z (x 2))
    (envelope hz hz1 (hx 2).1 (hx 2).2 ht) (by simpa [shells] using hu)
    a d (a+d) (by omega) (by omega)
    (hq.trans (pow_le_pow_of_le_one (hx 1).1.le (hx 1).2 (Nat.le_succ _)))
    (by push_cast at hd; linarith only [hd])
  have hv : (fun j => ratio (x 1) a d * shells z (x 2) j) =
      shells (ratio (x 1) a d*z) (x 2) := by funext j; simp only [shells,mul_assoc]
  rw [hv, identity le_rfl hw hw1 hx hx0, identity hab hz hz1 hx hx0] at hs
  have hf := prefactor_pos a hz hz1 hx
  have hg := prefactor_pos (a+d) hw hw1 hx
  field_simp at hs
  rw [mul_comm (prefactor a z x), neg_mul]
  exact hs

end
end FixedRank.TiltBridge
