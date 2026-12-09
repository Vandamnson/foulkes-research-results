import Extraction.Anchor
import Extraction.Factor
import Extraction.Comparison

/-! The coefficient at fixed outer count is the integral of the
ordinary tilted character times the Weyl denominator. Only the
independent angle coordinates are integrated. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
variable {d a g : ℕ}

def signedFunction (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ)
    (θ : Fin (d+1) → ℝ) : ℂ :=
  let φ := Fin.cons 0 θ
  tiltedCharacter a g x φ *
    (∏ j, ∏ i ∈ univ.filter (· < j), (1 - torusPoint x φ j / torusPoint x φ i)) *
    (phase φ l)⁻¹

theorem signed_integral {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    average (d+1) (signedFunction a g l x) = (mon x l : ℂ) * (coeff a g l : ℂ) := by
  have he : signedFunction a g l x = fun θ => expandedIntegrand a g l x (Fin.cons 0 θ) :=
    funext fun θ => (expanded_factor a g l x (Fin.cons 0 θ) hx).symm
  rw [he]
  exact average_anchored hl x hx

theorem normalized_signed {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    (average (d+1) (signedFunction a g l x)).re / H a g x = density a g l x := by
  rw [signed_integral hl x hx]
  change ((mon x l : ℂ) * (((coeff a g l : ℝ) : ℂ))).re / _ = _
  rw [← Complex.ofReal_mul]
  rfl

theorem signed_compare {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    Compare a g l ↔ (average (d+1) (signedFunction a g l x)).re ≤
      (average (d+1) (signedFunction g a l x)).re := by
  have ht : IsShape g a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a g)⟩
  rw [signed_integral hl x hx, signed_integral ht x hx]
  have hr (k : ℤ) : ((mon x l : ℂ) * (k : ℂ)).re = mon x l * (k : ℝ) := by
    rw [← Complex.ofReal_intCast, ← Complex.ofReal_mul]
    rfl
  rw [hr, hr, mul_le_mul_iff_right₀ (mon_pos x l hx)]
  unfold Compare
  exact_mod_cast (Iff.rfl : coeff a g l ≤ coeff g a l ↔ _)

end
end FixedRank.Extraction
