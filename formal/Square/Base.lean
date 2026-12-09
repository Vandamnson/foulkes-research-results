import FixedRank.Coefficients
namespace FixedRank.Square
open Finset

theorem rank_one_coeff (k g : ℕ) (l : Shape 0) : coeff k g l = 1 := by
  let empty : Config k g l 1 :=
    ⟨0,⟨by simp,by simp⟩, fun i => Fin.elim0 i⟩
  have hu (s : Config k g l 1) : s = empty := by
    apply Subtype.ext
    change s.val = 0
    have h := size_le_mass (s:=s.val) (fun v hv => (s.property.1.2 v hv).1)
    have hz : mass s.val.sum = 0 := by simp [mass]
    exact Multiset.card_eq_zero.mp (Nat.eq_zero_of_le_zero (h.trans_eq hz))
  let e : Config k g l 1 ≃ Unit := {
    toFun := fun _ => ()
    invFun := fun _ => empty
    left_inv := fun s => (hu s).symm
    right_inv := fun _ => rfl }
  unfold coeff
  rw [sum_eq_single_of_mem 1 (mem_univ _) (fun σ _ h => (h (Equiv.ext (fun i => show σ i = i from Fin.ext (by omega)))).elim)]
  rw [Nat.card_congr e]
  simp

end FixedRank.Square
