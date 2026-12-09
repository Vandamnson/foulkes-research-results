import Allocation.Assignment

/-! Allocate a third of the available size to each of the fixed cost,
the transverse mass, and the scalar partition estimate. -/
namespace FixedRank.Capture
open Allocation Placement Errors

theorem separation_for {d a v r C : ℕ}
    (ha : 3 * (width d * width d) ≤ a)
    (hv : v * (3 * (width d + 5)) ≤ a)
    (hr : (Nat.sqrt r + 1) * (Nat.log 2 (a+2) + 1) * (15 * (C+1)) ≤ a) :
    5*v + overhead d v + buffer a r C ≤ a := by
  have hvar : 3 * (5*v + width d * v) ≤ a := by
    calc
      _ = v * (3 * (width d + 5)) := by ring
      _ ≤ a := hv
  have hbuf : 3 * buffer a r C ≤ a := by
    unfold buffer
    calc
      _ ≤ 3 * ((C+1) * (Nat.log 2 (a+2) + 1) * (5 * (Nat.sqrt r + 1))) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (by omega))
      _ = (Nat.sqrt r + 1) * (Nat.log 2 (a+2) + 1) * (15 * (C+1)) := by ring
      _ ≤ a := hr
  unfold overhead
  omega

theorem separation {d a v r : ℕ}
    (ha : 3 * (width d * width d) ≤ a)
    (hv : v * (3 * (width d + 5)) ≤ a)
    (hr : (Nat.sqrt r + 1) * (Nat.log 2 (a+2) + 1) * 795 ≤ a) :
    5*v + overhead d v + buffer a r 52 ≤ a :=
  separation_for (C := 52) ha hv hr

end FixedRank.Capture
