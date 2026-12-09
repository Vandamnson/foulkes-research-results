import RankLayer.More
import Separator.Occurrence

/-! A bounded outer degree supports an arbitrary lower tail.
The gap after row three supplies the columns for the isolating tensor. -/

namespace FixedRank.LowerSeed

open Radial.Words Packets

noncomputable def correctionShape {d : ℕ} (v : Fin d → ℕ) (k D u : ℕ) : Shape (d+2) :=
  Fin.cons (k*D-2*u-mass v) (Fin.cons u (Fin.cons u v))

private theorem prepend_bound {d x y : ℕ} {v : Fin d → ℕ}
    (hx : x ≤ y) (hy : ∀ i, v i ≤ y) :
    ∀ i, (Fin.cons x v : Fin (d+1) → ℕ) i ≤ y := by
  intro i
  cases i using Fin.cases with
  | zero => simpa only [Fin.cons_zero] using hx
  | succ i => simpa only [Fin.cons_succ] using hy i

private theorem third_gap {d : ℕ} (v : Fin d → ℕ) (k D u : ℕ) :
    u - mass v ≤ columns (correctionShape v k D u) (0 : Fin (d+1)).succ.succ := by
  unfold columns
  have hn : nextRow (correctionShape v k D u) (0 : Fin (d+1)).succ.succ ≤ mass v := by
    unfold nextRow
    split
    next h =>
      change 2+1 < d+2+1 at h
      let z : Fin d := ⟨0, by omega⟩
      change correctionShape v k D u z.succ.succ.succ ≤ mass v
      simp only [correctionShape, Fin.cons_succ]
      exact slot_le_mass v z
    next => exact Nat.zero_le _
  have he : correctionShape v k D u (0 : Fin (d+1)).succ.succ = u := by
    simp only [correctionShape, Fin.cons_succ, Fin.cons_zero]
  rw [he]
  exact Nat.sub_le_sub_left hn u

theorem correction (d : ℕ) :
    ∃ C : ℕ, ∀ v : Fin d → ℕ, Antitone v → ∃ k D u : ℕ,
      1 ≤ k ∧ k ≤ u ∧ D ≤ C*(mass v+1) ∧ u ≤ C*(mass v+1) ∧
      (correctionShape v k D u) 0 < (correctionShape v k D u) 1 + D ∧
      IsShape k D (correctionShape v k D u) ∧ 0 < coeff k D (correctionShape v k D u) := by
  obtain ⟨K, B, hK⟩ := outer_support (d+2)
  let k := K + 6
  let U := k*B + k + k*k
  let C := 3*U + 5
  refine ⟨C, ?_⟩
  intro v hv
  let u := U + mass v
  let T := 3*u + mass v
  let D := T/k + 1
  have hk : 1 ≤ k := by omega
  have hmul : k*D = k*(T/k) + k := by rw [show D = T/k + 1 from rfl, Nat.mul_add, Nat.mul_one]
  have hT : T ≤ k*D ∧ k*D ≤ T + k := by
    have he := Nat.div_add_mod T k
    have hr := Nat.mod_lt T hk
    omega
  have hD : k < D := by
    by_contra! h
    have hle := Nat.mul_le_mul_left k h
    omega
  have hx : u ≤ k*D-2*u-mass v := by omega
  have hvu (i : Fin d) : v i ≤ u := (slot_le_mass v i).trans (by omega)
  have hl : IsShape k D (correctionShape v k D u) := by
    constructor
    · apply RankLayer.cons_anti
      · exact RankLayer.rows_anti hv le_rfl hvu
      · exact prepend_bound hx (prepend_bound hx (fun i => (hvu i).trans hx))
    · simp only [correctionShape, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]
      change k*D-2*u-mass v + (u + (u + mass v)) = k*D
      omega
  have hC : T+1 ≤ C*(mass v+1) := by
    have h := Nat.mul_le_mul_right (mass v) (show 4 ≤ C by omega)
    rw [Nat.mul_add, Nat.mul_one]
    omega
  refine ⟨k, D, u, hk, by omega, ?_, by omega, ?_, hl, ?_⟩
  · have := Nat.div_le_self T k
    omega
  · rw [← Fin.succ_zero_eq_one]
    simp only [correctionShape, Fin.cons_succ, Fin.cons_zero]
    omega
  · apply hK D k _ (0 : Fin (d+1)).succ.succ (by change 1 ≤ 2; decide) (by omega) hl
    exact le_trans (by omega : k*B ≤ u - mass v) (third_gap v k D u)

end FixedRank.LowerSeed
