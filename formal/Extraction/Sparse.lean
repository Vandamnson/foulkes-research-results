import Extraction.RareSign

/-! A uniform sparsity threshold for a block of independent geometric cells.
Both the index type of the cells and their number may vary. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
universe u
variable {n : ℕ}

def rateDiscrepancy {ι : Type*} (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n)
    (ω : Fin n → ℕ) : ℝ :=
  ∑ j, |cellRate S m J j - (ω j : ℝ)|

theorem mass_le_rateDiscrepancy {ι : Type*} (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n)
    (ω : Fin n → ℕ) :
    (∑ i ∈ S, m i) ≤ (∑ j, (ω j : ℝ)) + rateDiscrepancy S m J ω := by
  calc
    _ = ∑ j, cellRate S m J j := (Finset.sum_fiberwise S J m).symm
    _ ≤ ∑ j, ((ω j : ℝ) + |cellRate S m J j - (ω j : ℝ)|) := by
      apply sum_le_sum
      intro j _
      linarith only [le_abs_self (cellRate S m J j - (ω j : ℝ))]
    _ = _ := by rw [sum_add_distrib, rateDiscrepancy]

theorem sparse_error_le {ι : Type*} (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n)
    (ω : Fin n → ℕ) {δ : ℝ} (hδ : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ δ) (hE : rateDiscrepancy S m J ω ≤ δ) :
    blockError S m J ω ≤ δ * (8 * ((∑ j, (ω j : ℝ)) + 1) + 4) := by
  have htotal : (∑ i ∈ S, m i) ≤ (∑ j, (ω j : ℝ)) + 1 :=
    (mass_le_rateDiscrepancy S m J ω).trans (add_le_add le_rfl (hE.trans hδ1))
  have hs : (∑ i ∈ S, (m i)^2) ≤ δ * ((∑ j, (ω j : ℝ)) + 1) := by
    calc
      _ ≤ ∑ i ∈ S, δ * m i := by
        refine sum_le_sum fun i hi => ?_
        rw [pow_two]
        exact mul_le_mul_of_nonneg_right (hm i hi).2 (hm i hi).1
      _ = δ * (∑ i ∈ S, m i) := (mul_sum ..).symm
      _ ≤ _ := mul_le_mul_of_nonneg_left htotal hδ
  change 8 * (∑ i ∈ S, (m i)^2) + 4 * rateDiscrepancy S m J ω ≤ _
  linarith only [hs, hE]

/-- Uniformly in the number and the type of the geometric cells, controlling
the maximal cell mean and the total discrepancy suffices to preserve half the
strictly positive Poisson margin. -/
theorem positive_sparse_block (ω : Fin n → ℕ) (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) :
    ∃ δ : ℝ, 0 < δ ∧ δ ≤ 1/2 ∧ ∀ {ι : Type u} (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n),
      (∀ i ∈ S, 0 ≤ m i ∧ m i ≤ δ) → rateDiscrepancy S m J ω ≤ δ →
      poissonMargin ω / 2 ≤ signedBlock S m J ω := by
  have hmargin : 0 < poissonMargin ω := poisson_signed_pos ω hmono hp
  have hc : 0 ≤ cost ω := sum_nonneg fun σ _ => abs_nonneg _
  have hden : 0 < 2 * (1 + cost ω) := by positivity
  let ε := poissonMargin ω / (2 * (1 + cost ω))
  let C := 8 * ((∑ j, (ω j : ℝ)) + 1) + 4
  have hε : 0 < ε := div_pos hmargin hden
  have hC : 0 < C := by dsimp [C]; positivity
  let δ := min (1/2 : ℝ) (ε/C)
  have hδ : 0 < δ := lt_min (by norm_num) (div_pos hε hC)
  have hδ2 : δ ≤ 1/2 := min_le_left _ _
  have hsmall : δ * C ≤ ε := (le_div_iff₀ hC).mp (min_le_right _ _)
  refine ⟨δ, hδ, hδ2, ?_⟩
  intro ι S m J hm hE
  have he : blockError S m J ω ≤ ε :=
    (sparse_error_le S m J ω hδ.le (by linarith only [hδ2]) hm hE).trans hsmall
  have h := signed_block_error S m J ω (fun i hi => ⟨(hm i hi).1, (hm i hi).2.trans hδ2⟩)
  have he' : blockError S m J ω * (2 * (1+cost ω)) ≤ poissonMargin ω :=
    (le_div_iff₀ hden).mp he
  have hnn : 0 ≤ blockError S m J ω := by unfold blockError; positivity
  linarith only [neg_le_abs (signedBlock S m J ω - poissonMargin ω), h, he', hnn]

end
end FixedRank.Extraction
