import MarkerCode.Decode
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! A priori several columns could feed the same coordinate. Since
every requested coordinate occurs, the coordinate assignment is
bijective. Its residues then force it to be the identity. -/
namespace FixedRank.MarkerCode
open Finset
variable {d B : ℕ} {Z : Fin B → Fin (d+2) → ℕ} {e f : Code B}

theorem recover_coordinates {z z' : Slot B} {p : Fin (d+2) → Fin (d+2)}
    (hp : ∀ k, (∑ j, if p j = k then label Z e z j else 0) = label Z f z' k) :
    ∀ j, p j = j ∧ label Z e z j = label Z f z' j := by
  have hs : Function.Surjective p := by
    intro k
    by_contra hn
    have he : (∑ j, if p j = k then label Z e z j else 0) = 0 :=
      sum_eq_zero fun j _ => ite_eq_right (fun h => hn ⟨j,h⟩)
    exact (label_pos Z f z' k).ne' ((hp k).symm.trans he)
  have hi := (Finite.injective_iff_surjective).mpr hs
  intro j
  have he := hp (p j)
  rw [sum_eq_single_of_mem j (mem_univ _),ite_eq_left (rfl : p j = p j)] at he
  · have h := (label_inj he).1.symm
    rw [h] at he
    exact ⟨h,he⟩
  · intro k _ hk
    exact ite_eq_right (fun h => hk (hi h))

theorem recover_code (hZ : Function.Injective Z)
    (hm : ∀ z, ∃ (z' : Slot B) (p : Fin (d+2) → Fin (d+2)),
      ∀ k, (∑ j, if p j = k then label Z e z j else 0) = label Z f z' k) :
    e = f := by
  refine decode hZ fun z => ?_
  obtain ⟨z',p,hp⟩ := hm z
  exact ⟨z',fun j => (recover_coordinates hp j).2⟩

theorem label_total_le {j : Fin (d+2)} {L : ℕ} (hZ : ∀ i, Z i j < L) :
    ∑ z, label Z e z j ≤ 8*(d+2)*B*L := by
  refine (sum_le_sum (s:=univ) (fun z _ => label_le Z e z j (hZ z.1))).trans ?_
  rw [sum_const,card_univ,slot_card]
  change 2*B*(4*(d+2)*L) ≤ _
  exact le_of_eq (by ring)

end FixedRank.MarkerCode
