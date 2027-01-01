import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
# A bound on the area below the first k rows from paired logarithmic spread

Rows are numbered from zero. A rank-n diagram has at most a nonzero rows,
where a ≤ n. The estimate is numerical, with no plethysm hypotheses.
-/

noncomputable section
namespace FoulkesConcentration
open Finset Real

theorem chord {x u : ℝ} (h₀ : 0 ≤ x) (h₁ : x ≤ u) (hu : 0 < u) :
    exp x - 1 ≤ x * ((exp u - 1) / u) := by
  have hx : 0 ≤ x / u := div_nonneg h₀ hu.le
  have hy : 0 ≤ 1 - x / u := sub_nonneg.mpr ((div_le_one hu).mpr h₁)
  have h := convexOn_exp.2 (Set.mem_univ u) (Set.mem_univ (0 : ℝ))
    hx hy (by ring)
  simp only [smul_eq_mul, mul_zero, add_zero, div_mul_cancel₀ _ hu.ne', exp_zero] at h
  calc
    _ ≤ (x/u * exp u + (1-x/u)*1) - 1 := by linarith only [h]
    _ = _ := by ring

/-- Removing k of the largest summands controls the remaining exponential sum. -/
theorem exponential_tail {x : ℕ → ℝ} {a k : ℕ} {u : ℝ}
    (hd : Antitone x) (hn : ∀ i, 0 ≤ x i) (hu : 0 < u)
    (hs : ∑ i ∈ range a, x i ≤ ((k : ℝ) + 1) * u) :
    (∑ i ∈ Ico k a, (exp (x i) - 1)) ≤ ((k : ℝ) + 1) * (exp u - 1) := by
  have cap : ∀ i ∈ Ico k a, x i ≤ u := by
    intro i hi
    obtain ⟨hki, hia⟩ := mem_Ico.mp hi
    apply le_of_mul_le_mul_left _ (show 0 < (k : ℝ)+1 by positivity)
    calc
      _ = ∑ _j ∈ range (k+1), x i := by simp
      _ ≤ ∑ j ∈ range (k+1), x j := by
        refine sum_le_sum fun j hj => hd ?_
        have := mem_range.mp hj
        omega
      _ ≤ ∑ j ∈ range a, x j :=
        sum_le_sum_of_subset_of_nonneg (range_mono (by omega)) (fun j _ _ => hn j)
      _ ≤ _ := hs
  have sub : Ico k a ⊆ range a := fun _ hi => mem_range.mpr (mem_Ico.mp hi).2
  have hp : 0 ≤ (exp u - 1) / u :=
    div_nonneg (sub_nonneg.mpr (Real.one_le_exp_iff.mpr hu.le)) hu.le
  calc
    _ ≤ ∑ i ∈ Ico k a, x i * ((exp u - 1) / u) :=
      sum_le_sum (fun i hi => chord (hn i) (cap i hi) hu)
    _ = (∑ i ∈ Ico k a, x i) * ((exp u - 1) / u) := (sum_mul _ _ _).symm
    _ ≤ (((k : ℝ)+1) * u) * ((exp u - 1) / u) := by
      exact mul_le_mul_of_nonneg_right
        ((sum_le_sum_of_subset_of_nonneg sub (fun i _ _ => hn i)).trans hs) hp
    _ = _ := by field_simp

def cost (r : ℕ → ℕ) (n i : ℕ) : ℝ :=
  log (1 + ((r i - r (n-1-i) : ℕ) : ℝ) / n)

def spread (r : ℕ → ℕ) (n : ℕ) : ℝ :=
  ∑ i ∈ range (n/2), cost r n i

theorem cost_nonneg (r : ℕ → ℕ) (n i : ℕ) : 0 ≤ cost r n i :=
  Real.log_nonneg (by exact le_add_of_nonneg_right (by positivity))

theorem cost_antitone {r : ℕ → ℕ} (hr : Antitone r) (n : ℕ) : Antitone (cost r n) := by
  intro i j hij
  unfold cost
  apply Real.log_le_log (by positivity)
  apply add_le_add_right
  apply div_le_div_of_nonneg_right _ (by positivity)
  have h := hr hij
  have h' := hr (show n-1-j ≤ n-1-i by omega)
  exact Nat.cast_le.mpr (by omega)

theorem cost_sum {r : ℕ → ℕ} (hr : Antitone r) {a n : ℕ} :
    ∑ i ∈ range a, cost r n i ≤ spread r n := by
  unfold spread
  by_cases ha : a ≤ n/2
  · exact sum_le_sum_of_subset_of_nonneg (range_mono ha) (fun i _ _ => cost_nonneg r n i)
  · refine le_of_eq ?_
    rw [← sum_range_add_sum_Ico (cost r n) (le_of_not_ge ha)]
    have zero : ∑ i ∈ Ico (n/2) a, cost r n i = 0 := by
      refine sum_eq_zero fun i hi => ?_
      have hh := (mem_Ico.mp hi).1
      have h := hr (show n-1-i ≤ i by omega)
      simp [cost, Nat.sub_eq_zero_of_le h]
    rw [zero, add_zero]

theorem row_bound {r : ℕ → ℕ} (hr : Antitone r) {n : ℕ} (hn : 0 < n) (i : ℕ) :
    (r i : ℝ) ≤ r (n/2) + (n : ℝ) * (exp (cost r n i) - 1) := by
  have hn' : 0 < (n : ℝ) := by exact_mod_cast hn
  unfold cost
  rw [exp_log (by positivity), add_sub_cancel_left, mul_div_cancel₀ _ hn'.ne']
  have h : r i ≤ r (n/2) + (r i - r (n-1-i)) := by
    by_cases hi : n/2 ≤ i
    · have := hr hi
      omega
    · have := hr (show n/2 ≤ n-1-i by omega)
      omega
  exact_mod_cast h

/-- This is the row tail bound with u = (4D log a)/(k+1). -/
theorem tail_bound {r : ℕ → ℕ} (hr : Antitone r) {n a k : ℕ} (hn : 0 < n)
    (hk : k ≤ a) {u : ℝ} (hu : 0 < u) (hs : spread r n ≤ ((k : ℝ)+1)*u) :
    (∑ i ∈ Ico k a, (r i : ℝ)) ≤
      ((a : ℝ)-k)*r (n/2) + (n : ℝ)*((k : ℝ)+1)*(exp u - 1) := by
  have hh := exponential_tail (cost_antitone hr n) (cost_nonneg r n) hu
    ((cost_sum hr (a := a)).trans hs)
  calc
    _ ≤ ∑ i ∈ Ico k a, ((r (n/2) : ℝ) + (n : ℝ) * (exp (cost r n i) - 1)) :=
      sum_le_sum (fun i _ => row_bound hr hn i)
    _ = ((a : ℝ)-k)*r (n/2) + (n : ℝ) *
        ∑ i ∈ Ico k a, (exp (cost r n i) - 1) := by
      rw [sum_add_distrib, ← mul_sum, sum_const, nsmul_eq_mul, Nat.card_Ico, Nat.cast_sub hk]
    _ ≤ _ := by
      rw [mul_assoc (n : ℝ) ((k : ℝ)+1)]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_left hh (by positivity))

end FoulkesConcentration
end

#print axioms FoulkesConcentration.exponential_tail
#print axioms FoulkesConcentration.tail_bound
