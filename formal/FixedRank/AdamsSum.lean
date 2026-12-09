import FixedRank.Adams
import FixedRank.TailAlt
import FixedRank.SlotBase

/-! Apply the progression cancellation after clearing the full Weyl
denominator. Taking a whole multiplicity layer at once is essential. -/
namespace FixedRank
open Finset
variable {d : ℕ}

theorem tailAlt_remove (m : ℕ) (w : Shape d) (p : Exponent d)
    (σ : Equiv.Perm (Fin (d+2))) :
    removeWeight (tailArg p σ) m w = tailArg (removeWeight p m w) σ := by
  funext i
  simp only [removeWeight,tailArg]
  omega

theorem tailAlt_recurrence (b k : ℕ) (p : Exponent d) (W : Exponent d → ℕ)
    (G : ℕ → Exponent d → ℕ)
    (h : ∀ y, k * W y = ∑ m ∈ Icc 1 k, ∑ w ∈ monomials d b,
      G m (removeWeight y m w)) :
    (k : ℤ) * tailAlt W p =
      ∑ m ∈ Icc 1 k, ∑ w ∈ monomials d b, tailAlt (G m) (removeWeight p m w) := by
  unfold tailAlt
  rw [mul_sum]
  have ht (σ : Equiv.Perm (Fin (d+2))) :
      (k : ℤ) * ((Equiv.Perm.sign σ : ℤ) * W (tailArg p σ)) =
      ∑ m ∈ Icc 1 k, ∑ w ∈ monomials d b,
        (Equiv.Perm.sign σ : ℤ) * (G m (tailArg (removeWeight p m w) σ) : ℤ) := by
    rw [mul_left_comm,← Nat.cast_mul,h]
    simp only [Nat.cast_sum,mul_sum,tailAlt_remove]
  simp_rw [ht]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_comm

theorem tailAlt_zero_of_recurrence {b k : ℕ} (p : Exponent d) (hp : StrictAnti p)
    (hb : p 0 < (b : ℤ)) (hk : 0 < k)
    (W : Exponent d → ℕ) (G : ℕ → Exponent d → ℕ)
    (h : ∀ y, k * W y = ∑ m ∈ Icc 1 k, ∑ w ∈ monomials d b,
      G m (removeWeight y m w))
    (hs : ∀ m (y : Exponent d) (τ : Equiv.Perm (Fin (d+1))), G m (y ∘ τ) = G m y)
    (hn : ∀ m y, G m y ≠ 0 → ∀ i, 0 ≤ y i) :
    tailAlt W p = 0 := by
  have hzero : (k : ℤ) * tailAlt W p = 0 := by
    rw [tailAlt_recurrence b k p W G h]
    refine sum_eq_zero fun m hm => ?_
    exact adams_width_zero p hp hb (mem_Icc.mp hm).1 (tailAlt (G m))
      (tailAlt_alternating _ (hs m)) (tailAlt_lower _ (hn m))
  exact (mul_eq_zero.mp hzero).resolve_left (by omega)

end FixedRank
