import Coupling.Central
import Coupling.Reality

/-! Integrating the rare angles before the count and unmarked angles. The
complex-valued marked factor changes by a controlled amount uniformly across
all rare Fourier frequencies. -/
namespace FixedRank.Coupling
open Finset RareCells Extraction Concentration
noncomputable section
variable {n d g r : ℕ}

def markedExt (l : Fin r → Fin (d+1)) (t : ℝ) (φ : Fin r → ℝ)
    (e : Fin n ↪ Fin (d+1)) (v : Letters d g) (θ : Fin n → ℝ) : ℂ :=
  Complex.exp (Complex.I * (t : ℂ)) * phase φ (fun j => occ v (l j)) * phase θ (monomialLabels e v)

theorem atom_central (e : Fin n ↪ Fin (d+1)) (l : Fin r → Fin (d+1))
    (hl : ∀ j, l j ∉ univ.map e) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ)*geomMean z x v) = (ω j : ℝ))
    (t : ℝ) (φ : Fin r → ℝ) (k : Fin n → ℤ) :
    let S := markedLetters g (univ.map e)
    ‖mixedAtom S (geomMean z x) (markedExt l t φ e) k -
      mixedAtom S (geomMean z x) (fun v θ => phase θ (monomialLabels e v)) k‖ ≤
      (∑ j, (ω j : ℝ))*(|t| + ∑ j, transverseScale g (x (l j))*|φ j|) := by
  let S := markedLetters g (univ.map e)
  have hphase (θ : Fin n → ℝ) (b : Fin n → ℕ) : ‖phase θ b‖ = 1 := by
    simp only [phase, norm_prod, norm_pow, Complex.norm_exp_I_mul_ofReal, one_pow, prod_const_one]
  have hm : ∀ v ∈ S, 0 ≤ geomMean z x v := fun v _ => geomMean_nonneg hz hz' hx v
  have hc (v : Letters d g) : Continuous (fun θ => phase θ (monomialLabels e v)) := by
    unfold phase; fun_prop
  have he (v : Letters d g) : Continuous (markedExt l t φ e v) :=
    continuous_const.mul (hc v)
  have hd (v : Letters d g) (θ) : ‖markedExt l t φ e v θ‖ ≤ 1 := by
    rw [markedExt, norm_mul, external_phase_norm, hphase, one_mul]
  apply average_dist_le
    ((mixedGeom_continuous S _ _ hm (fun v _ => he v) (fun v _ => hd v)).mul (shiftMode_continuous k))
    ((mixedGeom_continuous S _ _ hm (fun v _ => hc v) (fun v _ θ => (hphase θ _).le)).mul (shiftMode_continuous k))
  intro θ
  change ‖_ * shiftMode k θ - _ * shiftMode k θ‖ ≤ _
  rw [← sub_mul, norm_mul, shiftMode_norm, mul_one]
  exact central_marked_error e l hl hz hz' hx ω hω t φ (fun v => phase θ (monomialLabels e v))
    (fun _ _ => (hphase _ _).le)

theorem signed_central (e : Fin n ↪ Fin (d+1)) (l : Fin r → Fin (d+1))
    (hl : ∀ j, l j ∉ univ.map e) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ)*geomMean z x v) = (ω j : ℝ))
    (t : ℝ) (φ : Fin r → ℝ) (y : Fin n → ℝ) :
    let S := markedLetters g (univ.map e)
    ‖(∑ σ, (weylRadius y σ : ℂ) * mixedAtom S (geomMean z x) (markedExt l t φ e) (shiftedIndex ω σ)) -
      (actualSigned S (geomMean z x) (fun v θ => phase θ (monomialLabels e v)) ω y : ℂ)‖ ≤
      (∑ σ, |weylRadius y σ|)*((∑ j, (ω j : ℝ))*(|t| + ∑ j, transverseScale g (x (l j))*|φ j|)) := by
  dsimp only
  rw [← actualSigned_phase_complex, ← sum_sub_distrib, sum_mul]
  refine (norm_sum_le _ _).trans (sum_le_sum fun σ _ => ?_)
  rw [← mul_sub, norm_mul, Complex.norm_real, Real.norm_eq_abs]
  exact mul_le_mul_of_nonneg_left (atom_central e l hl hz hz' hx ω hω t φ (shiftedIndex ω σ))
    (abs_nonneg _)

end
end FixedRank.Coupling
