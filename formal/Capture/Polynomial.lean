import Allocation.Assignment

/-! The finite record count, the loss from reserving a pair and the
two orientation constants together fit inside the scalar saving. -/
namespace FixedRank.Capture
open Allocation

theorem poly_le {d a r v : ℕ} {K : ℤ}
    (hd : d+3 ≤ a) (hr : r ≤ a^2) (hv : v ≤ a)
    (hK : 0 ≤ K) (hka : K ≤ (a : ℤ)+2) :
    ((((2*(r+v)+width d+2)^16 : ℕ) : ℤ) * ((v+1 : ℕ) : ℤ)^2) * (2*K) ≤
      (((a+2)^52 : ℕ) : ℤ) := by
  have hbase : 2*(r+v)+width d+2 ≤ (a+2)^3 := by
    unfold width
    have he : (a+2)^3 = a^3 + 6*a^2 + 12*a + 8 := by ring
    omega
  have h16 : (2*(r+v)+width d+2)^16 ≤ (a+2)^48 :=
    (Nat.pow_le_pow_left hbase 16).trans_eq (Nat.pow_mul (a+2) 3 16).symm
  have h2 : (v+1)^2 ≤ (a+2)^2 := Nat.pow_le_pow_left (by omega) 2
  have hprod : (((2*(r+v)+width d+2)^16 : ℕ) : ℤ) * ((v+1 : ℕ) : ℤ)^2 ≤
      (((a+2)^48 * (a+2)^2 : ℕ) : ℤ) := by
    exact_mod_cast Nat.mul_le_mul h16 h2
  have hk : 2*K ≤ (((a+2)^2 : ℕ) : ℤ) := by
    rw [Nat.pow_two, Nat.cast_mul]
    exact mul_le_mul (by omega) (by omega) hK (Nat.cast_nonneg _)
  refine (mul_le_mul hprod hk (mul_nonneg (by decide) hK) (Nat.cast_nonneg _)).trans_eq ?_
  rw [← Nat.cast_mul, ← Nat.pow_add, ← Nat.pow_add]

end FixedRank.Capture
