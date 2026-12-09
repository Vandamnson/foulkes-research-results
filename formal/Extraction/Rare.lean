import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Complex.Trigonometric
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The generating function of a geometric variable of mean m is
1/(1-m(z-1)). Its difference from the generating function of a Poisson
variable with the same mean is uniformly quadratic on the closed unit disk. -/
namespace FixedRank.Extraction
open Finset
noncomputable section

def rareU (m : ℝ) (z : ℂ) : ℂ := (m : ℂ) * (z - 1)

def rarePhi (m : ℝ) (z : ℂ) : ℂ := 1 / (1 - rareU m z)

theorem rareU_re {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1) :
    (rareU m z).re ≤ 0 := by
  simpa [rareU, Complex.mul_re] using
    mul_nonpos_of_nonneg_of_nonpos hm (sub_nonpos.mpr ((Complex.re_le_norm z).trans hz))

theorem rareU_norm {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1) :
    ‖rareU m z‖ ≤ 2*m := by
  rw [rareU, norm_mul, Complex.norm_of_nonneg hm, mul_comm (2 : ℝ)]
  apply mul_le_mul_of_nonneg_left _ hm
  have h := norm_sub_le z (1 : ℂ)
  rw [norm_one] at h
  linarith only [h, hz]

private theorem rare_denom {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1) :
    1 ≤ ‖1 - rareU m z‖ := by
  have h := Complex.re_le_norm (1 - rareU m z)
  rw [Complex.sub_re, Complex.one_re] at h
  linarith only [h, rareU_re hm hz]

theorem rarePhi_norm_le_one {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1) :
    ‖rarePhi m z‖ ≤ 1 := by
  rw [rarePhi, norm_div, norm_one]
  have hd := rare_denom hm hz
  exact (div_le_one (zero_lt_one.trans_le hd)).mpr hd

theorem rareExp_norm_le_one {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1) :
    ‖Complex.exp (rareU m z)‖ ≤ 1 := by
  rw [Complex.norm_exp, Real.exp_le_one_iff]
  exact rareU_re hm hz

theorem rare_single {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hh : m ≤ 1/2) (hz : ‖z‖ ≤ 1) :
    ‖rarePhi m z - Complex.exp (rareU m z)‖ ≤ 8*m^2 := by
  let u := rareU m z
  have hu : ‖u‖ ≤ 2*m := rareU_norm hm hz
  have hd : 1 ≤ ‖1-u‖ := rare_denom hm hz
  have hn : (1-u) ≠ 0 := norm_pos_iff.mp (zero_lt_one.trans_le hd)
  have hgeo : rarePhi m z - 1 - u = u^2 / (1-u) := by
    change 1 / (1-u) - 1 - u = u^2 / (1-u)
    field_simp [hn]
    ring
  have hg : ‖rarePhi m z - 1 - u‖ ≤ ‖u‖^2 := by
    rw [hgeo, norm_div, norm_pow]
    exact div_le_self (sq_nonneg _) hd
  have he := Complex.norm_exp_sub_one_sub_id_le (hu.trans (by linarith only [hh] : 2*m ≤ 1))
  calc
    ‖rarePhi m z - Complex.exp u‖ = ‖(rarePhi m z - 1 - u) - (Complex.exp u - 1 - u)‖ := by
      congr 1
      ring
    _ ≤ ‖rarePhi m z - 1 - u‖ + ‖Complex.exp u - 1 - u‖ := norm_sub_le _ _
    _ ≤ ‖u‖^2 + ‖u‖^2 := add_le_add hg he
    _ ≤ 8*m^2 := by nlinarith only [pow_le_pow_left₀ (norm_nonneg u) hu 2]

private theorem product_error {ι : Type*} (S : Finset ι) (f g : ι → ℂ)
    (hf : ∀ i ∈ S, ‖f i‖ ≤ 1) (hg : ∀ i ∈ S, ‖g i‖ ≤ 1) :
    ‖(∏ i ∈ S, f i) - (∏ i ∈ S, g i)‖ ≤ ∑ i ∈ S, ‖f i - g i‖ := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    have hfS (j : ι) (hj : j ∈ S) : ‖f j‖ ≤ 1 := hf j (mem_insert_of_mem hj)
    have hgS (j : ι) (hj : j ∈ S) : ‖g j‖ ≤ 1 := hg j (mem_insert_of_mem hj)
    have hG : ‖∏ j ∈ S, g j‖ ≤ 1 := (Finset.norm_prod_le S g).trans
      (prod_le_one₀ (fun _ _ => norm_nonneg _) hgS)
    have hF := hf i (mem_insert_self i S)
    rw [prod_insert hi, prod_insert hi, sum_insert hi]
    calc
      _ = ‖(f i - g i) * (∏ j ∈ S, g j) +
            f i * ((∏ j ∈ S, f j) - ∏ j ∈ S, g j)‖ := by
        congr 1
        ring
      _ ≤ ‖(f i - g i) * (∏ j ∈ S, g j)‖ +
            ‖f i * ((∏ j ∈ S, f j) - ∏ j ∈ S, g j)‖ := norm_add_le _ _
      _ ≤ _ := by
        rw [norm_mul, norm_mul]
        exact add_le_add
          ((mul_le_mul_of_nonneg_left hG (norm_nonneg _)).trans_eq (mul_one _))
          (((mul_le_mul_of_nonneg_right hF (norm_nonneg _)).trans_eq (one_mul _)).trans (ih hfS hgS))

theorem rare_product {ι : Type*} (S : Finset ι) (m : ι → ℝ) (z : ι → ℂ)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2) (hz : ∀ i ∈ S, ‖z i‖ ≤ 1) :
    ‖(∏ i ∈ S, rarePhi (m i) (z i)) - Complex.exp (∑ i ∈ S, rareU (m i) (z i))‖ ≤
      8*(∑ i ∈ S, (m i)^2) := by
  rw [Complex.exp_sum, mul_sum]
  refine (product_error S _ _
    (fun i hi => rarePhi_norm_le_one (hm i hi).1 (hz i hi))
    (fun i hi => rareExp_norm_le_one (hm i hi).1 (hz i hi))).trans ?_
  exact sum_le_sum fun i hi => rare_single (hm i hi).1 (hm i hi).2 (hz i hi)

end
end FixedRank.Extraction
