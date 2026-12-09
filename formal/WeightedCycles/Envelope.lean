import WeightedCycles.Induction
import WeightedCycles.Mean
import Cycles.Envelope

/-! An exponential bound for the error of replacing weighted multisets
by independent draws. The normalizing factor is the true real character. -/
namespace FixedRank.WeightedCycles
open Finset Concentration Conditioned
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem iid {r : ι → ℝ} {w : ι → ℂ} {c K D : ℝ} (a : ℕ)
    (hr : ∀ i, 0 ≤ r i) (hr1 : ∀ i, r i ≤ 1) (hw : ∀ i, ‖w i‖ ≤ 1)
    (hc : c ≤ 1/2) (hs : ‖mean r w‖ ≤ 1 - c)
    (hD : 0 ≤ D) (hd : ∀ i, ‖w i - mean r w‖ ≤ D)
    (hp : 0 < total r) (hM : 4*(a:ℝ) ≤ total r) (hK : 9*(a:ℝ)^2 ≤ K * total r) :
    ‖cChar (weighted r w) a - mean r w ^ a * (charSum r a : ℂ)‖ ≤
      D * (Real.exp K * Real.exp (-((a:ℝ)*c))) * charSum r a := by
  let ρ := 9*(a:ℝ) / total r
  let q := 1 - c + ρ
  have hρ : 0 ≤ ρ := by unfold ρ; positivity
  have hq : 1/2 ≤ q := by unfold q; linarith
  have hq0 : 0 ≤ q := by linarith
  have hw' (i : ι) : ‖weighted r w i‖ ≤ r i := by
    rw [weighted, norm_mul, Complex.norm_of_nonneg (hr i)]
    exact mul_le_of_le_one_right (hr i) (hw i)
  have hd' (i : ι) : ‖weighted r w i - mean r w * (r i : ℂ)‖ ≤ D * r i := by
    rw [weighted, mul_comm (r i : ℂ), ← sub_mul, norm_mul, Complex.norm_of_nonneg (hr i)]
    exact mul_le_mul_of_nonneg_right (hd i) (hr i)
  have hslack : ‖mean r w‖ * total r + 9*a ≤ q * total r := by
    unfold q ρ
    rw [add_mul, div_mul_cancel₀ _ hp.ne']
    exact add_le_add (mul_le_mul_of_nonneg_right hs hp.le) le_rfl
  have he := (joint hr hr1 hw' (sum_mean hp w) hD hd' hq hp hM hslack a le_rfl).1
  have hk : (a:ℝ) * ρ ≤ K := by
    unfold ρ
    rw [← mul_div_assoc, div_le_iff₀ hp]
    exact le_trans (le_of_eq (by ring : (a:ℝ) * (9*a) = 9*(a:ℝ)^2)) hK
  have hpow : q ^ a ≤ Real.exp K * Real.exp (-((a:ℝ) * c)) :=
    Cycles.envelope_pow a hq0 le_rfl hk
  exact he.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hpow hD)
    (TiltGain.char_nonneg hr a))

end
end FixedRank.WeightedCycles
