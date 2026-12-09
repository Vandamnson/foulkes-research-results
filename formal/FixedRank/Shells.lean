import FixedRank.Contraction
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.Normed.Group.InfiniteSum
import Mathlib.Tactic.Linarith

/-! Weighted shell comparison in fixed-comparable.tex §9. The constants and
cutoff are independent of the finite set. Input estimates are given at
individual points of a shell before summing over the rounding fibers. -/

namespace FixedRank
open Finset

set_option maxHeartbeats 800000 in
/-- The estimate holds for arbitrary finite subsets past the cutoff. -/
theorem polynomial_tail (k : ℕ) {r c : ℝ} (hr : ‖r‖ < 1) (hc : 0 < c) :
    ∃ L : ℕ, ∀ S : Finset ℕ, (∀ n ∈ S, L ≤ n) →
      (∑ n ∈ S, (n : ℝ)^k * r^n) < c := by
  have hs : Summable (fun n : ℕ => (n : ℝ)^k * r^n) :=
    summable_pow_mul_geometric_of_norm_lt_one (r := r) k hr
  obtain ⟨U,hU⟩ := summable_iff_vanishing_norm.mp hs c hc
  refine ⟨U.sup id + 1, fun S hS => ?_⟩
  have hdis : Disjoint S U := by
    apply Finset.disjoint_left.mpr
    intro n hn hu
    have hlo := hS n hn
    have hhi : n ≤ U.sup id := Finset.le_sup (f := id) hu
    omega
  exact lt_of_le_of_lt (le_abs_self _) (by simpa [Real.norm_eq_abs] using hU S hdis)

variable {ι : Type*} [Fintype ι]

/-- Sum a pointwise estimate after contraction. Rounding can be an arbitrary
function as long as its images are central and its error lies in the box. -/
theorem shell_sum (S U : Finset (ι → ℤ)) (w₀ : ι → ℤ)
    (f : (ι → ℤ) → (ι → ℤ)) (q C : ℕ) (cost weight : (ι → ℤ) → ℝ) (D : ℝ)
    (hf : ∀ w ∈ S, f w ∈ U)
    (he : ∀ w ∈ S, ∀ i,
      -((q : ℤ) * C) ≤ (w i - w₀ i) - (q : ℤ) * (f w i - w₀ i) ∧
      (w i - w₀ i) - (q : ℤ) * (f w i - w₀ i) ≤ (q : ℤ) * C)
    (hd : 0 ≤ D) (hw : ∀ y ∈ U, 0 ≤ weight y)
    (hp : ∀ w ∈ S, cost w ≤ D * weight (f w)) :
    ∑ w ∈ S, cost w ≤ ((2 * (q * C) + 1 : ℕ) : ℝ) ^ Fintype.card ι * D *
      ∑ y ∈ U, weight y := by
  classical
  rw [← sum_fiberwise_of_maps_to hf cost, Finset.mul_sum]
  refine sum_le_sum fun y hy => ?_
  let fiber := S.filter (fun w => f w = y)
  have hcard : fiber.card ≤ (2 * (q * C) + 1) ^ Fintype.card ι := by
    apply contraction_preimage_bound fiber w₀ y q C
    intro w hw' i
    obtain ⟨hwS, hwy⟩ := mem_filter.mp hw'
    rw [← hwy]
    exact he w hwS i
  have hreal : (fiber.card : ℝ) ≤ ((2 * (q * C) + 1 : ℕ) : ℝ) ^ Fintype.card ι := by
    exact_mod_cast hcard
  calc
    _ ≤ ∑ _w ∈ fiber, D * weight y := by
      refine sum_le_sum fun w hw' => ?_
      obtain ⟨hwS,hwy⟩ := mem_filter.mp hw'
      rw [← hwy]
      exact hp w hwS
    _ = (fiber.card : ℝ) * (D * weight y) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ _ := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_right hreal (mul_nonneg hd (hw y hy))

/-- A fixed cutoff works for every finite collection of outer shells, provided
their total costs at each radius satisfy the stated geometric majorant. -/
theorem central_dominates (k : ℕ) {r c : ℝ} (hr : ‖r‖ < 1) (hc : 0 < c) :
    ∃ L : ℕ, ∀ (S : Finset ℕ) (cost : ℕ → ℝ) (W central middle : ℝ),
      (∀ q ∈ S, L ≤ q) → 0 ≤ W → c * W ≤ central → 0 ≤ middle →
      (∀ q ∈ S, cost q ≤ (q : ℝ)^k * r^q * W) →
      (c/2) * W ≤ central + middle - ∑ q ∈ S, cost q := by
  obtain ⟨L,hL⟩ := polynomial_tail k hr (half_pos hc)
  refine ⟨L, ?_⟩
  intro S cost W central middle hS hW hcentral hmiddle hcost
  have ht : (∑ n ∈ S, cost n) ≤ c/2 * W := by
    apply le_trans (sum_le_sum hcost)
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (hL S hS).le hW
  linarith

end FixedRank
