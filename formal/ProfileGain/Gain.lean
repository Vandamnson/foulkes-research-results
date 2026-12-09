import ProfileGain.Lower
import ProfileGain.Product

/-! An exponential gain from a quadratic total separation of the
paired indices. The constant is independent of the degree gap D. -/
namespace FixedRank.ProfileGain
open Finset Real
variable {q δ : ℝ} {a D : ℕ}

theorem profile_gain {ι : Type*} (s : Finset ι) (A E : ι → ℕ)
    (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a)
    (hA : ∀ i ∈ s, 0 < A i ∧ A i ≤ a ∧ A i + E i ≤ 2*a)
    (hδ : δ*(a:ℝ)^2 ≤ ∑ i ∈ s, (E i:ℝ)) :
    exp (δ * q^(4*a) * (min D a:ℕ) / 6) ≤ ∏ i ∈ s, ratio q (A i) D (E i) := by
  have hstep (i : ι) (hi : i ∈ s) : 0 ≤ increment q a D (E i) ∧
      increment q a D (E i) ≤ 1 :=
    increment_mem hq hu ha ((Nat.le_add_left _ _).trans (hA i hi).2.2)
  apply le_trans _ (product_gain s _ _ hstep (fun i hi =>
    ratio_lower hq hu (hA i hi).1 (hA i hi).2.1 (hA i hi).2.2))
  apply exp_le_exp.mpr
  unfold increment
  rw [← sum_div, ← sum_mul, ← mul_sum, div_div]
  apply (le_div_iff₀ (by positivity)).mpr
  linarith only [mul_le_mul_of_nonneg_right hδ
    (show 0 ≤ ((min D a:ℕ):ℝ)*q^(4*a) by positivity)]

theorem unit_separation {k m : ℕ} (E : ℕ → ℕ)
    (hm : m ≤ k) (he : ∀ i < m, E i = 2*i) :
    (m:ℝ)*((m:ℝ)-1) ≤ ∑ i ∈ range k, (E i:ℝ) := by
  have hsum : (∑ i ∈ range m, (E i:ℝ)) = ∑ i ∈ range m, 2*(i:ℝ) := by
    refine sum_congr rfl fun i hi => ?_
    rw [he i (mem_range.mp hi)]
    push_cast
    rfl
  apply le_trans _ (sum_le_sum_of_subset_of_nonneg (range_mono hm)
    (f := fun i => (E i:ℝ)) (fun i _ _ => Nat.cast_nonneg _))
  rw [hsum, ← mul_sum]
  cases m with
  | zero => simp
  | succ m =>
    have ht := congrArg (Nat.cast : ℕ → ℝ) (Finset.sum_range_id_mul_two (m+1))
    simp only [Nat.cast_sum, Nat.cast_mul, Nat.cast_ofNat, Nat.add_sub_cancel,
      Nat.cast_add_one] at ht
    rw [Nat.cast_add_one]
    linarith only [ht]

end FixedRank.ProfileGain
