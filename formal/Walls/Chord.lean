import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Field.Basic

/-! Factor the product of chord lengths at its first point. Rotation
by division by a unit complex number preserves every length. -/
namespace FixedRank.Walls
open Finset
noncomputable section
variable {n : ℕ}

def chords (z : Fin n → ℂ) : ℝ :=
  ∏ j, ∏ i ∈ univ.filter (· < j), ‖z j - z i‖

theorem chords_succ (z : Fin (n+1) → ℂ) :
    chords z = (∏ j : Fin n, ‖z j.succ - z 0‖) * chords (fun j : Fin n => z j.succ) := by
  have h0 : (∏ i ∈ univ.filter (· < (0 : Fin (n+1))), ‖z 0 - z i‖) = 1 := by
    simp
  have hs (j : Fin n) :
      (∏ i ∈ univ.filter (· < j.succ), ‖z j.succ - z i‖) =
        ‖z j.succ - z 0‖ * ∏ i ∈ univ.filter (· < j), ‖z j.succ - z i.succ‖ := by
    rw [prod_filter, Fin.prod_univ_succ, ite_eq_left (Fin.succ_pos j), prod_filter]
    simp only [Fin.succ_lt_succ_iff]
  unfold chords
  rw [Fin.prod_univ_succ, h0, one_mul]
  simp_rw [hs]
  rw [prod_mul_distrib]

theorem chords_div (z : Fin n → ℂ) (u : ℂ) (hu : ‖u‖ = 1) :
    chords (fun i => z i / u) = chords z := by
  unfold chords
  refine prod_congr rfl fun j _ => prod_congr rfl fun i _ => ?_
  rw [div_sub_div_same, norm_div, hu, div_one]

theorem first_chords_div (z : Fin (n+1) → ℂ) (h0 : ‖z 0‖ = 1) :
    (∏ j : Fin n, ‖z j.succ - z 0‖) = ∏ j : Fin n, ‖z j.succ / z 0 - 1‖ := by
  have hn : z 0 ≠ 0 := norm_pos_iff.mp (by rw [h0]; exact zero_lt_one)
  refine prod_congr rfl fun j _ => ?_
  rw [div_sub_one hn, norm_div, h0, div_one]

end
end FixedRank.Walls
