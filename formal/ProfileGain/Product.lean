import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith

/-! Lower bounds on a product from the total mass of its relative increments. -/
namespace FixedRank.ProfileGain
open Finset

theorem product_gain {ι : Type*} (s : Finset ι) (r x : ι → ℝ)
    (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) (hr : ∀ i ∈ s, 1 + x i ≤ r i) :
    Real.exp ((∑ i ∈ s, x i) / 2) ≤ ∏ i ∈ s, r i := by
  rw [Finset.sum_div, Real.exp_sum]
  refine prod_le_prod₀ (fun _ _ => (Real.exp_pos _).le) fun i hi => ?_
  obtain ⟨h0, h1⟩ := hx i hi
  have ht : x i / 2 < 1 := by linarith
  calc
    Real.exp (x i / 2) ≤ 1 / (1 - x i / 2) :=
      Real.exp_bound_div_one_sub_of_interval (by linarith) ht
    _ ≤ 1 + x i := by
      apply (div_le_iff₀ (sub_pos.mpr ht)).mpr
      nlinarith only [mul_nonneg h0 (sub_nonneg.mpr h1)]
    _ ≤ r i := hr i hi

theorem sum_mass {ι : Type*} {s t : Finset ι} (x : ι → ℝ) {δ : ℝ} {m : ℕ}
    (hδ : 0 ≤ δ) (hst : t ⊆ s) (hm : m ≤ t.card)
    (ht : ∀ i ∈ t, δ ≤ x i) (hs : ∀ i ∈ s, i ∉ t → 0 ≤ x i) :
    (m : ℝ) * δ ≤ ∑ i ∈ s, x i := by
  calc
    (m : ℝ) * δ ≤ (t.card : ℝ) * δ :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast hm) hδ
    _ = ∑ _i ∈ t, δ := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ t, x i := sum_le_sum ht
    _ ≤ ∑ i ∈ s, x i := sum_le_sum_of_subset_of_nonneg hst hs

theorem sum_mass_filter {ι : Type*} (s : Finset ι) (x : ι → ℝ) {δ : ℝ} {m : ℕ}
    (hδ : 0 ≤ δ) (hm : m ≤ (s.filter (fun i => δ ≤ x i)).card)
    (hs : ∀ i ∈ s, 0 ≤ x i) : (m : ℝ) * δ ≤ ∑ i ∈ s, x i :=
  sum_mass x hδ (filter_subset _ _) hm (fun _ hi => (mem_filter.mp hi).2)
    (fun i hi _ => hs i hi)

end FixedRank.ProfileGain
