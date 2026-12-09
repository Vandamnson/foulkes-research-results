import Extraction.Rare
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.Complex.Basic

/-! A geometric law on the nonnegative integers, parametrized by its mean
rather than its success probability. The zero-mean case is included. -/
namespace FixedRank.Extraction
noncomputable section

def geometricRatio (m : ℝ) : ℝ := m / (1+m)

def geometricProb (m : ℝ) (k : ℕ) : ℝ :=
  (1-geometricRatio m) * geometricRatio m ^ k

theorem geometric_ratio_bounds {m : ℝ} (hm : 0 ≤ m) :
    0 ≤ geometricRatio m ∧ geometricRatio m < 1 := by
  have hd : 0 < 1+m := by linarith
  exact ⟨div_nonneg hm hd.le, (div_lt_one hd).mpr (by linarith)⟩

private theorem geometric_ratio_relation {m : ℝ} (hm : 0 ≤ m) :
    m * (1-geometricRatio m) = geometricRatio m := by
  have h := div_mul_cancel₀ m (by linarith : (1+m : ℝ) ≠ 0)
  unfold geometricRatio
  linarith only [h]

theorem geometricProb_nonneg {m : ℝ} (hm : 0 ≤ m) (k : ℕ) : 0 ≤ geometricProb m k := by
  obtain ⟨h0, h1⟩ := geometric_ratio_bounds hm
  exact mul_nonneg (sub_nonneg.mpr h1.le) (pow_nonneg h0 k)

theorem geometric_pgf {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1) :
    HasSum (fun k : ℕ => (geometricProb m k : ℂ) * z^k) (rarePhi m z) := by
  let p := geometricRatio m
  obtain ⟨hp0, hp1⟩ := geometric_ratio_bounds hm
  have hn : ‖(p : ℂ)*z‖ < 1 := by
    rw [norm_mul, Complex.norm_of_nonneg hp0]
    exact ((mul_le_mul_of_nonneg_left hz hp0).trans_eq (mul_one _)).trans_lt hp1
  have hp : (m : ℂ)*(1-(p : ℂ)) = (p : ℂ) := by
    exact_mod_cast geometric_ratio_relation hm
  have hc : (1-(p : ℂ))*(1-(m : ℂ)*(z-1)) = 1-(p : ℂ)*z := by
    calc
      _ = (1-(p : ℂ)) - ((m : ℂ)*(1-(p : ℂ)))*(z-1) := by ring
      _ = _ := by rw [hp]; ring
  have hg : 1-(p : ℂ)*z ≠ 0 := by
    intro h
    rw [← sub_eq_zero.mp h, norm_one] at hn
    exact (lt_irrefl _ hn)
  have hd : 1-(m : ℂ)*(z-1) ≠ 0 := by
    intro h
    rw [h, mul_zero] at hc
    exact hg hc.symm
  have hv : (1-(p : ℂ))*(1-(p : ℂ)*z)⁻¹ = rarePhi m z := by
    rw [← div_eq_mul_inv, rarePhi, rareU]
    exact (div_eq_div_iff hg hd).mpr (by rw [one_mul]; exact hc)
  have hs := (hasSum_geometric_of_norm_lt_one hn).mul_left (1-(p : ℂ))
  rw [hv] at hs
  refine hs.congr_fun fun k => ?_
  symm
  change (1-(p : ℂ))*(((p : ℂ)*z)^k) = (((1-p)*p^k : ℝ) : ℂ)*z^k
  simp only [mul_pow, Complex.ofReal_mul, Complex.ofReal_sub, Complex.ofReal_one,
    Complex.ofReal_pow, mul_assoc]

theorem geometric_normalized {m : ℝ} (hm : 0 ≤ m) : HasSum (geometricProb m) 1 := by
  apply Complex.hasSum_ofReal.mp
  simpa only [one_pow, mul_one, rarePhi, rareU, sub_self, mul_zero, sub_zero, div_one,
    Complex.ofReal_one] using geometric_pgf (z := 1) hm (by simp)

theorem geometric_mean {m : ℝ} (hm : 0 ≤ m) :
    HasSum (fun k : ℕ => (k : ℝ)*geometricProb m k) m := by
  let p := geometricRatio m
  obtain ⟨hp0, hp1⟩ := geometric_ratio_bounds hm
  have hn : ‖p‖ < 1 := by rw [Real.norm_of_nonneg hp0]; exact hp1
  have hd : 1-p ≠ 0 := (sub_pos.mpr hp1).ne'
  have hp : m*(1-p) = p := geometric_ratio_relation hm
  have hv : (1-p)*(p/(1-p)^2) = m := by
    rw [← mul_div_assoc, div_eq_iff (pow_ne_zero _ hd), pow_two, ← mul_assoc, hp, mul_comm]
  have hs := (hasSum_coe_mul_geometric_of_norm_lt_one hn).mul_left (1-p)
  rw [hv] at hs
  refine hs.congr_fun fun k => ?_
  symm
  change (1-p)*((k : ℝ)*p^k) = (k : ℝ)*((1-p)*p^k)
  ac_rfl

end
end FixedRank.Extraction
