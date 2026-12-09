import Extraction.Rare
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Independent geometric cells, each contributing once to its assigned
coordinate. Matching the total mean in each coordinate identifies a product
of Poisson characteristic functions. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
variable {ι : Type*} {n : ℕ}

def blockGeom (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (θ : Fin n → ℝ) : ℂ :=
  ∏ i ∈ S, rarePhi (m i) (Complex.exp (Complex.I * (θ (J i) : ℂ)))

def blockPoisson (ω : Fin n → ℕ) (θ : Fin n → ℝ) : ℂ :=
  ∏ j, Complex.exp ((ω j : ℂ) * (Complex.exp (Complex.I * (θ j : ℂ)) - 1))

def shiftMode (k : Fin n → ℤ) (θ : Fin n → ℝ) : ℂ :=
  ∏ j, Complex.exp (-(k j : ℂ) * Complex.I * (θ j : ℂ))

private theorem group_phase (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ i ∈ S with J i = j, m i) = (ω j : ℝ)) (f : Fin n → ℂ) :
    (∑ i ∈ S, (m i : ℂ) * f (J i)) = ∑ j, (ω j : ℂ) * f j := by
  rw [← Finset.sum_fiberwise S J (fun i => (m i : ℂ) * f (J i))]
  refine sum_congr rfl fun j _ => ?_
  calc
    _ = ∑ i ∈ S with J i = j, (m i : ℂ) * f j :=
      sum_congr rfl fun i hi => by rw [(mem_filter.mp hi).2]
    _ = _ := by rw [← sum_mul, ← Complex.ofReal_sum, hω j, Complex.ofReal_natCast]

theorem block_error (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2)
    (hω : ∀ j, (∑ i ∈ S with J i = j, m i) = (ω j : ℝ)) (θ : Fin n → ℝ) :
    ‖blockGeom S m J θ - blockPoisson ω θ‖ ≤ 8*(∑ i ∈ S, (m i)^2) := by
  unfold blockGeom blockPoisson
  rw [← Complex.exp_sum, ← group_phase S m J ω hω (fun j => Complex.exp (Complex.I * (θ j : ℂ)) - 1)]
  exact rare_product S m (fun i => Complex.exp (Complex.I * (θ (J i) : ℂ))) hm
    (fun i _ => (Complex.norm_exp_I_mul_ofReal (θ (J i))).le)

private theorem denom_phase {m : ℝ} (hm : 0 ≤ m) (x : ℝ) :
    1 - rareU m (Complex.exp (Complex.I * (x : ℂ))) ≠ 0 := by
  intro h
  have hr := rareU_re hm (Complex.norm_exp_I_mul_ofReal x).le
  rw [← sub_eq_zero.mp h, Complex.one_re] at hr
  norm_num at hr

theorem blockGeom_continuous (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n)
    (hm : ∀ i ∈ S, 0 ≤ m i) : Continuous (blockGeom S m J) := by
  unfold blockGeom
  refine continuous_finsetProd S fun i hi => ?_
  unfold rarePhi
  apply Continuous.div continuous_const
  · unfold rareU
    fun_prop
  · exact fun θ => denom_phase (hm i hi) (θ (J i))

theorem blockPoisson_continuous (ω : Fin n → ℕ) : Continuous (blockPoisson ω) := by
  unfold blockPoisson
  fun_prop

theorem shiftMode_continuous (k : Fin n → ℤ) : Continuous (shiftMode k) := by
  unfold shiftMode
  fun_prop

theorem shiftMode_norm (k : Fin n → ℤ) (θ : Fin n → ℝ) : ‖shiftMode k θ‖ = 1 := by
  rw [shiftMode, norm_prod]
  refine prod_eq_one fun j _ => ?_
  have he : -(k j : ℂ) * Complex.I * (θ j : ℂ) = ((-(k j : ℝ) * θ j : ℝ) : ℂ) * Complex.I := by
    push_cast
    ring
  rw [he, Complex.norm_exp_ofReal_mul_I]

theorem block_error_shifted (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2)
    (hω : ∀ j, (∑ i ∈ S with J i = j, m i) = (ω j : ℝ)) (k : Fin n → ℤ) (θ : Fin n → ℝ) :
    ‖blockGeom S m J θ * shiftMode k θ - blockPoisson ω θ * shiftMode k θ‖ ≤
      8*(∑ i ∈ S, (m i)^2) := by
  rw [← sub_mul, norm_mul, shiftMode_norm, mul_one]
  exact block_error S m J ω hm hω θ

end
end FixedRank.Extraction
