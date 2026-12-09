import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Complex.Basic

/-! Finite gap products for interlacing exponent sequences.

`gaps L` is the product of all pairwise gaps `L j - L i` for `i < j`.
For a sequence `L : Fin (n+1) → ℕ`, `crossGaps L` is the product of the
gaps `L j.succ - L i.castSucc` for `i < j` in `Fin n`. We show that
`gaps L` factors as the adjacent gaps times `crossGaps L`. We also show
that a sequence `t` interlacing `L` has `gaps t ≤ crossGaps L`, and that
it is strictly monotone whenever `L` is. -/

namespace FixedRank.Walls

open Finset

/-- Product of all pairwise gaps `L j - L i` with `i < j`. -/
noncomputable def gaps {n : ℕ} (L : Fin n → ℕ) : ℝ :=
  ∏ j, ∏ i ∈ Finset.univ.filter (· < j), ((L j - L i : ℕ) : ℝ)

/-- Product of the non-adjacent gaps `L j.succ - L i.castSucc` with `i < j`. -/
noncomputable def crossGaps {n : ℕ} (L : Fin (n + 1) → ℕ) : ℝ :=
  ∏ j : Fin n, ∏ i ∈ Finset.univ.filter (· < j), ((L j.succ - L i.castSucc : ℕ) : ℝ)

private theorem castSucc_lt_succ_iff' {n : ℕ} {a b : Fin n} :
    a.castSucc < b.succ ↔ a ≤ b := by
  exact Fin.castSucc_lt_succ_iff

theorem gaps_split {n : ℕ} (L : Fin (n + 1) → ℕ) :
    gaps L = (∏ i : Fin n, ((L i.succ - L i.castSucc : ℕ) : ℝ)) * crossGaps L := by
  unfold gaps crossGaps
  rw [Fin.prod_univ_succ]
  have h0 : ∏ i ∈ univ.filter (· < (0 : Fin (n + 1))), ((L 0 - L i : ℕ) : ℝ) = 1 := by
    refine Finset.prod_eq_one fun i hi => ?_
    exact absurd (Finset.mem_filter.mp hi).2 (Fin.not_lt_zero i)
  simp only [h0, one_mul]
  rw [← Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun j _ => ?_
  have hl : ¬ Fin.last n < j.succ := not_lt.mpr (Fin.le_last j.succ)
  have hsplit : ∀ i : Fin n,
      (if i.castSucc < j.succ then ((L j.succ - L i.castSucc : ℕ) : ℝ) else 1) =
        (if i = j then ((L j.succ - L i.castSucc : ℕ) : ℝ) else 1) *
          (if i < j then ((L j.succ - L i.castSucc : ℕ) : ℝ) else 1) := by
    intro i
    rcases lt_trichotomy i j with h | rfl | h
    · simp only [castSucc_lt_succ_iff', h.le, h, h.ne, ↓reduceIte, one_mul]
    · simp only [castSucc_lt_succ_iff', le_refl, lt_irrefl, ↓reduceIte,
        mul_one]
    · simp only [castSucc_lt_succ_iff', not_le.mpr h, not_lt.mpr h.le, h.ne', ↓reduceIte,
        mul_one]
  simp only [Finset.prod_filter]
  rw [Fin.prod_univ_castSucc]
  simp only [hl, ↓reduceIte, mul_one, hsplit, Finset.prod_mul_distrib, Finset.prod_ite_eq',
    Finset.mem_univ]

theorem interlace_gaps {n : ℕ} (L : Fin (n + 1) → ℕ) (t : Fin n → ℕ)
    (ht : ∀ i, L i.castSucc ≤ t i ∧ t i < L i.succ) : gaps t ≤ crossGaps L := by
  unfold gaps crossGaps
  apply Finset.prod_le_prod₀
  · intro j _
    exact Finset.prod_nonneg fun i _ => Nat.cast_nonneg _
  · intro j _
    apply Finset.prod_le_prod₀
    · intro i _
      exact Nat.cast_nonneg _
    · intro i _
      obtain ⟨hi1, hi2⟩ := ht i
      obtain ⟨hj1, hj2⟩ := ht j
      exact Nat.cast_le.mpr (by omega)

theorem interlace_strictMono {n : ℕ} {L : Fin (n + 1) → ℕ} (hL : StrictMono L)
    {t : Fin n → ℕ} (ht : ∀ i, L i.castSucc ≤ t i ∧ t i < L i.succ) : StrictMono t := by
  intro i j hij
  have h1 : i.succ ≤ j.castSucc := by
    exact Fin.succ_le_castSucc_iff.mpr hij
  calc t i < L i.succ := (ht i).2
    _ ≤ L j.castSucc := hL.monotone h1
    _ ≤ t j := (ht j).1

end FixedRank.Walls

