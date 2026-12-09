import OrderedCount.Compare

namespace FixedRank.BinaryLoss
open BinaryLift
variable {a b B r J T : ℕ}

theorem parameters (ha : 17 ≤ a) (hb : b ≤ a^2) (hB : B ≤ b) (hgap : b ≤ B+J*a)
    (hr : r ≤ a*b) (hbig : (T+J+50)*a^2 ≤ r)
    {l : Shape 2} (hl : IsShape B a l) (hnear : r ≤ l 1 + J*a^2) :
    ∃ h d s j : ℕ, a = h+16 ∧ 1 ≤ h ∧ d + 8*a = B ∧ 36*a ≤ B ∧
      l 1 = s + twist (h+4) B ∧ j = min s (h*d/2) ∧
      r+a*(a-1)/2 ≤ j+(J+13)*a^2 ∧
      T*a^2 ≤ j ∧ T*a ≤ d ∧ b+a+1 ≤ d+1+(J+13)*a := by
  have ha0 : 0 < a := by omega
  have hmin : (T+J+50)*a ≤ b := by
    apply Nat.le_of_mul_le_mul_right _ ha0
    rw [Nat.mul_assoc,← sq]
    exact hbig.trans (hr.trans_eq (Nat.mul_comm a b))
  rw [Nat.add_mul,Nat.add_mul] at hmin
  have hB' : 36*a ≤ B := by omega
  let h := a-16
  let d := B-8*a
  have h16 : a = h+16 := by unfold h; omega
  have hd : d+8*a = B := by unfold d; omega
  have ht : twist (h+4) B ≤ 10*a^2 := by
    have h0 : (h+4)*(h+4+12) ≤ a^2 := by
      rw [sq]
      exact Nat.mul_le_mul (by omega) (by omega)
    unfold twist
    rw [Nat.mul_assoc 4]
    omega
  rw [Nat.add_mul,Nat.add_mul] at hbig
  have hτ : twist (h+4) B ≤ l 1 := by omega
  let s := l 1 - twist (h+4) B
  have hs : l 1 = s + twist (h+4) B := (Nat.sub_add_cancel hτ).symm
  have h2 : 2*s ≤ (h+4)*d := by
    have tot := hl.2
    rw [Fin.sum_univ_three,Nat.mul_comm B a,area (show a=h+4+12 by omega)
      (show d+8*(h+4+12) = B by omega)] at tot
    have hle : l 1 ≤ l 0 := hl.1 (by decide : (0:Fin 3) ≤ 1)
    omega
  rw [Nat.add_mul] at h2
  have hstep : a*(a-1) ≤ a^2 := by
    rw [sq]
    exact Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  refine ⟨h,d,s,min s (h*d/2),h16,by omega,hd,hB',hs,rfl,?_,?_,?_,?_⟩
  · rw [Nat.add_mul]; omega
  · omega
  · omega
  · rw [Nat.add_mul]; omega

end FixedRank.BinaryLoss
