import FixedRank.Marked
import Mathlib.Data.Nat.Log
import Errors.ScalarDrop

namespace FixedRank.Placement

open Errors

/-- A polynomial factor `(a+2)^C` is absorbed by the geometric growth of
`noOnesCount` once the degree gap is large enough. -/
theorem polynomial_absorb {n N r a C : ℕ} (hr : N ≤ r)
    (hd : (C+1)*(Nat.log 2 (a+2)+1)*(4*r.sqrt+5) ≤ N-n) :
    (a+2)^C * noOnesCount n ≤ noOnesCount N := by
  have hab : a+2 < 2^(Nat.log 2 (a+2)+1) :=
    Nat.lt_pow_succ_log_self (by decide) _
  have hpos : 0 < (C+1)*(Nat.log 2 (a+2)+1) :=
    Nat.mul_pos (Nat.succ_pos _) (Nat.succ_pos _)
  have hJle : 4*r.sqrt+5 ≤ N-n :=
    le_trans (Nat.le_mul_of_pos_left _ hpos) hd
  have hdiv : (C+1)*(Nat.log 2 (a+2)+1) ≤ (N-n)/(4*r.sqrt+5) :=
    (Nat.le_div_iff_mul_le (by omega)).mpr hd
  have hexp : (Nat.log 2 (a+2)+1)*C ≤ (N-n)/(4*r.sqrt+5) := by
    calc (Nat.log 2 (a+2)+1)*C = C*(Nat.log 2 (a+2)+1) := Nat.mul_comm _ _
      _ ≤ (C+1)*(Nat.log 2 (a+2)+1) := Nat.mul_le_mul (Nat.le_succ C) le_rfl
      _ ≤ (N-n)/(4*r.sqrt+5) := hdiv
  calc (a+2)^C * noOnesCount n
      ≤ (2^(Nat.log 2 (a+2)+1))^C * noOnesCount n :=
        Nat.mul_le_mul (Nat.pow_le_pow_left hab.le C) le_rfl
    _ = 2^((Nat.log 2 (a+2)+1)*C) * noOnesCount n := by rw [← pow_mul]
    _ ≤ 2^((N-n)/(4*r.sqrt+5)) * noOnesCount n :=
        Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) hexp) le_rfl
    _ ≤ noOnesCount N := marked_geometric hr hJle

/-- Fiber version: the scalar fiber injects into `noOnes (M-u-h*k)`. -/
theorem fiber_absorb {h k M u N r a C : ℕ} (hr : N ≤ r)
    (hd : (C+1)*(Nat.log 2 (a+2)+1)*(4*r.sqrt+5) ≤ N-(M-u-h*k)) :
    (a+2)^C * Nat.card (ScalarFiber h k M u) ≤ noOnesCount N :=
  le_trans (Nat.mul_le_mul le_rfl (scalar_card_le h k M u)) (polynomial_absorb hr hd)

end FixedRank.Placement
