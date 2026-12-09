import Extraction.RareBlock

/-! Rates in a geometric block can approximate the desired Poisson rates.
The cost is controlled by the sum of the absolute discrepancies. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
variable {ι : Type*} {n : ℕ}

theorem exp_left_error {u v : ℂ} (hu : u.re ≤ 0) (hv : v.re ≤ 0) :
    ‖Complex.exp u - Complex.exp v‖ ≤ 2*‖u-v‖ := by
  have hv' : ‖Complex.exp v‖ ≤ 1 := by rw [Complex.norm_exp, Real.exp_le_one_iff]; exact hv
  by_cases h : ‖u-v‖ ≤ 1
  · have he : Complex.exp u - Complex.exp v = (Complex.exp (u-v)-1)*Complex.exp v := by
      rw [sub_mul, one_mul, ← Complex.exp_add, sub_add_cancel]
    have ha := norm_add_le (Complex.exp (u-v)-1-(u-v)) (u-v)
    rw [sub_add_cancel] at ha
    have hb := Complex.norm_exp_sub_one_sub_id_le h
    have hc := mul_nonneg (norm_nonneg (u-v)) (sub_nonneg.mpr h)
    rw [he, norm_mul]
    calc
      _ ≤ ‖Complex.exp (u-v)-1‖ * 1 := mul_le_mul_of_nonneg_left hv' (norm_nonneg _)
      _ ≤ _ := by nlinarith only [ha, hb, hc]
  · have hu' : ‖Complex.exp u‖ ≤ 1 := by rw [Complex.norm_exp, Real.exp_le_one_iff]; exact hu
    linarith only [norm_sub_le (Complex.exp u) (Complex.exp v), hu', hv', lt_of_not_ge h]

def poissonRates (r : Fin n → ℝ) (θ : Fin n → ℝ) : ℂ :=
  ∏ j, Complex.exp (rareU (r j) (Complex.exp (Complex.I * (θ j : ℂ))))

theorem poissonRates_nat (ω : Fin n → ℕ) (θ : Fin n → ℝ) :
    poissonRates (fun j => (ω j : ℝ)) θ = blockPoisson ω θ := by
  simp only [poissonRates, rareU, blockPoisson, Complex.ofReal_natCast]

theorem poisson_rates_error (r s : Fin n → ℝ) (hr : ∀ j, 0 ≤ r j) (hs : ∀ j, 0 ≤ s j)
    (θ : Fin n → ℝ) :
    ‖poissonRates r θ - poissonRates s θ‖ ≤ 4*(∑ j, |r j - s j|) := by
  let z (j : Fin n) := Complex.exp (Complex.I * (θ j : ℂ))
  have hz (j : Fin n) : ‖z j‖ = 1 := Complex.norm_exp_I_mul_ofReal _
  have hside (t : Fin n → ℝ) (ht : ∀ j, 0 ≤ t j) : (∑ j, rareU (t j) (z j)).re ≤ 0 := by
    rw [Complex.re_sum]
    exact sum_nonpos fun j _ => rareU_re (ht j) (hz j).le
  have hcell (j : Fin n) : ‖rareU (r j) (z j) - rareU (s j) (z j)‖ ≤ 2 * |r j - s j| := by
    have e : rareU (r j) (z j) - rareU (s j) (z j) =
        ((r j - s j : ℝ) : ℂ) * (z j - 1) := by rw [rareU, rareU, Complex.ofReal_sub, sub_mul]
    rw [e, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_comm (2 : ℝ)]
    apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
    have h := norm_sub_le (z j) (1 : ℂ)
    rw [norm_one, hz j] at h
    linarith only [h]
  have hdiff : ‖(∑ j, rareU (r j) (z j)) - (∑ j, rareU (s j) (z j))‖ ≤
      2 * ∑ j, |r j - s j| := by
    rw [← sum_sub_distrib, mul_sum]
    exact (norm_sum_le _ _).trans (sum_le_sum fun j _ => hcell j)
  unfold poissonRates
  rw [← Complex.exp_sum, ← Complex.exp_sum]
  apply (exp_left_error (hside r hr) (hside s hs)).trans
  linarith only [hdiff]

def cellRate (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (j : Fin n) : ℝ :=
  ∑ i ∈ S with J i = j, m i

theorem geom_rates_error (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2) (θ : Fin n → ℝ) :
    ‖blockGeom S m J θ - poissonRates (cellRate S m J) θ‖ ≤ 8*(∑ i ∈ S, (m i)^2) := by
  let z (j : Fin n) := Complex.exp (Complex.I * (θ j : ℂ))
  have he : (∑ i ∈ S, rareU (m i) (z (J i))) = ∑ j, rareU (cellRate S m J j) (z j) := by
    rw [← sum_fiberwise S J (fun i => rareU (m i) (z (J i)))]
    refine sum_congr rfl fun j _ => ?_
    calc
      _ = ∑ i ∈ S with J i = j, (m i : ℂ) * (z j - 1) := by
        refine sum_congr rfl fun i hi => ?_
        rw [rareU, (mem_filter.mp hi).2]
      _ = _ := by simp only [rareU, cellRate, Complex.ofReal_sum, sum_mul]
  unfold blockGeom poissonRates
  rw [← Complex.exp_sum]
  change ‖(∏ i ∈ S, rarePhi (m i) (z (J i))) - Complex.exp (∑ j, rareU (cellRate S m J j) (z j))‖ ≤ _
  rw [← he]
  exact rare_product S m (fun i => z (J i)) hm (fun i _ => (Complex.norm_exp_I_mul_ofReal _).le)

theorem approx_error_shifted (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2) (k : Fin n → ℤ) (θ : Fin n → ℝ) :
    ‖blockGeom S m J θ * shiftMode k θ - blockPoisson ω θ * shiftMode k θ‖ ≤
      8*(∑ i ∈ S, (m i)^2) + 4*(∑ j, |(∑ i ∈ S with J i = j, m i) - (ω j : ℝ)|) := by
  have hr (j : Fin n) : 0 ≤ cellRate S m J j :=
    sum_nonneg fun i hi => (hm i (mem_filter.mp hi).1).1
  rw [← sub_mul, norm_mul, shiftMode_norm, mul_one, ← poissonRates_nat]
  exact (norm_sub_le_norm_sub_add_norm_sub _ (poissonRates (cellRate S m J) θ) _).trans
    (add_le_add (geom_rates_error S m J hm θ)
      (poisson_rates_error _ _ hr (fun j => Nat.cast_nonneg (ω j)) θ))

end
end FixedRank.Extraction
