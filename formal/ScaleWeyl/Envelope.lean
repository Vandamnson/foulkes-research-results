import ScaleWeyl.Integration
import ScaleWeyl.Coordinates

namespace FixedRank.ScaleWeyl
open Finset ScaleBox EdgeError EdgeTransfer Extraction
noncomputable section

theorem tensor {a : ℕ} {c : ℝ} (hc : 0 < c) (J : ℝ) (ψ : Fin 3 → ℝ) (m : ℕ) :
    polynomial a J ψ^m * damping a J c ψ ≤
    ∏ i, kernel a c (scales a J i) (ψ i) m := by
  let X := Real.sqrt a*ψ 0
  let Y := a*Real.sqrt a*ψ 1
  let W := J*Real.sqrt a*ψ 2
  have ha : (0:ℝ) ≤ a := Nat.cast_nonneg _
  have hc' (k t : ℝ) : min ((k*Real.sqrt a*t)^2) (a:ℝ) = a*min ((k*t)^2) 1 := by
    rw [mul_min_of_nonneg _ _ ha,mul_one,mul_pow,mul_pow,Real.sq_sqrt ha]
    congr 1
    ring
  have h : damping a J c ψ ≤ Real.exp (-(c*min (X^2) a)) *
      Real.exp (-(c*min (Y^2) a)) * Real.exp (-(c*min (W^2) a)) := by
    unfold damping X Y W energy
    rw [← Real.exp_add,← Real.exp_add,Real.exp_le_exp,hc',hc',mul_pow (Real.sqrt a) (ψ 0),Real.sq_sqrt ha]
    linarith only [mul_le_mul_of_nonneg_left (min_le_left ((a:ℝ)*(ψ 0)^2) a) hc.le]
  refine (mul_le_mul_of_nonneg_left h (pow_nonneg
    (show 0 ≤ poly X Y W by unfold poly; positivity) m)).trans_eq ?_
  rw [Fin.prod_univ_three]
  change _ = kernel a c (Real.sqrt a) (ψ 0) m *
    kernel a c (a*Real.sqrt a) (ψ 1) m * kernel a c (J*Real.sqrt a) (ψ 2) m
  unfold poly X Y W kernel
  simp only [mul_pow]
  ac_rfl

theorem bound {c : ℝ} (hc : 0 < c) :
    ∃ K : ℝ, 0 < K ∧ ∀ a : ℕ, 1 ≤ a → ∀ J : ℝ, 0 < J → J ≤ 2*a →
      ∀ Q : ℝ, 0 ≤ Q → ∀ F : (Fin 3 → ℝ) → ℂ, (∀ ψ, (∀ i, |ψ i| ≤ Real.pi) →
        ‖F ψ‖ ≤ Q * polynomial a J ψ^5 * damping a J c ψ) →
      ‖average 3 F‖ ≤ Q*K / ((a:ℝ)^2 * Real.sqrt a * J) := by
  obtain ⟨K,hK,h⟩ := integrate hc 5
  refine ⟨K,hK,?_⟩
  intro a ha J hJ hJa Q hQ F hF
  apply h a (by exact_mod_cast ha) J hJ hJa Q hQ F
  intro ψ hψ
  refine (hF ψ hψ).trans ?_
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (tensor hc J ψ 5) hQ

end
end FixedRank.ScaleWeyl
