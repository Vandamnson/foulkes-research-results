import EdgeWall.Swap
import Variation.Comparison

/-! Both corrected integrands are continuous on all of angle space. -/
namespace FixedRank.EdgeTransfer
open EdgeWall Shells Conditioned Extraction Coupling Concentration Finset

theorem continuous_corrected (a b : ℕ) (l : Shape 2) {z : ℝ} {x : Fin 3 → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (S : Finset (Equiv.Perm (Fin 3))) : Continuous (corrected a b l z x S) := by
  let φ : (Fin 3 → ℝ) → Fin 3 → ℝ := fun ψ => Fin.cons 0 (Fin.tail ψ)
  have hc : Continuous φ := continuous_anchor.comp
    (show Continuous (fun ψ : Fin 3 → ℝ => Fin.tail ψ) from
      continuous_pi fun i => continuous_apply i.succ)
  have hp (u : Fin 3 → ℕ) : Continuous (fun ψ => phase (φ ψ) u) := by
    unfold phase
    exact continuous_finsetProd _ fun i _ => (Complex.continuous_exp.comp
      (continuous_const.mul (Complex.continuous_ofReal.comp ((continuous_apply i).comp hc)))).pow _
  have hj : Continuous (fun ψ => joint a z x (φ ψ) (ψ 0)) := by
    refine mixedGeom_continuous univ
      (fun v : Letters 1 a => weightParam z x v / (1-weightParam z x v))
      (fun v ψ => wave (ψ 0)*phase (φ ψ) (expandLetter v)) ?_ ?_ ?_
    · intro v _
      have h := weightParam_bounds hz hz1 hx v
      exact div_nonneg h.1.le (sub_nonneg.mpr h.2.le)
    · exact fun v _ => (wave_continuous.comp (continuous_apply 0)).mul (hp _)
    · intro v _ ψ
      rw [norm_mul,wave_norm,phase_norm,one_mul]
  have ht (i : Fin 3) : Continuous (fun ψ => torusPoint x (φ ψ) i) :=
    continuous_const.mul (wave_continuous.comp ((continuous_apply i).comp hc))
  have hw : Continuous (fun ψ => weylFactor x (φ ψ)) := by
    refine continuous_finsetProd _ fun j _ => continuous_finsetProd _ fun i _ =>
      continuous_const.sub ((ht j).div (ht i) fun ψ => ?_)
    exact mul_ne_zero (Complex.ofReal_ne_zero.mpr (hx i).1.ne') (Complex.exp_ne_zero _)
  have hi := (hp l).inv₀ (fun ψ => norm_ne_zero_iff.mp (by rw [phase_norm]; norm_num))
  have hcorr : Continuous (fun ψ => correction S l (φ ψ)) :=
    continuous_const.mul (continuous_finsetSum _ fun π _ =>
      continuous_const.mul ((shiftMode_continuous (shift l π)).comp hc))
  have hn : Continuous (fun ψ : Fin 3 → ℝ => countWave b (ψ 0)) := by
    unfold countWave
    fun_prop
  exact (((hj.mul hn).mul hw).mul hi).mul hcorr

theorem continuous_both {a b : ℕ} (hab : a ≤ b) (l : Shape 2) {z : ℝ} {x : Fin 3 → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1)
    (S : Finset (Equiv.Perm (Fin 3))) :
    Continuous (fun ψ => corrected a b l z x S ψ * multiplier a b z x ψ) := by
  have hn : (prefactor b z x : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (prefactor_pos b hz hz1 hx).ne'
  have he (ψ : Fin 3 → ℝ) : corrected a b l z x S ψ * multiplier a b z x ψ =
      (prefactor b z x:ℂ)⁻¹ * (((prefactor a z x:ℂ) * (z:ℂ)^(b-a)) *
        corrected b a l z x S ψ) := by
    apply mul_left_cancel₀ hn
    rw [mul_inv_cancel_left₀ hn,corrected,corrected,mul_right_comm (integrand b a l z x ψ),
      ← mul_assoc,Shells.pointwise hab hz hz1 hx hx0, mul_assoc]
  simp_rw [he]
  exact continuous_const.mul (continuous_const.mul (continuous_corrected b a l hz hz1 hx S))

end FixedRank.EdgeTransfer
