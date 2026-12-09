import Cycles.Mean
import Mathlib.Tactic.Linarith

/-! A uniformly separated family of pairs forces a deficit in the
single-letter Fourier transform. Each endpoint map is injective, but the
two images may overlap. -/
namespace FixedRank.Decay
open Finset Cycles
open scoped ComplexConjugate
noncomputable section
variable {ι β : Type*} [Fintype ι] [Nonempty ι] [Fintype β]

theorem single_variance (w : ι → ℂ) (hw : ∀ i, ‖w i‖ = 1) :
    (∑ i, ‖w i - single w‖ ^ 2) = (Fintype.card ι : ℝ) * (1 - ‖single w‖ ^ 2) := by
  have hcross : (∑ i, (w i * conj (single w)).re) =
      (Fintype.card ι : ℝ) * ‖single w‖ ^ 2 := by
    rw [← Complex.re_sum, ← sum_mul, sum_single, mul_assoc, Complex.mul_conj,
      Complex.normSq_eq_norm_sq, ← Complex.ofReal_natCast, ← Complex.ofReal_mul, Complex.ofReal_re]
  have hpoint (i : ι) : ‖w i - single w‖ ^ 2 =
      1 + ‖single w‖ ^ 2 - 2 * (w i * conj (single w)).re := by
    rw [Complex.sq_norm, Complex.normSq_sub, Complex.normSq_eq_norm_sq (w i),
      Complex.normSq_eq_norm_sq (single w), hw, one_pow]
  simp_rw [hpoint]
  rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum, hcross]
  ring

omit [Nonempty ι] in
private theorem embedding_le (V : ι → ℝ) (hV : ∀ i, 0 ≤ V i) (e : β ↪ ι) :
    (∑ i, V (e i)) ≤ ∑ j, V j := by
  calc
    _ = ∑ j ∈ univ.map e, V j := (sum_map univ e V).symm
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _) fun j _ _ => hV j

theorem pair_deficit (w : ι → ℂ) (hw : ∀ i, ‖w i‖ = 1) (e f : β ↪ ι) (u : ℂ)
    (hu : ∀ i, w (e i) = u * w (f i)) :
    (Fintype.card β : ℝ) * ‖u - 1‖ ^ 2 ≤
      8 * (Fintype.card ι : ℝ) * (1 - ‖single w‖) := by
  let V (i : ι) := ‖w i - single w‖ ^ 2
  have hV (i : ι) : 0 ≤ V i := sq_nonneg _
  have hpair (i : β) : ‖u - 1‖ ^ 2 ≤ 2 * (V (e i) + V (f i)) := by
    have he : w (e i) - w (f i) = (u - 1) * w (f i) := by rw [hu, sub_mul, one_mul]
    have ht := norm_sub_le_norm_sub_add_norm_sub (w (e i)) (single w) (w (f i))
    rw [he, norm_mul, hw, mul_one, norm_sub_rev (single w) (w (f i))] at ht
    have hs := pow_le_pow_left₀ (norm_nonneg _) ht 2
    dsimp only [V]
    linarith only [hs, sq_nonneg (‖w (e i) - single w‖ - ‖w (f i) - single w‖)]
  have hsum := sum_le_sum (s := univ) (fun i _ => hpair i)
  rw [sum_const, card_univ, nsmul_eq_mul, ← mul_sum, sum_add_distrib] at hsum
  have heq : (∑ i, V i) = (Fintype.card ι : ℝ) * (1 - ‖single w‖ ^ 2) :=
    single_variance w hw
  calc
    _ ≤ 2 * ((∑ i, V i) + ∑ i, V i) :=
      hsum.trans (mul_le_mul_of_nonneg_left (add_le_add (embedding_le V hV e)
        (embedding_le V hV f)) zero_le_two)
    _ = 4 * (Fintype.card ι : ℝ) * (1 - ‖single w‖ ^ 2) := by rw [heq]; ring
    _ ≤ _ := by
      have h := mul_nonneg (Nat.cast_nonneg (Fintype.card ι) : (0 : ℝ) ≤ Fintype.card ι)
        (sq_nonneg (1 - ‖single w‖))
      linarith only [h]

end
end FixedRank.Decay
