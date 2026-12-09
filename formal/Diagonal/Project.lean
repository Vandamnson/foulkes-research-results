import Diagonal.Formula
import Diagonal.Box
import Diagonal.Truncate

/-! Integrating first in the common shift. With one angle fixed at zero,
the mean angle stays at least π/n from both ends of the integration interval. -/
namespace FixedRank.Diagonal
open Extraction Moments Conditioned
noncomputable section
variable {r : ℕ}

def projected (t μ : ℝ) (k : Fin (r+1) → ℤ) (θ : Fin r → ℝ) : ℂ :=
  kernel t μ (Fin.cons 0 θ : Fin (r+1) → ℝ) * shiftMode k (Fin.cons 0 θ)

theorem projected_continuous (t μ : ℝ) (k : Fin (r+1) → ℤ) :
    Continuous (projected t μ k) := by
  have h : Continuous (kernel (n := r+1) t μ) := by
    unfold kernel center avg wave
    fun_prop
  exact (h.comp continuous_anchor).mul ((shiftMode_continuous k).comp continuous_anchor)

theorem projected_mean (t μ : ℝ) (k : Fin (r+1) → ℤ)
    (hk : (∑ i, (k i : ℝ)) = ((r+1 : ℕ) : ℝ) * μ) (θ : Fin r → ℝ) :
    mean (fun s => box t (fun i => (k i : ℝ) - μ) s θ) =
      projected t μ k θ * part (((r+1 : ℕ) : ℝ)*t) 0 (avg (Fin.cons 0 θ : Fin (r+1) → ℝ)) := by
  simp only [box, split_atom t μ k hk, projected, part, mean, intervalIntegral.integral_const_mul,
    mul_div_assoc]

theorem project {t : ℝ} (ht : 0 < t) (μ : ℝ) (k : Fin (r+1) → ℤ)
    (hk : (∑ i, (k i : ℝ)) = ((r+1 : ℕ) : ℝ) * μ) :
    ‖average r (fun θ => mean (fun s => box t (fun i => (k i : ℝ) - μ) s θ)) -
        (mass (((r+1 : ℕ) : ℝ)*t) : ℂ) * average r (projected t μ k)‖ ≤
      err (((r+1 : ℕ) : ℝ)*t) (Real.pi / ((r+1 : ℕ) : ℝ)) := by
  let q := ((r+1 : ℕ) : ℝ)*t
  have hq : 0 < q := by unfold q; positivity
  have ha : Continuous (fun θ : Fin r → ℝ => avg (Fin.cons 0 θ : Fin (r+1) → ℝ)) := by
    have hc : Continuous (avg (n := r+1)) := by unfold avg; fun_prop
    exact hc.comp continuous_anchor
  simp_rw [projected_mean t μ k hk]
  rw [← average_const_mul]
  refine average_dist_le_on ((projected_continuous t μ k).mul ((continuous_part q 0).comp ha))
    (continuous_const.mul (projected_continuous t μ k)) ?_
  intro θ hθ
  have h0 : (mass q : ℂ) = full q 0 := by simp [full]
  have h1 : ‖projected t μ k θ‖ ≤ 1 := by
    rw [projected, norm_mul, shiftMode_norm, mul_one]
    exact kernel_norm ht _ _
  change ‖projected t μ k θ * part q 0 _ - (mass q : ℂ) * projected t μ k θ‖ ≤ _
  rw [h0, mul_comm (full q 0), ← mul_sub, norm_mul]
  refine (mul_le_of_le_one_left (norm_nonneg _) h1).trans
    (part_bound hq (by positivity) 0 _ ?_)
  simpa only [Nat.cast_add, Nat.cast_one] using avg_anchor θ (fun i => abs_le.mpr (hθ i))

end
end FixedRank.Diagonal
