import TiltMean.Differential
import TiltMean.Order
import TiltGain.Gain

/-! An exact one-letter tilt for every strictly positive vector of means.
A common translation of the dual variables normalizes the largest radius. -/
namespace FixedRank.TiltMean
open Finset Saddle Concentration TiltGain
noncomputable section
variable {n g : ℕ}

def counts (v : Sym (Fin n) g) (i : Fin n) : ℝ := v.val.count i

theorem counts_sum (v : Sym (Fin n) g) : ∑ i, counts v i = g := by
  unfold counts
  rw [← Nat.cast_sum, Multiset.sum_count_eq_card (fun i _ => mem_univ i), v.property]

theorem counts_vertex (i : Fin n) :
    ∃ v : Sym (Fin n) g, ∀ j, counts v j = if j = i then (g:ℝ) else 0 := by
  refine ⟨⟨Multiset.replicate g i, Multiset.card_replicate _ _⟩, ?_⟩
  intro j
  by_cases h : j = i
  · subst j
    simp [counts]
  · simp [counts, Multiset.count_replicate, h, Ne.symm h]

theorem translated_mass (t : Fin n → ℝ) (u : ℝ) (v : Sym (Fin n) g) :
    Concentration.mass (fun i => Real.exp (u - t i)) v.val =
      Real.exp (u * g) * Real.exp (-cost counts t v) := by
  rw [mass_eq_prod_pow_count, ← Real.exp_add]
  simp_rw [← Real.exp_nat_mul]
  rw [← Real.exp_sum]
  congr 1
  change (∑ i, counts v i * (u - t i)) = u * ↑g + -∑ i, counts v i * t i
  simp_rw [mul_sub]
  rw [sum_sub_distrib, ← sum_mul, counts_sum, mul_comm, sub_eq_add_neg]

theorem calibrated [Nonempty (Fin n)] (w : Fin n → ℝ) (hw : ∀ i, 0 < w i)
    (htot : ∑ i, w i = g) :
    ∃ x : Fin n → ℝ, (∀ i, 0 < x i ∧ x i ≤ 1) ∧ (∃ j, x j = 1) ∧
      ∀ i, marked x g i = w i * charSum x g := by
  obtain ⟨t, ht⟩ := minimum (counts (n := n) (g := g)) w g counts_sum hw htot counts_vertex
  obtain ⟨j, _, hj⟩ := exists_min_image univ t univ_nonempty
  let x := fun i => Real.exp (t j - t i)
  refine ⟨x, fun i => ⟨Real.exp_pos _, Real.exp_le_one_iff.mpr
    (sub_nonpos.mpr (hj i (mem_univ i)))⟩, ⟨j, ?_⟩, ?_⟩
  · simp [x]
  intro i
  have hb := balance counts w t ht i
  unfold marked charSum x
  simp_rw [translated_mass]
  simp_rw [← mul_assoc, mul_comm (_ : ℝ) (Real.exp (t j * g)), mul_assoc]
  rw [← mul_sum, ← mul_sum, mul_left_comm (w i)]
  exact congrArg (Real.exp (t j * g) * ·) hb

theorem ordered {x w : Fin n → ℝ} (hg : 0 < g) (hw : Antitone w)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) {j : Fin n} (hj : x j = 1)
    (hm : ∀ i, marked x g i = w i * charSum x g) : Antitone x := by
  have h0 := fun i => (hx i).1.le
  intro i k hik
  by_contra! h
  have hl := marked_strict h0 hj h hg
  rw [hm, hm] at hl
  exact (mul_le_mul_of_nonneg_right (hw hik) (char_nonneg h0 g)).not_gt hl

theorem interior {w : Fin (n+1) → ℝ} (hg : 0 < g) (hw : Antitone w)
    (htot : ∑ i, w i = g) {δ : ℝ} (hδ : 0 < δ) (h : ∀ i, δ * g ≤ w i) :
    ∃ x : Fin (n+1) → ℝ, Antitone x ∧ x 0 = 1 ∧
      (∀ i, 0 < x i ∧ x i ≤ 1) ∧ (∀ i, Real.exp (-(1 / δ)) ≤ x i ^ g) ∧
      ∀ i, marked x g i = w i * charSum x g := by
  obtain ⟨x,hx,⟨j,hj⟩,hm⟩ :=
    calibrated w (fun i => (mul_pos hδ (Nat.cast_pos.mpr hg)).trans_le (h i)) htot
  have hanti := ordered hg hw hx hj hm
  have h0 := fun i => (hx i).1.le
  refine ⟨x,hanti,le_antisymm (hx 0).2 (hj ▸ hanti (Fin.zero_le j)),hx,?_,hm⟩
  intro i
  apply radius_lower h0 hj hg hδ (hx i).2
  rw [hm]
  exact mul_le_mul_of_nonneg_right (h i) (char_nonneg h0 g)

end
end FixedRank.TiltMean
