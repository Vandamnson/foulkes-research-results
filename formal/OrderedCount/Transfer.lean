import OrderedCount.BoxWord
import OrderedCount.Decrement
import OrderedCount.Stair

namespace FixedRank.OrderedCount
open BinaryBridge
variable {h d D j k m : ℕ}

theorem below (hh : 1 ≤ h) (hj : 2*j ≤ h*D) (hk : k ≤ j+m) :
    (j+1)^m * Nat.card (Word D h k) ≤ (j+h)^m * Nat.card (Word D h j) := by
  have hp : j+1 ≤ j+h := by omega
  by_cases hkj : k ≤ j
  · exact Nat.mul_le_mul (Nat.pow_le_pow_left hp _) (word_unimodal hkj (by omega))
  · have h0 := decrement_steps (d:=D) (j:=j) hh (k-j)
    rw [Nat.add_sub_of_le (by omega : j ≤ k)] at h0
    have he : m = (m-(k-j))+(k-j) := by omega
    calc
      _ = (j+1)^(m-(k-j)) * ((j+1)^(k-j) * Nat.card (Word D h k)) := by
        rw [← Nat.mul_assoc,← pow_add,← he]
      _ ≤ (j+h)^(m-(k-j)) * ((j+h)^(k-j) * Nat.card (Word D h j)) :=
        Nat.mul_le_mul (Nat.pow_le_pow_left hp _) h0
      _ = _ := by rw [← Nat.mul_assoc,← pow_add,← he]

theorem ordered_transfer (hh : 1 ≤ h) (hd : d ≤ D) (hj : 2*j ≤ h*d) (hk : k ≤ j+m)
    (s : ℕ) :
    ((d+1)^h * (j+1)^m) * Nat.card (Word D (s+h) k) ≤
      ((D+1)^s * (j+h)^m * (D+1)^h) * Nat.card (Word d h j) := by
  have hj' := hj.trans (Nat.mul_le_mul_left h hd)
  have hdel := word_delete s (fun i (hi : i ≤ k) => below hh hj' (hi.trans hk))
  have hcap := word_enlarge hd hj
  calc
    _ = (d+1)^h * ((j+1)^m * Nat.card (Word D (s+h) k)) := Nat.mul_assoc _ _ _
    _ ≤ (d+1)^h * ((D+1)^s * ((j+h)^m * Nat.card (Word D h j))) :=
      Nat.mul_le_mul_left _ hdel
    _ = ((D+1)^s * (j+h)^m) * ((d+1)^h * Nat.card (Word D h j)) := by ac_rfl
    _ ≤ ((D+1)^s * (j+h)^m) * ((D+1)^h * Nat.card (Word d h j)) :=
      Nat.mul_le_mul_left _ hcap
    _ = _ := (Nat.mul_assoc _ _ _).symm

theorem partition_transfer {a b r : ℕ} (ha : a = h+16) (hh : 1 ≤ h)
    (hd : d ≤ b+a) (hj : 2*j ≤ h*d) (hk : r+a*(a-1)/2 ≤ j+m) :
    ((d+1)^h * (j+1)^m) * (a.factorial * binaryCount a b r) ≤
      ((b+a+1)^16 * (j+h)^m * (b+a+1)^h) * Nat.card (Word d h j) := by
  have hs := staircase a b r
  have he : a = 16+h := by omega
  have hW : Nat.card (Word (b+a) a (r+a*(a-1)/2)) =
      Nat.card (Word (b+a) (16+h) (r+a*(a-1)/2)) :=
    congrArg (fun n => Nat.card (Word (b+a) n (r+a*(a-1)/2))) he
  rw [hW] at hs
  exact (Nat.mul_le_mul_left _ hs).trans (ordered_transfer hh hd hj hk 16)

end FixedRank.OrderedCount
