import Separated.Framework
import TiltIntegral.Regular

/-! The target mean of one letter is the shape divided by the outer
count. Matching these means gives the same radii for both characters. -/
namespace FixedRank.Separated
open Finset Decay Weighted TiltIntegral
noncomputable section
variable {d a b : ℕ}

theorem prepare {l : Shape (d+1)} (hl : IsShape a b l)
    (ha : d+2 ≤ a) (hab : a < b) {δ ε : ℝ} (hδ : 0 < δ) (he : 0 < ε)
    (hint : ∀ i, δ * a * b ≤ (l i:ℝ))
    (hgap : ∀ i j, i < j → (2 * (factor d:ℝ) / ε) * a * Real.sqrt b ≤
      (l i:ℝ) - l j) :
    ∃ x w : Fin (d+2) → ℝ, (∀ i, 0 < x i ∧ x i ≤ 1) ∧ StrictAnti x ∧
      (∀ i, Real.exp (-(1/δ)) ≤ x i^a) ∧ Calibrated a x w ∧
      (∀ i, (b:ℝ)*w i = (l i:ℝ)) ∧ Gap x (scale d b a) ε := by
  let w := fun i => (l i:ℝ) / b
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have hb : 0 < (b:ℝ) := Nat.cast_pos.mpr (by omega)
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  have ht : ∑ i, w i = a := by
    unfold w
    rw [← sum_div, ← Nat.cast_sum, hl.2, Nat.cast_mul, mul_div_cancel_right₀ _ hb.ne']
  have hw : Antitone w := fun _ _ hij =>
    div_le_div_of_nonneg_right (Nat.cast_le.mpr (hl.1 hij)) hb.le
  have hi : ∀ i, δ * a ≤ w i := fun i => (le_div_iff₀ hb).mpr (hint i)
  obtain ⟨x,_,hx0,hx,hp,hm⟩ := TiltMean.interior (by omega) hw ht hδ hi
  have hc : Calibrated a x w :=
    ⟨fun i => (mul_pos hδ ha0).le.trans (hi i),ht,hm⟩
  have hwl (i) : (b:ℝ)*w i = (l i:ℝ) := mul_div_cancel₀ _ hb.ne'
  have hstrict : StrictAnti l := by
    intro i j hij
    have h := lt_of_lt_of_le (by positivity) (hgap i j hij)
    exact_mod_cast sub_pos.mp h
  have hrows (i j) (hij : i < j) : 2 * (factor d:ℝ) * a * Real.sqrt b ≤
      ε * ((l i:ℝ)-l j) := by
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left (hgap i j hij) he.le)
    field_simp
  have h := rows_gap (by omega) ha he hx hx0 hc hwl hstrict hrows
  exact ⟨x,w,hx,h.2,hp,hc,hwl,h.1⟩

theorem strict_transfer {s t X Y H J C M k F : ℝ} {r : ℕ}
    (hs : 0 < s) (ht : 0 < t) (hf : 0 < F) (hc : 0 < C) (hm : 0 < M) (hh : 0 < H)
    (hscale : t ≤ F*s) (hsrc : X*s^r ≤ C*H) (htgt : M*J ≤ Y*t^r)
    (hgain : k * H ≤ J) (hk : C * F^r < M*k) : X < Y := by
  apply (mul_lt_mul_iff_left₀ (pow_pos ht r)).mp
  have h1 : X ≤ C*H / s^r := (le_div_iff₀ (pow_pos hs r)).mpr hsrc
  calc
    _ ≤ (C*H/s^r) * (F*s)^r := mul_le_mul h1 (pow_le_pow_left₀ ht.le hscale r)
      (pow_pos ht _).le (by positivity)
    _ = C * F^r * H := by rw [mul_pow]; field_simp
    _ < M*k*H := mul_lt_mul_of_pos_right hk hh
    _ ≤ M*J := by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left hgain hm.le
    _ ≤ _ := htgt

theorem eventual_gain (C M k F : ℝ) (r : ℕ) (hm : 0 < M) (hk : 0 < k) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → C*F^r < M*(k*a)^(b-a) := by
  obtain ⟨N,hN⟩ := exists_nat_gt (max (1/k) (C * F^r / M / k))
  refine ⟨N,?_⟩
  intro a b ha hab
  have h := hN.trans_le (Nat.cast_le.mpr ha)
  have h1 := (div_lt_iff₀ hk).mp ((le_max_left _ _).trans_lt h)
  have h2 := (div_lt_iff₀ hm).mp ((div_lt_iff₀ hk).mp ((le_max_right _ _).trans_lt h))
  rw [mul_comm (a:ℝ) k] at h1 h2
  rw [mul_comm _ M] at h2
  exact h2.trans_le (mul_le_mul_of_nonneg_left (le_self_pow₀ h1.le (by omega : b-a ≠ 0)) hm.le)

end
end FixedRank.Separated
