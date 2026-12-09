import RareCells.Marginal

/-! Quantitative signed Poisson approximation for the rare-coordinate marginal
of geometric cells with exactly calibrated coordinate means. The error is
controlled by the maximal singleton mean `h` and by a bound `D` on the first
moment carried by cells with multiple rare occurrences. -/
namespace FixedRank.RareCells
open Finset Extraction
noncomputable section
universe u
variable {ι : Type u} {n : ℕ}

private theorem converge_coord_cont (v : Fin n → ℕ) : Continuous (fun θ => phase θ v) := by
  unfold phase
  fun_prop

private theorem converge_coord_norm (v : Fin n → ℕ) (θ : Fin n → ℝ) : ‖phase θ v‖ = 1 := by
  simp only [phase, norm_prod, norm_pow, Complex.norm_exp_I_mul_ofReal, one_pow, prod_const_one]

private theorem converge_phase_error [Fintype ι] [DecidableEq ι] (j₀ : Fin n) (b : ι → Fin n → ℕ) (m : ι → ℝ)
    (hm : ∀ i, 0 ≤ m i) (θ : Fin n → ℝ) :
    phaseError (markedCells b) (unitCells b) m (fun i => pick j₀ (b i))
      (fun i θ => phase θ (b i)) θ ≤ compositeMoment b m := by
  unfold phaseError
  have hzero : (∑ i ∈ unitCells b, m i *
      ‖phase θ (b i) - Complex.exp (Complex.I * (θ (pick j₀ (b i)) : ℂ))‖) = 0 := by
    apply sum_eq_zero
    intro i hi
    have hdeg : (∑ j, b i j) = 1 := (mem_filter.mp hi).2
    rw [unit_phase j₀ (b i) hdeg, sub_self, norm_zero, mul_zero]
  rw [hzero, zero_add]
  exact twice_discarded_mass_le b m hm


/-- The coordinate `j₀` only serves as the default for `pick`; the bound does
not depend on it. -/
theorem calibrated_error [Fintype ι] [DecidableEq ι] (j₀ : Fin n) (b : ι → Fin n → ℕ)
    (m : ι → ℝ) (ω : Fin n → ℕ) {h D : ℝ} (hm : ∀ i, 0 ≤ m i)
    (hω : ∀ j, (∑ i, (b i j : ℝ) * m i) = (ω j : ℝ))
    (hh : 0 ≤ h) (hh2 : h ≤ 1/2) (hmax : ∀ i ∈ unitCells b, m i ≤ h)
    (hcomp : compositeMoment b m ≤ D) :
    |mixedSigned univ m (fun i θ => phase θ (b i)) ω - poissonMargin ω| ≤
      cost ω * (8 * h * ((∑ j, (ω j : ℝ)) + D) + 5 * D) := by
  have hC : 0 ≤ cost ω := sum_nonneg fun σ _ => abs_nonneg _
  rw [signed_marginal_univ]
  have h1 := mixed_signed_error (markedCells b) (unitCells b) (unit_subset_marked b) m
    (fun i => pick j₀ (b i)) (fun i θ => phase θ (b i)) ω (fun i _ => hm i)
    (fun i _ => converge_coord_cont (b i)) (fun i _ θ => (converge_coord_norm (b i) θ).le)
    (converge_phase_error j₀ b m hm)
  have h2 := signed_block_error (unitCells b) m (fun i => pick j₀ (b i)) ω
    (fun i hi => ⟨hm i, (hmax i hi).trans hh2⟩)
  have hdisc : rateDiscrepancy (unitCells b) m (fun i => pick j₀ (b i)) ω =
      compositeMoment b m := rateDiscrepancy_units j₀ b m ω hm hω
  have hmass := mass_le_rateDiscrepancy (unitCells b) m (fun i => pick j₀ (b i)) ω
  rw [hdisc] at hmass
  have hsq : (∑ i ∈ unitCells b, (m i)^2) ≤ h * ((∑ j, (ω j : ℝ)) + D) := by
    calc
      _ ≤ ∑ i ∈ unitCells b, h * m i := by
        refine sum_le_sum fun i hi => ?_
        rw [pow_two]
        exact mul_le_mul_of_nonneg_right (hmax i hi) (hm i)
      _ = h * (∑ i ∈ unitCells b, m i) := (mul_sum ..).symm
      _ ≤ _ := mul_le_mul_of_nonneg_left (hmass.trans (add_le_add le_rfl hcomp)) hh
  have hsq8 : 8 * (∑ i ∈ unitCells b, (m i)^2) ≤ 8 * h * ((∑ j, (ω j : ℝ)) + D) := by
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left hsq (by norm_num)
  have hblock : blockError (unitCells b) m (fun i => pick j₀ (b i)) ω ≤
      8 * h * ((∑ j, (ω j : ℝ)) + D) + 4 * D := by
    change 8 * (∑ i ∈ unitCells b, (m i)^2) +
      4 * rateDiscrepancy (unitCells b) m (fun i => pick j₀ (b i)) ω ≤ _
    rw [hdisc]
    linarith only [hsq8, hcomp]
  calc
    _ ≤ |mixedSigned (markedCells b) m (fun i θ => phase θ (b i)) ω -
          signedBlock (unitCells b) m (fun i => pick j₀ (b i)) ω| +
        |signedBlock (unitCells b) m (fun i => pick j₀ (b i)) ω - poissonMargin ω| :=
      abs_sub_le _ _ _
    _ ≤ cost ω * compositeMoment b m +
        cost ω * blockError (unitCells b) m (fun i => pick j₀ (b i)) ω :=
      add_le_add h1 h2
    _ ≤ cost ω * D + cost ω * (8 * h * ((∑ j, (ω j : ℝ)) + D) + 4 * D) :=
      add_le_add (mul_le_mul_of_nonneg_left hcomp hC) (mul_le_mul_of_nonneg_left hblock hC)
    _ = _ := by ring

end
end FixedRank.RareCells

