import EdgeProfile.Main
import EdgeProfile.Scale

/-! In the bounded-frequency range, the signed Gaussian main term is
uniformly positive relative to its unsigned mass times the natural gap scale. -/
namespace FixedRank.EdgeProfile
open MeasureTheory EdgeNormal
noncomputable section

def total (a : ℕ) (z t : ℝ) :=
  ∫ y : ℝ, ∫ w : ℝ, ∫ α : ℝ, Real.exp (-quad a z 1 t α y w/2)

theorem total_eq (a : ℕ) (z t : ℝ) :
    total a z t = mass a z t * Real.sqrt (Real.pi/(contrast a z t/2)) := by
  unfold total
  simp_rw [slice]
  rw [integral_const_mul,integral_gaussian]

theorem uniform {ε ρ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1) (D : ℝ) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ a : ℕ, 2 ≤ a → ∀ z t L : ℝ, 0 < z → z ≤ ρ → 0 < t → t ≤ ρ →
      ε ≤ z*t → 1 ≤ L → L^2 ≤ D*(a:ℝ)^3 →
      0 < total a z t ∧ total a z t * (δ*(L/(a:ℝ)^3)) ≤ model a z t L := by
  obtain ⟨K,hK,h⟩ := contrast_upper hr hr1
  let c := ε^2/1000
  have hc : 0 < c := by unfold c; positivity
  refine ⟨Real.exp (-(D/(4*c))) / (4*K),by positivity,?_⟩
  intro a ha z t L hz hzr ht htr hzt hL hD
  have hz1 := hzr.trans_lt hr1
  have ht1 := htr.trans hr1.le
  have hap : 0 < a := by omega
  have hA : 0 < (a:ℝ)^3 := by positivity
  have hlower : c*(a:ℝ)^3 ≤ contrast a z t/2 := by
    unfold c
    linarith only [contrast_lower ha hz hz1 ht ht1 hε hzt]
  have hb := (mul_pos hc hA).trans_le hlower
  have hm : 0 < mass a z t := plane_pos ha hz hz1 ht ht1 hε hzt
  have ht0 : 0 < total a z t := by rw [total_eq]; positivity
  have hrel := relative hA hL hc hK hlower (h a (by omega) z t hz hzr ht.le htr) hD
  refine ⟨ht0,(mul_le_mul_of_nonneg_left hrel ht0.le).trans ?_⟩
  rw [total_eq]
  simp only [mul_assoc]
  simpa only [mul_assoc] using model_lower ha hz hz1 ht ht1 hε hzt L

end
end FixedRank.EdgeProfile
