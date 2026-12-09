import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace FixedRank.Thin

open Finset

variable {R : Type*} [CommRing R]

/-- The product `(1 - q) (1 - q^2) ⋯ (1 - q^n)`. -/
def denom (q : R) (n : ℕ) : R := ∏ i ∈ range n, (1 - q ^ (i + 1))

theorem denom_zero (q : R) : denom q 0 = 1 := by
  unfold denom
  rw [prod_range_zero]

theorem denom_succ (q : R) (n : ℕ) : denom q (n + 1) = denom q n * (1 - q ^ (n + 1)) := by
  unfold denom
  rw [prod_range_succ]

theorem gaussian_product (q : R) (G : ℕ → ℕ → R) (h0 : ∀ a, G 0 a = 1)
    (h1 : ∀ b, G b 0 = 1)
    (hs : ∀ b a, G (b + 1) (a + 1) = G (b + 1) a + q ^ (a + 1) * G b (a + 1))
    (b a : ℕ) : G b a * denom q b * denom q a = denom q (b + a) := by
  induction b generalizing a with
  | zero =>
    rw [h0, denom_zero, zero_add, one_mul, one_mul]
  | succ b ihb =>
    induction a with
    | zero =>
      rw [h1, denom_zero, add_zero, one_mul, mul_one]
    | succ a iha =>
      rw [hs]
      calc (G (b + 1) a + q ^ (a + 1) * G b (a + 1)) * denom q (b + 1) * denom q (a + 1)
          = (G (b + 1) a * denom q (b + 1) * denom q a) * (1 - q ^ (a + 1))
            + q ^ (a + 1) * ((G b (a + 1) * denom q b * denom q (a + 1)) * (1 - q ^ (b + 1))) := by
            rw [denom_succ q b, denom_succ q a]
            ring
        _ = denom q (b + 1 + a) * (1 - q ^ (a + 1))
            + q ^ (a + 1) * (denom q (b + (a + 1)) * (1 - q ^ (b + 1))) := by
            rw [iha, ihb (a + 1)]
        _ = denom q (b + 1 + a) * ((1 - q ^ (a + 1)) + q ^ (a + 1) * (1 - q ^ (b + 1))) := by
            rw [show b + (a + 1) = b + 1 + a by omega]
            ring
        _ = denom q (b + 1 + a) * (1 - q ^ (b + 1 + a + 1)) := by
            rw [show b + 1 + a + 1 = (a + 1) + (b + 1) by omega, pow_add q (a + 1) (b + 1)]
            ring
        _ = denom q (b + 1 + (a + 1)) := by
            rw [show b + 1 + (a + 1) = b + 1 + a + 1 by omega, denom_succ q (b + 1 + a)]

end FixedRank.Thin

