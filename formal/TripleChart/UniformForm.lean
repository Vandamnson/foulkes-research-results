import TripleChart.Frame

/-! The three reserved columns have the same degree as the free
columns. All three determinant types together contribute 4M columns
of height three, where M is the mass of either label family. -/
namespace FixedRank.TripleChart
open Finset TripleCode Radial.Words
noncomputable section
variable {a L : ℕ}

private def pieceWt (e : Code L) (z : Cells L) : Shape 2 :=
  pad e z • colShape 2 1 + left z • colShape 2 3 +
    right e z • colShape 2 3 + height L • colShape 2 3

private def pieceDeg (e : Code L) (z : Cells L) : Pos (Cells L) → ℕ :=
  pad e z • hit (W z) + left z • (hit (W z) + hit B + hit C) +
    right e z • (hit (W z) + hit C + hit A) +
    height L • (hit (W z) + hit A + hit B)

private theorem realize_piece (u : Pos (Cells L) ≃ Fin a) (e : Code L) (z : Cells L) :
    Lift u (pieceWt e z) (pieceDeg e z) (piece e z) :=
  ((((single u (W z)).pow (pad e z)).mul ((triple u (W z) B C).pow (left z))).mul
    ((triple u (W z) C A).pow (right e z))).mul ((triple u (W z) A B).pow (height L))

private theorem sum_height (L : ℕ) : (∑ _z : Cells L, height L) = 2*mass L := by
  rw [sum_const,card_univ,cells_card,smul_eq_mul]
  unfold height mass
  ring

private theorem top (h : 10 ≤ L) (e : Code L) (z : Cells L) :
    pad e z + left z + right e z + height L = 3*mass L := by
  have hpos := pad_pos h e z
  unfold pad at hpos ⊢
  omega

private theorem shape_total (u : Pos (Cells L) ≃ Fin a) (h : 10 ≤ L) (e : Code L) :
    mass L • colShape 2 1 + ∑ z, pieceWt e z =
      ![a*(3*mass L)-4*mass L-4*mass L,4*mass L,4*mass L] := by
  have ha : a = 3 + Fintype.card (Cells L) := by
    simpa only [Pos,Fintype.card_sum,Fintype.card_fin] using (Fintype.card_congr u).symm
  have head (z : Cells L) : pieceWt e z 0 = 3*mass L := by
    simp only [pieceWt,Pi.add_apply,Pi.smul_apply,smul_eq_mul,
      show colShape 2 1 0 = 1 by rfl,show colShape 2 3 0 = 1 by rfl,mul_one]
    exact top h e z
  have ht : (∑ z, (left z + right e z + height L)) = 4*mass L := by
    rw [sum_add_distrib,sum_add_distrib,sum_left,sum_right,sum_height]
    unfold mass
    ring
  have tail (i : Fin 3) (hi : colShape 2 1 i = 0) (hi' : colShape 2 3 i = 1) :
      (mass L • colShape 2 1 + ∑ z, pieceWt e z) i = 4*mass L := by
    simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,hi,mul_zero,zero_add,
      Finset.sum_apply,pieceWt,hi',mul_one]
    exact ht
  funext i
  fin_cases i
  · change (mass L • colShape 2 1 + ∑ z, pieceWt e z) 0 =
      a*(3*mass L)-4*mass L-4*mass L
    rw [Pi.add_apply,Pi.smul_apply,smul_eq_mul,show colShape 2 1 0 = 1 by rfl,mul_one,
      Finset.sum_apply]
    simp only [head,sum_const,card_univ,smul_eq_mul]
    rw [ha,add_mul]
    omega
  · exact tail 1 rfl rfl
  · exact tail 2 rfl rfl

private theorem deg_total (h : 10 ≤ L) (e : Code L) :
    mass L • hit C + ∑ z, pieceDeg e z = fun _ => 3*mass L := by
  have ha (z : Cells L) : pieceDeg e z A = right e z + height L := by
    simp [pieceDeg,hit,A,B,C,W]
  have hb (z : Cells L) : pieceDeg e z B = left z + height L := by
    simp [pieceDeg,hit,A,B,C,W]
  have hc (z : Cells L) : pieceDeg e z C = left z + right e z := by
    simp [pieceDeg,hit,A,B,C,W]
  have hw (z y : Cells L) : pieceDeg e z (W y) = if z = y then 3*mass L else 0 := by
    by_cases hz : z = y
    · subst y
      simpa [pieceDeg,hit,A,B,C,W] using top h e z
    · simp [pieceDeg,hit,A,B,C,W,hz]
  have h1 : ∑ z : Cells L, left z = mass L := sum_left _
  have h2 : ∑ z, right e z = mass L := sum_right _
  funext r
  rw [Pi.add_apply,Pi.smul_apply,smul_eq_mul,Finset.sum_apply]
  rcases r with r|y
  · fin_cases r
    · change mass L * hit C (A : Pos (Cells L)) + ∑ z, pieceDeg e z A = _
      simp only [ha,sum_add_distrib,h2,sum_height,show hit C (A : Pos (Cells L)) = 0 by rfl]
      omega
    · change mass L * hit C (B : Pos (Cells L)) + ∑ z, pieceDeg e z B = _
      simp only [hb,sum_add_distrib,h1,sum_height,show hit C (B : Pos (Cells L)) = 0 by rfl]
      omega
    · change mass L * hit C (C : Pos (Cells L)) + ∑ z, pieceDeg e z C = _
      simp only [hc,sum_add_distrib,h1,h2,show hit C (C : Pos (Cells L)) = 1 by rfl]
      omega
  · change mass L * hit C (W y) + ∑ z, pieceDeg e z (W y) = _
    simp only [hw,show hit C (W y) = 0 by rfl,mul_zero,zero_add,sum_ite_eq',mem_univ,ite_true]

theorem lift_form (u : Pos (Cells L) ≃ Fin a) (h : 10 ≤ L) (e : Code L) :
    Lift u ![a*(3*mass L)-4*mass L-4*mass L,4*mass L,4*mass L] (fun _ => 3*mass L)
      (form e) := by
  have hp := product univ (pieceWt e) (pieceDeg e) (piece e) (fun z _ => realize_piece u e z)
  have H := ((single u C).pow (mass L)).mul hp
  rw [shape_total u h e,deg_total h e] at H
  exact H

end
end FixedRank.TripleChart
