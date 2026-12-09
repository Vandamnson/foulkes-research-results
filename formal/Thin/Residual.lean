import Thin.Fiber

namespace FixedRank.Thin
open Finset
noncomputable section
variable {d g n : ℕ} {l : Shape (d+2)} {σ : Equiv.Perm (Fin (d+3))}

instance remFinite (n : ℕ) (p : Marked l σ g) : Finite (Remainder n p) := by
  let f : Remainder n p → Sym (Fin (g+1)) (n - p.val.card) :=
    fun q => ⟨q.val, by have := q.property.1; omega⟩
  exact Finite.of_injective f (fun _ _ h => Subtype.ext (congrArg (fun s : Sym (Fin (g+1)) (n - p.val.card) => s.val) h))

/-- In the feasible case, remainders are exactly symmetric powers of the required weight. -/
def remEquiv (n : ℕ) (p : Marked l σ g)
    (h : p.val.card ≤ n ∧ posSum p.val 0 + 1 ≤ l 1 + (σ 1).val) :
    Remainder n p ≃ {s : Sym (Fin (g+1)) (n - p.val.card) //
      binaryWeight s = l 1 + (σ 1).val - (posSum p.val 0 + 1)} where
  toFun q := ⟨⟨q.val, by have := q.property.1; omega⟩, by
    show (q.val.map Fin.val).sum = _
    have := q.property.2
    omega⟩
  invFun s := ⟨s.1.1, by
    have h1 : Multiset.card s.1.1 = n - p.val.card := s.1.2
    have h2 : (s.1.1.map Fin.val).sum = l 1 + (σ 1).val - (posSum p.val 0 + 1) := s.2
    exact ⟨by omega, by omega⟩⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem card_remainder (n : ℕ) (p : Marked l σ g) :
    Nat.card (Remainder n p) =
      if p.val.card ≤ n ∧ posSum p.val 0 + 1 ≤ l 1 + (σ 1).val then
        binaryCount (n - p.val.card) g (l 1 + (σ 1).val - (posSum p.val 0 + 1))
      else 0 := by
  split_ifs with h
  · rw [Nat.card_congr (remEquiv n p h), Nat.card_eq_fintype_card, Fintype.card_subtype]
    rfl
  · have : IsEmpty (Remainder n p) :=
      ⟨fun q => h ⟨by have := q.property.1; omega, by have := q.property.2; omega⟩⟩
    exact Nat.card_of_isEmpty

end

end FixedRank.Thin

