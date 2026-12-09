import TailScale.Balance
import LowerCost.Fold

/-! At cubic scale L, the product defining the balancing scale has
two sides of length O(L) and a bounded number of bounded sides whenever
H exceeds L² and the extra mass cubed is at most K times n². -/
namespace FixedRank.CubicTail
open Finset

private theorem side_div {x H b : ℕ} (hH : 0 < H) (hx : x ≤ b*H) : x/H ≤ b :=
  Nat.le_of_mul_le_mul_right ((Nat.div_mul_le_self x H).trans hx) hH

private theorem size_cons {d : ℕ} (x : ℕ) (v : Slot d) (H : ℕ) :
    TailScale.size (Fin.cons x v : Slot (d+1)) H = (x/H+1)*TailScale.size v H := by
  unfold TailScale.size
  rw [Fin.prod_univ_succ]
  simp only [Fin.cons_zero,Fin.cons_succ]

private theorem extra_bound {n L K w : ℕ} (hn : n ≤ 60000*L^3) (hw : w^3 ≤ K*n^2) :
    w ≤ (K*60000^2)*L^2 := by
  have h : w^3 ≤ ((K*60000^2)*L^2)^3 := by
    calc
      w^3 ≤ K*(60000*L^3)^2 := hw.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hn 2))
      _ = (K*60000^2)*(L^2)^3 := by ring
      _ ≤ (K*60000^2)^3*(L^2)^3 :=
        Nat.mul_le_mul_right _ (Nat.le_self_pow (by decide : 3 ≠ 0) _)
      _ = _ := (mul_pow _ _ _).symm
  by_contra hlt
  exact (Nat.pow_lt_pow_left (Nat.lt_of_not_ge hlt) (by decide : 3 ≠ 0)).not_ge h

theorem control (d K : ℕ) :
    ∃ C : ℕ, 0 < C ∧ ∀ (n L H : ℕ) (l : Shape (d+2)),
      0 < L → n ≤ 60000*L^3 → l 1 ≤ 2*n → l 2 ≤ 2*n →
      (mass (LowerCost.extra l))^3 ≤ K*n^2 → H ≤ TailScale.size (tail l) H →
      H/C ≤ L^2 := by
  let A := K*60000^2
  let C := 120001^2*(A+1)^d
  have hC : 0 < C := by unfold C; positivity
  refine ⟨C,hC,?_⟩
  intro n L H l hL hn h₁ h₂ he hs
  by_cases h : H ≤ L^2
  · exact (Nat.div_le_self H C).trans h
  have hH : 0 < H := by omega
  have hsq : L^2 ≤ H := by omega
  have hside (x : ℕ) (hx : x ≤ 2*n) : x/H+1 ≤ 120001*L := by
    have hu : x ≤ 120000*L*H := by
      calc
        x ≤ 2*(60000*L^3) := hx.trans (Nat.mul_le_mul_left _ hn)
        _ = 120000*L*L^2 := by ring
        _ ≤ _ := Nat.mul_le_mul_left _ hsq
    have := side_div hH hu
    omega
  have hw : mass (LowerCost.extra l) ≤ A*H :=
    (extra_bound hn he).trans (Nat.mul_le_mul_left A hsq)
  have hv : TailScale.size (LowerCost.extra l) H ≤ (A+1)^d := by
    unfold TailScale.size
    calc
      _ ≤ ∏ _i : Fin d, (A+1) := by
        apply prod_le_prod₀ (fun _ _ => Nat.zero_le _)
        intro i _
        exact Nat.succ_le_succ (side_div hH ((slot_le_mass _ i).trans hw))
      _ = _ := by rw [prod_const,card_univ,Fintype.card_fin]
  apply side_div hC
  refine hs.trans ?_
  rw [LowerCost.restore,RankLayer.rows,size_cons,size_cons]
  refine (Nat.mul_le_mul (hside _ h₁) (Nat.mul_le_mul (hside _ h₂) hv)).trans ?_
  unfold C
  exact le_of_eq (by ring)

end FixedRank.CubicTail
