import OrderedCount.Transfer
import BinaryLift.Bound
import Extraction.Upper

/-! Remove the factorial cost of recovering the ordered vectors against
the staircase injection. This estimate includes the central binary
coefficient, where a difference of equal-sized weights is delicate. -/
namespace FixedRank.OrderedCount
open BinaryBridge BinaryLift
variable {a b h d B r s j m : ℕ}

theorem cancel_cost (ha : a = h+16) : (h+1) * (h+4).factorial ≤ a.factorial := by
  calc
    _ ≤ (h+4+1) * (h+4).factorial := Nat.mul_le_mul_right _ (by omega)
    _ = (h+4+1).factorial := (Nat.factorial_succ _).symm
    _ ≤ a.factorial := Nat.factorial_le (by omega)

theorem cancel (A C P W M : ℕ) (ha : a = h+16)
    (hp : A * (a.factorial * P) ≤ C * W)
    (hw : W ≤ (h+1)*((h+4).factorial*M)) :
    A * P ≤ C * M := by
  apply Nat.le_of_mul_le_mul_left _ (Nat.factorial_pos a)
  calc
    _ = A * (a.factorial * P) := by ac_rfl
    _ ≤ C * W := hp
    _ ≤ C * ((h+1) * ((h+4).factorial * M)) := Nat.mul_le_mul_left C hw
    _ = C * (((h+1)*(h+4).factorial)*M) := by ac_rfl
    _ ≤ C * (a.factorial * M) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (cancel_cost ha))
    _ = _ := by ac_rfl

theorem binary_compare (ha : a = h+16) (hh : 1 ≤ h) (hd : d + 8*a = B)
    (hB : 36*a ≤ B) (hb : B ≤ b)
    {l : Shape 2} (hl : IsShape B a l) (hz : l 2 = 0)
    (hl1 : l 1 = s + twist (h+4) B) (hj : j = min s (h*d/2))
    (hk : r+a*(a-1)/2 ≤ j+m) :
    (((d+1)^h * (j+1)^m : ℕ) : ℤ) * binaryCount a b r ≤
      (((b+a+1)^16 * (j+h)^m * (b+a+1)^h : ℕ) : ℤ) * coeff B a l := by
  have ht := binary_target ha hd hB hl hz hl1
  rw [← hj,← Int.toNat_of_nonneg (Extraction.coeff_nonneg hl)] at ht
  have hw : Nat.card (Word d h j) ≤ (h+1)*((h+4).factorial*(coeff B a l).toNat) := by
    exact_mod_cast ht
  have hp := partition_transfer ha hh (by omega : d ≤ b+a) (by omega : 2*j ≤ h*d) hk
  have hnat := cancel _ _ _ _ _ ha hp hw
  rw [← Int.toNat_of_nonneg (Extraction.coeff_nonneg hl)]
  exact_mod_cast hnat

end FixedRank.OrderedCount
