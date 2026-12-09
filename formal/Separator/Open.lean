import Separator.Generic
import Separator.Rotate

/-! A finite set of polynomial nonvanishing conditions can be imposed
at a single point. The witness polynomial is carried only as long as
it is needed for taking intersections. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {k d : ℕ}

def GenericSlots (P : (Fin k → Ix d → ℂ) → Prop) : Prop :=
  ∃ F, SlotPoly F ∧ (∃ x, F x ≠ 0) ∧ ∀ x, F x ≠ 0 → P x

variable {P Q : (Fin k → Ix d → ℂ) → Prop}

theorem GenericSlots.exists_point (h : GenericSlots P) : ∃ x, P x := by
  obtain ⟨_,_,⟨x,hx⟩,he⟩ := h
  exact ⟨x,he x hx⟩

theorem GenericSlots.imp (h : GenericSlots P) (hp : ∀ x, P x → Q x) : GenericSlots Q := by
  obtain ⟨F,hF,hn,h⟩ := h
  exact ⟨F,hF,hn,fun x hx => hp x (h x hx)⟩

theorem GenericSlots.all {ι : Type} [Fintype ι] {R : ι → (Fin k → Ix d → ℂ) → Prop}
    (h : ∀ i, GenericSlots (R i)) : GenericSlots (fun x => ∀ i, R i x) := by
  choose f hf hn hr using h
  obtain ⟨x,hx⟩ := exists_generic univ f (fun i _ => hf i) (fun i _ => hn i)
  exact ⟨fun y => ∏ i, f i y,SlotPoly.prod univ f (fun i _ => hf i),
    ⟨x,prod_ne_zero_iff.mpr hx⟩,fun y hy i => hr i y (prod_ne_zero_iff.mp hy i (mem_univ _))⟩

theorem GenericSlots.and (h : GenericSlots P) (h' : GenericSlots Q) :
    GenericSlots (fun x => P x ∧ Q x) := by
  let R (i : Bool) := if i then P else Q
  have he : ∀ i, GenericSlots (R i) := by
    intro i
    cases i
    · exact h'
    · exact h
  exact (GenericSlots.all he).imp fun _ hx => ⟨hx true,hx false⟩

theorem generic_good (k d : ℕ) : GenericSlots (GoodPoint (k:=k) (d:=d)) := by
  classical
  let R (i : Fin (d+2)) (x : Fin k → Ix d → ℂ) :=
    ∀ s : Fin i.val → Fin k, Function.Injective s →
      bracket (Nat.le_of_lt_succ i.isLt) s x ≠ 0
  have hi (i : Fin (d+2)) : GenericSlots (R i) := by
    apply GenericSlots.all (R := fun s x => Function.Injective s →
      bracket (d:=d) (Nat.le_of_lt_succ i.isLt) s x ≠ 0)
    intro s
    by_cases hs : Function.Injective s
    · exact ⟨_,bracket_poly _ s,bracket_nonzero _ hs,fun _ hn _ => hn⟩
    · exact ⟨_,SlotPoly.const 1,⟨0,one_ne_zero⟩,fun _ _ hh => (hs hh).elim⟩
  exact (GenericSlots.all hi).imp fun _ hx h hh => hx ⟨h,Nat.lt_succ_of_le hh⟩

theorem bracket_repeat {m : ℕ} (hm : m ≤ d+1) {s : Fin m → Fin k}
    (hs : ¬ Function.Injective s) (x : Fin k → Ix d → ℂ) : bracket hm s x = 0 := by
  unfold Function.Injective at hs
  push Not at hs
  obtain ⟨i,j,he,hij⟩ := hs
  apply Matrix.det_zero_of_column_eq hij
  intro z
  simp only [Matrix.of_apply,he]

end
end FixedRank.Radial.Words
