import Concentration.Character
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Multiset

/-! Halving the weight of every marked letter keeps track of its
multiplicity in the character sum over multisets of fixed size. -/
namespace FixedRank.Concentration
open Finset

variable {ι : Type*} [DecidableEq ι]

def markedCount (P : Finset ι) (s : Multiset ι) : ℕ :=
  (s.filter (· ∈ P)).card

noncomputable def markedWeight (P : Finset ι) (w : ι → ℝ) (i : ι) : ℝ :=
  if i ∈ P then w i / 2 else w i


theorem mass_marked (P : Finset ι) (w : ι → ℝ) (s : Multiset ι) :
    mass w s = 2 ^ markedCount P s * mass (markedWeight P w) s := by
  have hc (v : ι → ℝ) (i : ι) (t : Multiset ι) :
      mass v (i ::ₘ t) = v i * mass v t := by simp [mass]
  induction s using Multiset.induction_on with
  | empty => simp [mass, markedCount]
  | cons i s ih =>
    rw [hc, hc, ih]
    by_cases hi : i ∈ P
    · have he : markedCount P (i ::ₘ s) = markedCount P s + 1 := by
        simp [markedCount, hi]
      rw [he, pow_succ, show markedWeight P w i = w i / 2 by simp [markedWeight, hi]]
      ring
    · have he : markedCount P (i ::ₘ s) = markedCount P s := by simp [markedCount, hi]
      rw [he, show markedWeight P w i = w i by simp [markedWeight, hi]]
      ring

theorem marked_mass_nonneg (P : Finset ι) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (s : Multiset ι) : 0 ≤ mass (markedWeight P w) s := by
  change 0 ≤ (s.map (markedWeight P w)).prod
  apply Multiset.prod_map_nonneg
  intro i _
  by_cases h : i ∈ P
  · rw [markedWeight, ite_eq_left h]
    exact div_nonneg (hw i) (by norm_num)
  · rw [markedWeight, ite_eq_right h]
    exact hw i

variable [Fintype ι]

theorem low_sum (P : Finset ι) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (a m : ℕ) :
    (∑ s : Sym ι a with markedCount P s.val ≤ m, mass w s.val) ≤
      2 ^ m * charSum (markedWeight P w) a := by
  let S := (univ : Finset (Sym ι a)).filter (fun s => markedCount P s.val ≤ m)
  change (∑ s ∈ S, mass w s.val) ≤ _
  calc
    (∑ s ∈ S, mass w s.val) ≤ ∑ s ∈ S, (2 : ℝ) ^ m * mass (markedWeight P w) s.val := by
      refine sum_le_sum fun s hs => ?_
      rw [mass_marked P w]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (mem_filter.mp hs).2)
        (marked_mass_nonneg P w hw s.val)
    _ = 2 ^ m * ∑ s ∈ S, mass (markedWeight P w) s.val := (mul_sum _ _ _).symm
    _ ≤ 2 ^ m * charSum (markedWeight P w) a := by
      apply mul_le_mul_of_nonneg_left _ (pow_nonneg (by norm_num) m)
      change (∑ s ∈ S, mass (markedWeight P w) s.val) ≤
        ∑ s : Sym ι a, mass (markedWeight P w) s.val
      exact sum_le_sum_of_subset_of_nonneg (subset_univ S)
        (fun s _ _ => marked_mass_nonneg P w hw s.val)

end FixedRank.Concentration
