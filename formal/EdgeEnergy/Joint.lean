import EdgeEnergy.Contraction
import EdgeEnergy.Lines
import Conditioned.Cells

/-! Decay of the actual normalized geometric product on the principal torus. -/
namespace FixedRank.EdgeEnergy
open Finset Conditioned Extraction CompactEdge Real
open Concentration (Letters)
variable {a : ℕ} {z : ℝ} {x φ : Fin 3 → ℝ}

theorem joint_loss (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (hx0 : x 0 = 1) (hφ : φ 0 = 0) (α : ℝ) :
    ‖joint a z x φ α‖ ≤ exp (-(tri a (loss z (x 1) (x 2) α (φ 1) (φ 2)))/3) := by
  let f := loss z (x 1) (x 2) α (φ 1) (φ 2)
  have hs : tri a f = ∑ v : Letters 1 a, f (expandLetter v 1) (expandLetter v 2) := by
    rw [← tri_sum]
    exact ((cellEquiv 1 a).sum_comp
      (fun k => f (Saddle.power k 1) (Saddle.power k 2))).symm
  change _ ≤ exp (-(tri a f)/3)
  rw [joint,norm_prod,hs,← sum_neg_distrib,sum_div,Real.exp_sum]
  refine prod_le_prod₀ (fun _ _ => norm_nonneg _) fun v _ => ?_
  have hp := weightParam_bounds hz hz1 hx v
  have hw : weightParam z x v =
      x 1^(expandLetter v 1) * (z*x 2^(expandLetter v 2)) := by
    rw [weightParam,basisWeight,mon,Fin.prod_univ_three,hx0,one_pow,one_mul]
    ring
  let θ := α + (expandLetter v 2:ℝ)*φ 2 + (expandLetter v 1:ℝ)*φ 1
  have hθ : wave α * phase φ (expandLetter v) = wave θ := by
    rw [phase,Fin.prod_univ_three,hφ,Complex.ofReal_zero,mul_zero,Complex.exp_zero,one_pow,one_mul]
    unfold wave θ
    rw [← Complex.exp_nat_mul,← Complex.exp_nat_mul,← Complex.exp_add,← Complex.exp_add]
    apply congrArg Complex.exp
    push_cast
    ring
  rw [hθ]
  have h := contraction hp.1.le hp.2 θ
  rw [hw] at h ⊢
  exact h

theorem joint_decay (ha : 2 ≤ a) (hz : 0 < z) (hz1 : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1)
    {ε : ℝ} (hε : 0 < ε) (hqA : ε ≤ x 1^(a+1)) (hzt : ε ≤ z*x 2)
    {α : ℝ} (hα : |α| ≤ π) (hφ : φ 0 = 0) (hy : |φ 1| ≤ π) (hw : |φ 2| ≤ π) :
    ‖joint a z x φ α‖ ≤
      exp (-(ε^2/600000) * a * (α^2 + (φ 2)^2 + min (((a:ℝ)*φ 1)^2) 1)) := by
  have h := loss_lower ha hz (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 hε hqA hzt hα hy hw
  refine (joint_loss hz hz1 hx hx0 hφ α).trans (Real.exp_le_exp.mpr ?_)
  linarith only [h]

end FixedRank.EdgeEnergy
