import Walls.Expand
import Walls.Gap
import Walls.Chord
import Mathlib.Order.Interval.Finset.Nat

/-! Discrete alternant bound: for strictly increasing exponents and unit
points, the alternant is bounded by the product of exponent gaps times
the product of chord lengths. -/

namespace FixedRank.Walls

open Finset

private theorem chords_nonneg {n : ℕ} (z : Fin n → ℂ) : 0 ≤ chords z := by
  unfold chords
  exact prod_nonneg fun _ _ => prod_nonneg fun _ _ => norm_nonneg _

private theorem card_interlace {n : ℕ} (L : Fin (n + 1) → ℕ) :
    ((Fintype.piFinset (fun i : Fin n => Finset.Ico (L i.castSucc) (L i.succ))).card : ℝ) =
      ∏ i : Fin n, ((L i.succ - L i.castSucc : ℕ) : ℝ) := by
  rw [Fintype.card_piFinset, Nat.cast_prod]
  refine prod_congr rfl fun i _ => ?_
  rw [Nat.card_Ico]

private theorem alternant_step {n : ℕ}
    (ih : ∀ (L : Fin n → ℕ) (z : Fin n → ℂ), StrictMono L → (∀ i, ‖z i‖ = 1) →
      ‖alternant L z‖ ≤ gaps L * chords z)
    (L : Fin (n + 1) → ℕ) (y : Fin (n + 1) → ℂ) (hL : StrictMono L) (hy0 : y 0 = 1)
    (hy : ∀ i, ‖y i‖ = 1) :
    ‖alternant L y‖ ≤ (∏ i : Fin n, ((L i.succ - L i.castSucc : ℕ) : ℝ)) * crossGaps L *
      ((∏ j : Fin n, ‖y j.succ - 1‖) * chords (fun j : Fin n => y j.succ)) := by
  have hterm : ∀ t ∈ Fintype.piFinset (fun i : Fin n => Finset.Ico (L i.castSucc) (L i.succ)),
      ‖alternant t (fun j : Fin n => y j.succ)‖ ≤
        crossGaps L * chords (fun j : Fin n => y j.succ) := by
    intro t ht
    have hti : ∀ i, L i.castSucc ≤ t i ∧ t i < L i.succ := fun i =>
      Finset.mem_Ico.mp (Fintype.mem_piFinset.mp ht i)
    calc ‖alternant t (fun j : Fin n => y j.succ)‖
        ≤ gaps t * chords (fun j : Fin n => y j.succ) :=
          ih t (fun j : Fin n => y j.succ) (interlace_strictMono hL hti) (fun j => hy j.succ)
      _ ≤ crossGaps L * chords (fun j : Fin n => y j.succ) :=
          mul_le_mul_of_nonneg_right (interlace_gaps L t hti) (chords_nonneg _)
  have hsum : ‖∑ t ∈ Fintype.piFinset (fun i : Fin n => Finset.Ico (L i.castSucc) (L i.succ)),
      alternant t (fun j : Fin n => y j.succ)‖ ≤
        (∏ i : Fin n, ((L i.succ - L i.castSucc : ℕ) : ℝ)) *
          (crossGaps L * chords (fun j : Fin n => y j.succ)) := by
    refine (norm_sum_le _ _).trans ?_
    refine (Finset.sum_le_sum hterm).trans (le_of_eq ?_)
    rw [Finset.sum_const, nsmul_eq_mul, card_interlace L]
  rw [alternant_expand L y hL hy0, norm_mul, norm_prod]
  refine (mul_le_mul_of_nonneg_left hsum (prod_nonneg fun _ _ => norm_nonneg _)).trans
    (le_of_eq ?_)
  ring

theorem alternant_le {n : ℕ} (L : Fin n → ℕ) (z : Fin n → ℂ) (hL : StrictMono L)
    (hz : ∀ i, ‖z i‖ = 1) : ‖alternant L z‖ ≤ gaps L * chords z := by
  induction n with
  | zero =>
    have h1 : alternant L z = 1 := by
      unfold alternant
      exact Matrix.det_isEmpty
    have h2 : gaps L = 1 := by
      unfold gaps
      rw [Fin.prod_univ_zero]
    have h3 : chords z = 1 := by
      unfold chords
      rw [Fin.prod_univ_zero]
    rw [h1, h2, h3, norm_one, one_mul]
  | succ n ih =>
    have h0 : ‖z 0‖ = 1 := hz 0
    have hz0 : z 0 ≠ 0 := norm_ne_zero_iff.mp (by rw [h0]; exact one_ne_zero)
    have hy0 : (fun i => z i / z 0) 0 = 1 := div_self hz0
    have hy : ∀ i, ‖(fun i => z i / z 0) i‖ = 1 := fun i => by
      show ‖z i / z 0‖ = 1
      rw [norm_div, hz i, h0, div_one]
    have hch : chords (fun j : Fin n => z j.succ) =
        chords (fun j : Fin n => z j.succ / z 0) :=
      (chords_div (fun j : Fin n => z j.succ) (z 0) h0).symm
    rw [← norm_alternant_div L z (z 0) h0, gaps_split L, chords_succ z,
      first_chords_div z h0, hch]
    exact alternant_step ih L (fun i => z i / z 0) hL hy0 hy

end FixedRank.Walls

