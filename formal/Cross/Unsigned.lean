import Cross.Rect
import Layers.Oversize

/-! Sum the rectangular contributions with the transverse alternant.
A surviving term uses at most the full weight of the joined rows. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section

def rawSeries (n g : ℕ) {d : ℕ} (t : Shape d) : PowerSeries ℤ :=
  ∑ p : Pool n g d, Layers.weightTerm t (tail (posSum p.val)) • rectSeries p

theorem raw_coeff (n g r : ℕ) {d : ℕ} (t : Shape d) :
    PowerSeries.coeff r (rawSeries n g t) =
      ∑ p : Pool n g d, Layers.weightTerm t (tail (posSum p.val)) *
        PowerSeries.coeff r (rectSeries p) := by
  rw [rawSeries, map_sum]
  exact sum_congr rfl fun p _ => by rw [map_smul, smul_eq_mul]

private theorem rest_bound {d n g r : ℕ} (p : Pool n g d) (q : rest p r) :
    r + mass (tail (posSum p.val)) ≤ n * g := by
  let s := joinRows p.val q.val.val
  have hc : s.val.card = n :=
    (joinRows_card p.val q.val.val).trans (by rw [q.val.property, Nat.add_sub_of_le p.property])
  have h1 : tail s.val.sum 0 = r :=
    (joinRows_second p.val q.val.val).trans q.property
  have h2 : tail (tail s.val.sum) = tail (posSum p.val) :=
    funext (joinRows_later p.val q.val.val)
  have hm := total_mass s.property
  rw [hc, mass_tail, mass_tail (tail s.val.sum), h1, h2] at hm
  omega

theorem raw_zero (n g r : ℕ) {d : ℕ} (t : Shape d) (h : n*g < r + mass t) :
    PowerSeries.coeff r (rawSeries n g t) = 0 := by
  rw [raw_coeff]
  refine sum_eq_zero fun p _ => ?_
  by_cases hw : Layers.weightTerm t (tail (posSum p.val)) = 0
  · rw [hw, zero_mul]
  have hm := Layers.weightTerm_mass _ _ hw
  let v : Exponent d := fun i => (posSum p.val i.succ : ℤ)
  have : IsEmpty (group p r v) := by
    refine ⟨fun q => ?_⟩
    have hb := rest_bound p q.val
    omega
  have he := rect_count p r v
  have hv : ∀ i : Fin (d+1), (posSum p.val i.succ : ℤ) = v i := fun _ => rfl
  rw [ite_eq_left hv, Nat.card_of_isEmpty, Nat.cast_zero] at he
  rw [← he, mul_zero]

end
end FixedRank.Cross
