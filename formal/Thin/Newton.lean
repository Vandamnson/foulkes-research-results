import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! The finite q-binomial product directly from the rectangle recurrence.
The variable q need not be invertible. -/

namespace FixedRank.Thin
open Finset
variable {R : Type*} [CommRing R]

private theorem triangle_step (j : ℕ) :
    (j+1)*(j+1+1)/2 = j*(j+1)/2 + (j+1) := by
  rw [show (j+1)*(j+1+1) = j*(j+1) + 2*(j+1) by ring]
  omega

theorem newton (q z : R) (G : ℕ → ℕ → R)
    (h0 : ∀ a, G 0 a = 1) (h1 : ∀ b, G b 0 = 1)
    (hs : ∀ b a, G (b+1) (a+1) = G (b+1) a + q^(a+1) * G b (a+1))
    (n : ℕ) :
    (∏ i ∈ range n, (1 - z*q^(i+1))) =
      ∑ j ∈ range (n+1), (-1 : R)^j * z^j * q^(j*(j+1)/2) * G j (n-j) := by
  let p (j : ℕ) := (-1 : R)^j * z^j * q^(j*(j+1)/2)
  let C (n j : ℕ) := p j * G j (n-j)
  have hp (j : ℕ) : p (j+1) = -(p j * (z*q^(j+1))) := by
    unfold p
    rw [triangle_step, pow_add q, pow_succ (-1 : R) j, pow_succ z j]
    ring
  have hmid (n j : ℕ) (hj : j < n) :
      C (n+1) (j+1) = C n (j+1) - C n j * (z*q^(n+1)) := by
    have hq : q^(n+1) = q^(j+1) * q^(n-(j+1)+1) := by
      rw [← pow_add, show j+1+(n-(j+1)+1) = n+1 by omega]
    unfold C
    rw [show n+1-(j+1) = n-(j+1)+1 by omega, hs,
      show n-j = n-(j+1)+1 by omega, hp, hq]
    ring
  have hlast (n : ℕ) : C (n+1) (n+1) = -(C n n * (z*q^(n+1))) := by
    simp only [C, Nat.sub_self, h1, mul_one, hp]
  have hfirst (n : ℕ) : C (n+1) 0 = C n 0 := by simp only [C, h0]
  change (∏ i ∈ range n, (1 - z*q^(i+1))) = ∑ j ∈ range (n+1), C n j
  induction n with
  | zero => simp [C, p, h0]
  | succ n ih =>
    have hi : (∑ j ∈ range n, C (n+1) (j+1)) =
        (∑ j ∈ range n, C n (j+1)) - (∑ j ∈ range n, C n j) * (z*q^(n+1)) := by
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
      exact sum_congr rfl fun j hj => hmid n j (mem_range.mp hj)
    rw [prod_range_succ, ih, mul_sub, mul_one]
    conv_rhs => rw [sum_range_succ', sum_range_succ, hi, hlast, hfirst]
    conv_lhs => lhs; rw [sum_range_succ']
    conv_lhs => rhs; lhs; rw [sum_range_succ]
    ring

end FixedRank.Thin
