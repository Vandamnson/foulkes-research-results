import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace FixedRank.BulkCheck

open Finset

theorem geom_half_sum (n : ℕ) :
    (∑ i ∈ range n, (1/2:ℝ)^i) = 2 - 2 * (1/2:ℝ)^n := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [sum_range_succ, ih, pow_succ]
    ring

theorem geom_half_le (n : ℕ) : (∑ i ∈ range n, (1/2:ℝ)^i) ≤ 2 := by
  rw [geom_half_sum]
  have h : (0:ℝ) ≤ (1/2:ℝ)^n := pow_nonneg (by norm_num) n
  linarith

theorem box_bound {d : ℕ} (s : Finset (Fin d → ℕ)) :
    (∑ t ∈ s, (1/2:ℝ)^(∑ j, t j)) ≤ 2^d := by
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
      (0:ℝ) ≤ (1/2:ℝ)^(∑ j, t j) := fun _ _ _ => pow_nonneg (by norm_num) _
  calc (∑ t ∈ s, (1/2:ℝ)^(∑ j, t j))
      ≤ ∑ t ∈ Fintype.piFinset (fun _ : Fin d => range (N+1)),
          (1/2:ℝ)^(∑ j, t j) :=
        sum_le_sum_of_subset_of_nonneg hsub hnn
    _ = ∑ t ∈ Fintype.piFinset (fun _ : Fin d => range (N+1)),
          ∏ j, (1/2:ℝ)^(t j) := by
        refine sum_congr rfl (fun t _ => ?_)
        rw [prod_pow_eq_pow_sum]
    _ = ∏ _j : Fin d, ∑ k ∈ range (N+1), (1/2:ℝ)^k :=
        (prod_univ_sum (fun _ : Fin d => range (N+1)) (fun _ k => (1/2:ℝ)^k)).symm
    _ ≤ ∏ _j : Fin d, (2:ℝ) := by
        refine prod_le_prod₀ (fun _ _ => ?_) (fun _ _ => geom_half_le (N+1))
        exact sum_nonneg (fun k _ => pow_nonneg (by norm_num) k)
    _ = 2^d := by
        rw [prod_const, card_univ, Fintype.card_fin]

end FixedRank.BulkCheck
