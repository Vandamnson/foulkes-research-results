import BinaryLift.Assemble
import BinaryLift.Orbit
import FixedRank.RankTwo
import FixedRank.DropLast

/-! The ordered binary count is bounded by the actual plethysm
coefficient, with only a cut position and the number of tests lost.
Dropping a last zero and binary reciprocity put this on the target side. -/
namespace FixedRank.BinaryLift
open Finset Radial.Words DegreePad AnchorClasses
noncomputable section
variable {h a d B r : ℕ}

set_option maxHeartbeats 1200000 in
theorem realized_bound (ha : a = h+4+12) (hd : d + 8*(h+4+12) = B)
    (hB : 36*(h+4+12) ≤ B) (hr : 2*r ≤ (h+4)*d)
    {l : Shape 1} (hl : IsShape a B l) (hl1 : l 1 = r + twist (h+4) B) :
    Nat.card (BinaryBridge.Word d h (min r (h*d/2))) ≤
      (h+1) * ((h+4).factorial * Module.finrank ℂ (SpaceAt a B l)) := by
  let u : Position (h+4) ≃ Fin a := Fintype.equivOfCardEq (by
    simp only [Position,AnchorClasses.Slot,Fintype.card_sum,Fintype.card_fin]
    omega)
  let _ : AddCommGroup ↥(SpaceAt a B l) := Module.addCommMonoidToAddCommGroup ℂ
  refine filled_bound (d:=d) (h:=h) (r:=r) (B:=B) (K:=ℂ) (V:=↥(SpaceAt a B l)) (by omega : 0 < d) hr hB (evaluate u B l) ?_
  intro A hA p E U hp e
  exact orbit (assemble u ha hd hl hl1 hA (p:=p) hp e)

theorem coefficient_bound (ha : a = h+4+12) (hd : d + 8*(h+4+12) = B)
    (hB : 36*(h+4+12) ≤ B) (hr : 2*r ≤ (h+4)*d)
    {l : Shape 1} (hl : IsShape a B l) (hl1 : l 1 = r + twist (h+4) B) :
    (Nat.card (BinaryBridge.Word d h (min r (h*d/2))) : ℤ) ≤
      ((h+1:ℕ):ℤ) * ((h+4).factorial * coeff a B l) := by
  rw [grid_highest_coeff a B l hl]
  exact_mod_cast realized_bound ha hd hB hr hl hl1

theorem binary_target (ha : a = h+16) (hd : d + 8*a = B) (hB : 36*a ≤ B)
    {l : Shape 2} (hl : IsShape B a l) (hz : l 2 = 0)
    (hl1 : l 1 = r + twist (h+4) B) :
    (Nat.card (BinaryBridge.Word d h (min r (h*d/2))) : ℤ) ≤
      ((h+1:ℕ):ℤ) * ((h+4).factorial * coeff B a l) := by
  have ha' : a = h+4+12 := by omega
  have hd' : d + 8*(h+4+12) = B := by omega
  have hs := hl.2
  rw [Fin.sum_univ_three,hz,Nat.add_zero,Nat.mul_comm B a,area ha' hd'] at hs
  have hle : l 1 ≤ l 0 := hl.1 (by decide : (0:Fin 3) ≤ 1)
  have hr : 2*r ≤ (h+4)*d := by omega
  have hshape : IsShape a B (d:=1) (fun i => l i.castSucc) := by
    refine ⟨fun i j hij => hl.1 (Fin.castSucc_le_castSucc_iff.mpr hij),?_⟩
    rw [Fin.sum_univ_two,area ha' hd']
    exact hs
  rw [drop_last_coeff hl hz,binary_coeff_swap]
  exact coefficient_bound ha' hd' (by omega) hr hshape hl1

end
end FixedRank.BinaryLift
