import AnchorClasses.Dimension

namespace FixedRank.AnchorClasses
open BinaryBridge
noncomputable section
variable {h d r : ℕ} {K V : Type*} [Field K] [CharZero K]
  [AddCommGroup V] [Module K V] [Module.Finite K V]

theorem ordered_bound (hd : 0 < d) (hr : 2*r ≤ (h+4)*d)
    (pad : (Slot (h+4) → K) → K)
    (hpad : ∀ z : ℕ → K, Function.Injective z → pad (evalAt z 1) ≠ 0)
    (L : (Slot (h+4) → K) → V →ₗ[K] K)
    (hV : ∀ (p : Path d (h+4) r) E U, Edges d 0 p.val.val [] E U →
      ∀ e : Tests (h+4), ∃ v : V, ∀ x, L x v = joint pad E (fun i => e i) x) :
    Nat.card (Word d h (min r (h*d/2))) ≤
      (h+1) * ((h+4).factorial * Module.finrank K V) := by
  rw [Nat.add_mul] at hr
  exact (path_count (by omega : 2 * min r (h*d/2) ≤ h*d) (min_le_left _ _)
    (by omega : r ≤ min r (h*d/2) + 2*d)).trans
      (Nat.mul_le_mul_left _ (dim_bound hd pad hpad L hV))

end
end FixedRank.AnchorClasses
