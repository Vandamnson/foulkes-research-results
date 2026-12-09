import Thin.Alphabet
import Mathlib.Tactic.Ring

/-! Principal specialization by two-letter removal.
Scaling every letter by `c` scales `tableau` at `l` by `c ^ mass l`.
Removing the letters `1` and `q` from `1, q, …, q^(n+1)` gives the
`q^2`-shifted alphabet. -/
namespace FixedRank.Thin
open Finset
noncomputable section
variable {d : ℕ} {R : Type*} [CommRing R]

theorem tableau_map_mul (S : Finset (Shape d)) (c : R) (xs : List R) (l : Shape d) :
    tableau S (xs.map (c * ·)) l = c ^ (mass l) * tableau S xs l := by
  induction xs generalizing l with
  | nil =>
    show (if mass l = 0 then (1 : R) else 0) = c ^ (mass l) * (if mass l = 0 then 1 else 0)
    by_cases h : mass l = 0 <;> simp [h]
  | cons z zs ih =>
    show addLetter S (c * z) (tableau S (zs.map (c * ·))) l
      = c ^ (mass l) * addLetter S z (tableau S zs) l
    unfold addLetter
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    by_cases hi : Interlaces l m
    · rw [ite_eq_left hi, ite_eq_left hi, ih m]
      obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le (mass_le_of_interlaces_kernel hi)
      rw [hk, Nat.add_sub_cancel_left, pow_add, mul_pow]
      ring
    · rw [ite_eq_right hi, ite_eq_right hi, mul_zero]

/-- The list `1, q, …, q^(n-1)`. -/
def powers (q : R) : ℕ → List R
  | 0 => []
  | n + 1 => 1 :: (powers q n).map (q * ·)

theorem powers_add_two (q : R) (n : ℕ) :
    powers q (n + 2) = 1 :: q :: (powers q n).map (q ^ 2 * ·) := by
  show 1 :: ((1 :: (powers q n).map (q * ·)).map (q * ·)) = _
  rw [List.map_cons, List.map_map, mul_one]
  simp only [Function.comp_def, pow_two, mul_assoc]

theorem principal_remove_two {S : Finset (Shape d)} (hS : Downward S) (q : R) (n : ℕ)
    (l : Shape d) (hl : l ∈ S) :
    removeLetter S q (removeLetter S 1 (tableau S (powers q (n + 2)))) l
      = q ^ (2 * mass l) * tableau S (powers q n) l := by
  rw [powers_add_two, remove_two hS q 1 _ l hl, tableau_map_mul, ← pow_mul]

end
end FixedRank.Thin

