import Diagonal.Separate
import Diagonal.Project

/-! An explicit estimate for each anchored Fourier coefficient. Its error
is independent of the frequency as long as the total is fixed. -/
namespace FixedRank.Diagonal
open Extraction
noncomputable section
variable {r : ℕ}

def diagonalError (r : ℕ) (t : ℝ) : ℝ :=
  err (((r+1 : ℕ) : ℝ)*t) (Real.pi / ((r+1 : ℕ) : ℝ)) + freeError r t

theorem projected_frequency {t : ℝ} (ht : 1 ≤ t) (μ : ℝ) (k : Fin (r+1) → ℤ)
    (hk : (∑ i, (k i : ℝ)) = ((r+1 : ℕ) : ℝ) * μ) :
    ‖(mass (((r+1 : ℕ) : ℝ)*t) : ℂ) * average r (projected t μ k) -
      (mass t : ℂ) ^ (r+1) * (Proxy.gauss k μ t : ℂ)‖ ≤ diagonalError r t := by
  have h₁ := project (by linarith : 0 < t) μ k hk
  rw [norm_sub_rev] at h₁
  have h₂ := separate ht (fun i => (k i : ℝ) - μ)
  rw [full_product] at h₂
  have h := dist_triangle ((mass (((r+1 : ℕ) : ℝ)*t) : ℂ) * average r (projected t μ k))
    (average r (fun θ => mean (fun s => box t (fun i => (k i : ℝ) - μ) s θ)))
    ((mass t : ℂ) ^ (r+1) * (Proxy.gauss k μ t : ℂ))
  simp only [dist_eq_norm_sub] at h
  exact h.trans (add_le_add h₁ h₂)

end
end FixedRank.Diagonal
