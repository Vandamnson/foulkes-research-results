import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The eighth term of the exponential series absorbs the factor from
recording the extra coordinates. After clearing denominators the cost
is at most a constant times L^15, while the series term supplies L^16. -/
namespace FixedRank.LowerCost

private theorem eighth {L a w : ℕ}
    (hL : 120000 * Nat.factorial 8 * 10^8 * 60000^4 ≤ L)
    (ha : a ≤ 60000*L^3) (hw : w^2 ≤ a) :
    (a+w) * Nat.factorial 8 * (10*w)^8 ≤ (L^2)^8 := by
  have hw' := Nat.le_self_pow (by decide : 2 ≠ 0) w
  have hb : a+w ≤ 120000*L^3 := by clear hL; omega
  calc
    _ ≤ (120000*L^3) * Nat.factorial 8 * (10*w)^8 :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hb)
    _ = (120000*L^3 * Nat.factorial 8 * 10^8) * (w^2)^4 := by ring
    _ ≤ (120000*L^3 * Nat.factorial 8 * 10^8) * (60000*L^3)^4 :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (hw.trans ha) _)
    _ = (120000 * Nat.factorial 8 * 10^8 * 60000^4) * L^15 := by ring
    _ ≤ L * L^15 := Nat.mul_le_mul_right _ hL
    _ = _ := by ring

theorem extra_power : ∃ N : ℕ, ∀ L a w : ℕ, N ≤ L → a ≤ 60000*L^3 → w^2 ≤ a →
    ((a:ℝ)+w)^w ≤ Real.exp ((L:ℝ)^2/10) := by
  refine ⟨120000 * Nat.factorial 8 * 10^8 * 60000^4,?_⟩
  intro L a w hL ha hw
  by_cases hz : w = 0
  · rw [hz,pow_zero]
    exact Real.one_le_exp (by positivity)
  have hpos : 0 < (w:ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hz)
  have hb : (a:ℝ)+w ≤ Real.exp ((L:ℝ)^2/(10*w)) := by
    refine le_trans ?_ (Real.pow_div_factorial_le_exp _ (by positivity) 8)
    rw [le_div_iff₀ (by norm_num : (0:ℝ) < (Nat.factorial 8 : ℝ)),
      div_pow,le_div_iff₀ (by positivity : (0:ℝ) < (10*(w:ℝ))^8)]
    exact_mod_cast eighth hL ha hw
  refine (pow_le_pow_left₀ (by positivity) hb w).trans ?_
  rw [← Real.exp_nat_mul,Real.exp_le_exp,← mul_div_assoc,
    div_le_div_iff₀ (by positivity) (by norm_num)]
  exact le_of_eq (by ring)

end FixedRank.LowerCost
