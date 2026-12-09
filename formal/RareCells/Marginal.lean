import RareCells.Moments
import Extraction.MixedSign

/-! Positivity for the signed rare-coordinate marginal of geometric cells
with calibrated means. A cell may carry any number of rare occurrences. -/
namespace FixedRank.RareCells
open Finset Extraction
noncomputable section
universe u
variable {ι : Type u} {n : ℕ}

private theorem coord_cont (v : Fin n → ℕ) : Continuous (fun θ => phase θ v) := by
  unfold phase
  fun_prop

private theorem coord_norm (v : Fin n → ℕ) (θ : Fin n → ℝ) : ‖phase θ v‖ = 1 := by
  simp only [phase, norm_prod, norm_pow, Complex.norm_exp_I_mul_ofReal, one_pow, prod_const_one]

private theorem marginal_phase_error [Fintype ι] [DecidableEq ι] (j₀ : Fin n) (b : ι → Fin n → ℕ) (m : ι → ℝ)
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

theorem signed_marginal_univ [Fintype ι] (b : ι → Fin n → ℕ) (m : ι → ℝ) (ω : Fin n → ℕ) :
    mixedSigned univ m (fun i θ => phase θ (b i)) ω =
      mixedSigned (markedCells b) m (fun i θ => phase θ (b i)) ω := by
  have hgeom (θ : Fin n → ℝ) :
      mixedGeom (markedCells b) m (fun i θ => phase θ (b i)) θ =
        mixedGeom univ m (fun i θ => phase θ (b i)) θ := by
    apply prod_subset (subset_univ _)
    intro i _ hi
    have hzero : (∑ j, b i j) = 0 := by
      have hn : ¬ 0 < cellDegree b i := by
        intro h
        exact hi (mem_filter.mpr ⟨mem_univ _, h⟩)
      change cellDegree b i = 0
      omega
    change rarePhi (m i) (phase θ (b i)) = 1
    rw [zero_phase (b i) hzero θ]
    simp [rarePhi, rareU]
  unfold mixedSigned mixedAtom
  simp_rw [hgeom]

/-- The threshold is independent of the cell index type and its cardinality.
It controls both the maximum mean of a singleton cell and the first moment
carried by cells with multiple rare occurrences. -/
theorem positive_calibrated_marginal (j₀ : Fin n) (ω : Fin n → ℕ)
    (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) :
    ∃ δ : ℝ, 0 < δ ∧ δ ≤ 1/2 ∧
      ∀ {ι : Type u} [Fintype ι] [DecidableEq ι] (b : ι → Fin n → ℕ) (m : ι → ℝ),
      (∀ i, 0 ≤ m i) → (∀ i ∈ unitCells b, m i ≤ δ) →
      (∀ j, (∑ i, (b i j : ℝ) * m i) = (ω j : ℝ)) → compositeMoment b m ≤ δ →
      poissonMargin ω / 4 ≤ mixedSigned univ m (fun i θ => phase θ (b i)) ω := by
  obtain ⟨D, hD, hD2, hP⟩ := positive_mixed_sparse.{u} ω hmono hp
  have hM : 0 < poissonMargin ω := poisson_signed_pos ω hmono hp
  have hC : 0 ≤ cost ω := sum_nonneg fun σ _ => abs_nonneg _
  have h4 : 0 < 4 * (1 + cost ω) := by positivity
  let δ := min D (poissonMargin ω / (4 * (1 + cost ω)))
  have hδ : 0 < δ := lt_min hD (div_pos hM h4)
  have hδD : δ ≤ D := min_le_left _ _
  refine ⟨δ, hδ, hδD.trans hD2, ?_⟩
  intro ι _ _ b m hm hmax hω hcomp
  rw [signed_marginal_univ]
  apply hP (markedCells b) (unitCells b) (unit_subset_marked b) m (fun i => pick j₀ (b i))
    (fun i θ => phase θ (b i)) (compositeMoment b m) (fun i _ => hm i)
    (fun i hi => (hmax i hi).trans hδD)
  · rw [rateDiscrepancy_units j₀ b m ω hm hω]
    exact hcomp.trans hδD
  · exact fun i _ => coord_cont (b i)
  · exact fun i _ θ => (coord_norm (b i) θ).le
  · exact marginal_phase_error j₀ b m hm
  · have he := (le_div_iff₀ h4).mp (hcomp.trans (min_le_right _ _))
    have hnn : 0 ≤ compositeMoment b m :=
      sum_nonneg fun i _ => mul_nonneg (Nat.cast_nonneg _) (hm i)
    linarith only [he, hnn]

end
end FixedRank.RareCells
