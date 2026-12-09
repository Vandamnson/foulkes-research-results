import Diagonal.Scalar
import Diagonal.Swap

/-! Integrate a product of translated one-dimensional factors first over
the free coordinates. The anchored coordinate stays at the translation. -/
namespace FixedRank.Diagonal
open Extraction Finset
noncomputable section
variable {r : ℕ}

def box (t : ℝ) (u : Fin (r+1) → ℝ) (s : ℝ) (θ : Fin r → ℝ) : ℂ :=
  ∏ i, atom t (u i) ((Fin.cons 0 θ : Fin (r+1) → ℝ) i + s)

theorem box_split (t : ℝ) (u : Fin (r+1) → ℝ) (s : ℝ) (θ : Fin r → ℝ) :
    box t u s θ = atom t (u 0) s * ∏ i : Fin r, atom t (u i.succ) (θ i + s) := by
  simp only [box, Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ, zero_add]

theorem box_continuous (t : ℝ) (u : Fin (r+1) → ℝ) :
    Continuous (Function.uncurry (box t u)) := by
  change Continuous (fun z : ℝ × (Fin r → ℝ) => box t u z.1 z.2)
  simp only [box_split, atom]
  fun_prop

theorem box_average (t : ℝ) (u : Fin (r+1) → ℝ) :
    average r (fun θ => mean (fun s => box t u s θ)) =
      mean (fun s => atom t (u 0) s *
        ∏ i : Fin r, mean (fun x => atom t (u i.succ) (x+s))) := by
  rw [swap_mean _ (box_continuous t u)]
  refine congrArg mean (funext fun s => ?_)
  rw [show box t u s = _ from funext (box_split t u s), average_const_mul]
  congr 1
  exact average_prod_separated (fun i : Fin r => fun x => atom t (u i.succ) (x+s))
    (fun i => (atom_continuous _ _).comp (continuous_id.add continuous_const))

theorem mean_dist {F G : ℝ → ℂ} {M : ℝ} (hF : Continuous F) (hG : Continuous G)
    (h : ∀ s, ‖F s - G s‖ ≤ M) : ‖mean F - mean G‖ ≤ M := by
  have he : mean (fun s => F s - G s) = mean F - mean G := by
    unfold mean
    rw [intervalIntegral.integral_sub (hF.intervalIntegrable _ _) (hG.intervalIntegrable _ _),
      sub_div]
  rw [← he]
  exact mean_norm_le _ h

end
end FixedRank.Diagonal
