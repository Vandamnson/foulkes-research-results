import Cycles.Mean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A pointwise lower bound on all letter weights transfers Fourier
decay from the uniform measure to the weighted probability measure. -/
namespace FixedRank.WeightedCycles
open Finset Cycles
noncomputable section
variable {ι : Type*} [Fintype ι]

def total (r : ι → ℝ) : ℝ := ∑ i, r i
def weighted (r : ι → ℝ) (w : ι → ℂ) (i : ι) : ℂ := (r i : ℂ) * w i
def mean (r : ι → ℝ) (w : ι → ℂ) : ℂ := (∑ i, weighted r w i) / (total r : ℂ)

theorem sum_mean {r : ι → ℝ} (hr : 0 < total r) (w : ι → ℂ) :
    (∑ i, weighted r w i) = mean r w * (total r : ℂ) := by
  rw [mean, div_mul_cancel₀ _ (Complex.ofReal_ne_zero.mpr hr.ne')]

theorem sum_bound {r : ι → ℝ} {w : ι → ℂ} {B : ℝ} (hr : ∀ i, 0 ≤ r i) (hw : ∀ i, ‖w i‖ ≤ B) :
    ‖∑ i, weighted r w i‖ ≤ total r * B := by
  apply (norm_sum_le _ _).trans
  rw [total, sum_mul]
  refine sum_le_sum fun i _ => ?_
  rw [weighted, norm_mul, Complex.norm_of_nonneg (hr i)]
  exact mul_le_mul_of_nonneg_left (hw i) (hr i)

theorem mean_bound {r : ι → ℝ} {w : ι → ℂ} {B : ℝ} (hr : ∀ i, 0 ≤ r i)
    (hp : 0 < total r) (hw : ∀ i, ‖w i‖ ≤ B) : ‖mean r w‖ ≤ B := by
  rw [mean, norm_div, Complex.norm_of_nonneg hp.le, div_le_iff₀ hp, mul_comm]
  exact sum_bound hr hw

theorem mean_displacement {r : ι → ℝ} {w : ι → ℂ} {B : ℝ} (hr : ∀ i, 0 ≤ r i)
    (hp : 0 < total r) (hw : ∀ i, ‖w i - 1‖ ≤ B) : ‖mean r w - 1‖ ≤ B := by
  have h : mean r w - 1 = mean r (fun i => w i - 1) := by
    have hn : (total r : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hp.ne'
    rw [mean, mean, div_sub_one hn]
    simp only [weighted, mul_sub, mul_one, sum_sub_distrib, total, Complex.ofReal_sum]
  rw [h]
  exact mean_bound hr hp hw

theorem deficit [Nonempty ι] {r : ι → ℝ} {w : ι → ℂ} {c t : ℝ} (hc : 0 ≤ c)
    (hr : ∀ i, c ≤ r i ∧ r i ≤ 1) (hp : 0 < total r) (hw : ∀ i, ‖w i‖ ≤ 1)
    (ht : 0 ≤ t) (h : ‖single w‖ ≤ 1 - t) : ‖mean r w‖ ≤ 1 - c*t := by
  let R := fun i => r i - c
  let N := (Fintype.card ι : ℝ)
  have hN : 0 ≤ N := Nat.cast_nonneg _
  have hs : total r ≤ N := by
    simpa only [total, N, sum_const, card_univ, nsmul_eq_mul, mul_one] using
      (sum_le_sum (s := univ) (fun i _ => (hr i).2))
  have hR : total R = total r - N*c := by
    simp only [total, R, N, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
  have hr' : ∀ i, 0 ≤ R i := fun i => sub_nonneg.mpr (hr i).1
  have he : (∑ i, weighted r w i) = (∑ i, weighted R w i) + (c:ℂ) * ∑ i, w i := by
    rw [mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    simp only [weighted, R, Complex.ofReal_sub]
    ring
  have he' : ‖(c:ℂ) * ∑ i, w i‖ ≤ c * (N * (1 - t)) := by
    rw [sum_single, norm_mul, norm_mul, Complex.norm_of_nonneg hc, Complex.norm_natCast]
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h hN) hc
  rw [mean, norm_div, Complex.norm_of_nonneg hp.le, div_le_iff₀ hp, he]
  apply (norm_add_le _ _).trans
  apply (add_le_add (sum_bound hr' hw) he').trans
  rw [hR]
  linarith only [mul_le_mul_of_nonneg_right hs (mul_nonneg hc ht)]

end
end FixedRank.WeightedCycles
