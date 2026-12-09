import ManyEuler.Geometric

/-! Each new direction contributes its scale times the volume of
the previous box. The resulting exponent is four times the total
volume minus four, regardless of the number of coordinates. -/
namespace FixedRank.ManyEuler
open Finset DoubleEuler
variable {d : ℕ}

theorem rectangle {D : Fin d → ℕ} (hD : ∀ i, 0 < D i) (a k : ℕ) :
    ∏ z : Fin d → Fin (k+1), geom a (activity D z) ≤
      ((a:ℝ)+1)*Real.exp (4*(volume D-1)) := by
  induction d with
  | zero =>
    have h : geom a 1 = (a+1:ℝ) := by simp [geom]
    simp [activity,volume,h]
  | succ d ih =>
    let F := fun i : Fin d => D i.succ
    have hf : ∀ i, 0 < F i := fun i => hD i.succ
    have hv : volume D = ((D 0:ℝ)+1)*volume F := by
      rw [volume,Fin.prod_univ_succ]; rfl
    rw [split]
    refine le_trans (prod_le_prod₀ (fun z _ => prod_nonneg fun j _ => geom_nonneg
      (mul_nonneg (activity_pos F z).le (pow_nonneg (radius_pos D 0).le _)) _)
      (fun z _ => line (hD 0) (activity_pos F z).le (activity_le hf z) a k)) ?_
    rw [prod_mul_distrib,← Real.exp_sum,← sum_mul]
    have hs := mul_le_mul_of_nonneg_right (activity_sum hf k) (by positivity : (0:ℝ) ≤ 4*D 0)
    refine (mul_le_mul (ih hf) (Real.exp_le_exp.mpr hs) (Real.exp_pos _).le (by positivity)).trans ?_
    rw [mul_assoc,← Real.exp_add,hv]
    apply le_of_eq
    congr 2
    ring

end FixedRank.ManyEuler
