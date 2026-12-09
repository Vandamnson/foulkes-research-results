import Proxy.Support
import Proxy.Relative

/-! A single weighted error per alphabet controls a whole set of shapes.
The error is computed from the unsymmetrized characters and the specified
finite Gaussian polynomials. It has no dependence on the shape. -/
namespace FixedRank.Proxy
open Finset Extraction
noncomputable section
variable {d a g R : ℕ}

def weightedError (d a g R : ℕ) (C μ t : ℝ) : ℝ :=
  (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ)⁻¹ *
    deviation (tiltedCharacter a g (fun _ => 1)) (model (window (d+2) (a*g) R) C μ t)

theorem window_relative {l : Shape (d+1)} (hl : IsShape a g l) (hR : a*g + (d+2) ≤ R)
    {C μ t B ε : ℝ} (hC : 0 < C) (ht : 0 < t) (hε : 0 ≤ ε)
    (hg : ∀ i j, i < j → gaussianGap (fun i => (l i : ℝ)) i j ≤ B * t)
    (he : weightedError d a g R C μ t ≤
        ε * C * gaussShift (fun i => (l i : ℝ)) μ t 1 * floorScale (d+2) t B) :
    |(coeff a g l : ℝ) - mainTerm l C μ t| ≤ ε * mainTerm l C μ t := by
  apply ordinary_relative hl (window (d+2) (a*g) R) _ _ hC ht hε hg he
  · rw [hl.2]
    exact window_total
  · rw [← hl.2] at hR ⊢
    exact atom_mem_window l hR

theorem compare_window {l : Shape (d+1)} (hl : IsShape a g l) (hR : a*g + (d+2) ≤ R)
    {C D μ ν t u B ε : ℝ} (hC : 0 < C) (hD : 0 < D) (ht : 0 < t) (hu : 0 < u) (hε : 0 ≤ ε)
    (hg : ∀ i j, i < j → gaussianGap (fun i => (l i : ℝ)) i j ≤ B * t)
    (hh : ∀ i j, i < j → gaussianGap (fun i => (l i : ℝ)) i j ≤ B * u)
    (hs : weightedError d a g R C μ t ≤
        ε * C * gaussShift (fun i => (l i : ℝ)) μ t 1 * floorScale (d+2) t B)
    (hf : weightedError d g a R D ν u ≤
        ε * D * gaussShift (fun i => (l i : ℝ)) ν u 1 * floorScale (d+2) u B)
    (hm : (1+ε) * mainTerm l C μ t ≤ (1-ε) * mainTerm l D ν u) :
    Compare a g l := by
  have hl' : IsShape g a l := ⟨hl.1, hl.2.trans (Nat.mul_comm _ _)⟩
  have hR' : g*a + (d+2) ≤ R := by rw [Nat.mul_comm g]; exact hR
  have h1 := (abs_le.mp (window_relative hl hR hC ht hε hg hs)).2
  have h2 := (abs_le.mp (window_relative hl' hR' hD hu hε hh hf)).1
  have hr : (coeff a g l : ℝ) ≤ (coeff g a l : ℝ) := by linarith only [h1, h2, hm]
  unfold Compare
  exact_mod_cast hr

end
end FixedRank.Proxy
