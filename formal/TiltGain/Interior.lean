import TiltGain.Gain
import Decay.Scale

/-! If all the normalized monomial weights exceed a fixed positive
constant, the exponent gain holds uniformly throughout a bounded range
of degree ratios. -/
namespace FixedRank.TiltGain
open Finset Extraction Concentration Decay
noncomputable section
variable {d a b : ℕ} {x : Fin (d+2) → ℝ}

theorem weight_lower (hd : 1 ≤ d) (ha : d+2 ≤ a) {c : ℝ} (hc : 0 ≤ c)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (h : ∀ i, c ≤ x i ^ a) :
    c^(d+2) * (a:ℝ)^2 ≤ (factor d:ℝ)^2 * weightSum a x := by
  have hw (v : Letters d a) : c^(d+2) ≤ basisWeight x v := by
    rw [← Fintype.card_fin (d+2), ← Finset.card_univ, ← Finset.prod_const]
    refine prod_le_prod₀ (fun _ _ => hc) fun i _ => (h i).trans ?_
    apply pow_le_pow_of_le_one (hx i).1 (hx i).2
    exact (slot_le_mass (expandLetter v) i).trans_eq (expandLetter_mass v)
  have hm : (Fintype.card (Letters d a):ℝ) * c^(d+2) ≤ weightSum a x := by
    simpa only [sum_const, card_univ, nsmul_eq_mul, weightSum] using
      (sum_le_sum (s := univ) fun v _ => hw v)
  have hc' : a^2 ≤ (factor d)^2 * Fintype.card (Letters d a) := by
    have he := Nat.pow_le_pow_left ((Nat.le_succ a).trans (width_cover ha)) 2
    rw [mul_pow] at he
    exact he.trans (Nat.mul_le_mul_left _ (letters_quadratic hd ha))
  have hg : (a:ℝ)^2 ≤ (factor d:ℝ)^2 * Fintype.card (Letters d a) := by exact_mod_cast hc'
  calc
    _ ≤ c^(d+2) * ((factor d:ℝ)^2 * Fintype.card (Letters d a)) :=
      mul_le_mul_of_nonneg_left hg (pow_nonneg hc _)
    _ = (factor d:ℝ)^2 * ((Fintype.card (Letters d a):ℝ) * c^(d+2)) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hm (sq_nonneg _)

theorem interior_gain (d A : ℕ) (hd : 1 ≤ d) {c : ℝ} (hc : 0 < c) :
    ∃ k : ℝ, 0 < k ∧ ∀ a b : ℕ, d+2 ≤ a → a ≤ b → b ≤ A*a →
      ∀ x : Fin (d+2) → ℝ, (∀ i, 0 ≤ x i ∧ x i ≤ 1) → (∀ i, c ≤ x i ^ a) →
      (k * a)^(b-a) * H a b x ≤ H b a x := by
  let Q := (factor d:ℝ)^2 * Real.exp ((d:ℝ)+1) * ((A:ℝ)+1)
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  have hQ : 0 < Q := by unfold Q; positivity
  let k := c^(d+2) / Q
  have hk : 0 < k := div_pos (pow_pos hc _) hQ
  refine ⟨k,hk,?_⟩
  intro a b ha hab hb x hx h
  apply gain hx hab (by positivity)
  apply le_of_mul_le_mul_left _ (pow_pos hf 2)
  have hb' : (b:ℝ) ≤ ((A:ℝ)+1)*a := by
    exact_mod_cast hb.trans (Nat.mul_le_mul_right _ (Nat.le_succ A))
  calc
    _ ≤ (factor d:ℝ)^2 * (k * a * Real.exp ((d:ℝ)+1) * (((A:ℝ)+1)*a)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hb' (by positivity)) (sq_nonneg _)
    _ = (k * Q) * (a:ℝ)^2 := by unfold Q; ring
    _ = c^(d+2) * (a:ℝ)^2 := by rw [show k * Q = _ from div_mul_cancel₀ _ hQ.ne']
    _ ≤ _ := weight_lower hd ha hc.le hx h

end
end FixedRank.TiltGain
