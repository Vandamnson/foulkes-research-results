import Cross.Slice
import Thin.Gaussian

/-! The coefficient of the shifted Gaussian series counts binary remainders.
The shift also forces the count to vanish below the required head weight. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section
variable {d g n : ℕ}

def rectSeries (p : Pool n g d) : PowerSeries ℤ :=
  PowerSeries.X^(posSum p.val 0) * gaussian (n-p.val.card) g

private def rectEquiv (p : Pool n g d) (r : ℕ) (v : Exponent d)
    (hv : ∀ i : Fin (d+1), (posSum p.val i.succ : ℤ) = v i)
    (hr : posSum p.val 0 ≤ r) :
    group p r v ≃ {q : Sym (Fin (g+1)) (n-p.val.card) //
      binaryWeight q = r - posSum p.val 0} where
  toFun q := ⟨q.val.val, by have := q.val.property; omega⟩
  invFun q := ⟨⟨q.val, by have := q.property; omega⟩, hv⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem rect_count (p : Pool n g d) (r : ℕ) (v : Exponent d) :
    (Nat.card (group p r v) : ℤ) =
      if (∀ i : Fin (d+1), (posSum p.val i.succ : ℤ) = v i) then
        PowerSeries.coeff r (rectSeries p) else 0 := by
  split_ifs with hv
  · rw [rectSeries, PowerSeries.coeff_X_pow_mul']
    split_ifs with hr
    · rw [gaussian_coeff, Nat.card_congr (rectEquiv p r v hv hr),
        Nat.card_eq_fintype_card, Fintype.card_subtype]
      rfl
    · have : IsEmpty (group p r v) :=
        ⟨fun q => hr (by have := q.val.property; omega)⟩
      rw [Nat.card_of_isEmpty, Nat.cast_zero]
  · have : IsEmpty (group p r v) := ⟨fun q => hv q.property⟩
    rw [Nat.card_of_isEmpty, Nat.cast_zero]

end
end FixedRank.Cross
