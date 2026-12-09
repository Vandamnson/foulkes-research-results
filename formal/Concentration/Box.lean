import Bulk.Box
import Mathlib.Tactic.Positivity

/-! A geometric majorant for all transverse letters in fixed rank.
Splitting its exponent in half gives a uniform bound on the tail. -/
namespace FixedRank.Concentration
open Finset

theorem geometric_line {p : ℝ} (hp : 0 ≤ p) (hl : p < 1) (n : ℕ) :
    (∑ j ∈ range n, p^j) ≤ 1/(1-p) := by
  have h (k : ℕ) : (∑ j ∈ range k, p^j)*(1-p) = 1-p^k := by
    induction k with
    | zero => simp
    | succ k ih => rw [sum_range_succ, add_mul, ih, pow_succ]; ring
  apply (le_div_iff₀ (sub_pos.mpr hl)).mpr
  rw [h]
  linarith only [pow_nonneg hp n]

theorem geometric_box {d : ℕ} {p : ℝ} (hp : 0 ≤ p) (hl : p < 1) (s : Finset (Fin d → ℕ)) :
    (∑ t ∈ s, p^(∑ j, t j)) ≤ (1/(1-p))^d := by
  obtain ⟨N, hN⟩ : ∃ N : ℕ, ∀ t ∈ s, ∑ j, t j ≤ N :=
    ⟨s.sup (fun t => ∑ j, t j),
      fun t ht => le_sup (f := fun t : Fin d → ℕ => ∑ j, t j) ht⟩
  have hsub : s ⊆ Fintype.piFinset (fun _ : Fin d => range (N+1)) := by
    intro t ht
    rw [Fintype.mem_piFinset]
    intro j
    rw [mem_range, Nat.lt_add_one_iff]
    calc t j ≤ ∑ i, t i :=
          single_le_sum (fun i _ => Nat.zero_le (t i)) (mem_univ j)
      _ ≤ N := hN t ht
  have hnn : ∀ t ∈ Fintype.piFinset (fun _ : Fin d => range (N+1)), t ∉ s →
      (0:ℝ) ≤ p^(∑ j, t j) := fun _ _ _ => pow_nonneg hp _
  calc (∑ t ∈ s, p^(∑ j, t j))
      ≤ ∑ t ∈ Fintype.piFinset (fun _ : Fin d => range (N+1)),
          p^(∑ j, t j) :=
        sum_le_sum_of_subset_of_nonneg hsub hnn
    _ = ∑ t ∈ Fintype.piFinset (fun _ : Fin d => range (N+1)),
          ∏ j, p^(t j) := by
        refine sum_congr rfl (fun t _ => ?_)
        rw [prod_pow_eq_pow_sum]
    _ = ∏ _j : Fin d, ∑ k ∈ range (N+1), p^k :=
        (prod_univ_sum (fun _ : Fin d => range (N+1)) (fun _ k => p^k)).symm
    _ ≤ ∏ _j : Fin d, (1/(1-p):ℝ) := by
        refine prod_le_prod₀ (fun _ _ => ?_) (fun _ _ => geometric_line hp hl (N+1))
        exact sum_nonneg (fun k _ => pow_nonneg hp k)
    _ = (1/(1-p))^d := by
        rw [prod_const, card_univ, Fintype.card_fin]

theorem geometric_tail {d h : ℕ} {p : ℝ} (hp : 0 ≤ p) (hl : p < 1)
    (s : Finset (Fin d → ℕ)) (hs : ∀ t ∈ s, h ≤ ∑ j, t j) :
    (∑ t ∈ s, (p^2)^(∑ j, t j)) ≤ p^h * (1/(1-p))^d := by
  calc
    _ ≤ ∑ t ∈ s, p^h * p^(∑ j, t j) := by
      refine sum_le_sum fun t ht => ?_
      rw [sq, mul_pow]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one hp hl.le (hs t ht))
        (pow_nonneg hp _)
    _ = _ := (mul_sum s _ _).symm
    _ ≤ _ := mul_le_mul_of_nonneg_left (geometric_box hp hl s) (pow_nonneg hp _)

end FixedRank.Concentration
